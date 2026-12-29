import os
import warnings
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(override=False)
warnings.filterwarnings("ignore", category=UserWarning)

from langchain_groq import ChatGroq
from langchain.agents import create_agent
from langchain_core.messages import ToolMessage
from tools.visualization_tool import Create_Graph, get_artifact
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.document_loaders import (
    DirectoryLoader,
    TextLoader,
    PyPDFLoader,
    Docx2txtLoader,
    CSVLoader,
)
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import FastEmbedEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_classic.retrievers import EnsembleRetriever
from langchain_community.retrievers import BM25Retriever


class Rag:

    def __init__(self, index_path="faiss_index_bge", embeddings=None):

        self.index_path = index_path
        self.embedding_model_name = "BAAI/bge-small-en-v1.5"

        self.embeddings = embeddings if embeddings is not None else FastEmbedEmbeddings(
            model_name=self.embedding_model_name,
            batch_size=128,
            threads=4,
            max_length=512
        )

        groq_api_key = os.getenv("GROQ_API_KEY")
        google_api_key = os.getenv("GOOGLE_API_KEY")

        if not groq_api_key:
            raise ValueError("GROQ_API_KEY missing. Add it to your environment or Streamlit secrets.")

        if not google_api_key:
            raise ValueError("GOOGLE_API_KEY missing. Add it to your environment or Streamlit secrets.")

        self.llm_1 = ChatGroq(
            model="openai/gpt-oss-120b",
            api_key=groq_api_key
        )

        self.llm_2 = ChatGoogleGenerativeAI(
            model="gemini-3.6-flash",
            google_api_key=google_api_key
        )

        self.llm = self.llm_1.with_fallbacks([self.llm_2])

        self.vector_db = None
        self.ensemble_retriever = None
        self.chat_history = {}

        self.parser = StrOutputParser()

        self.prompt = ChatPromptTemplate.from_messages([
            (
                "system",
                """You are a helpful document question-answering assistant.

                Answer the user's question using only the supplied context.
                If the answer is not present in the context, clearly say that the uploaded
                documents do not contain that information. Do not invent facts.

                Answer naturally and do not generate source filenames or citations.
                Source filenames and page numbers are collected from retrieved document
                metadata by the application and displayed separately.

                if anyone ask out of the knowledge of the folder just reply that : I am only allowed to answer 
                according to your uploaded document not out of that .

                make sure do not answer other than the document . 

                Context:
                {context}"""
            ),
            MessagesPlaceholder(variable_name="history"),
            ("human", "Question: {question}")
        ])

        self.chain = self.prompt | self.llm | self.parser
        # Separate chains make it possible to switch to Gemini only when Groq
        # fails before sending the first response chunk.
        self.primary_stream_chain = self.prompt | self.llm_1 | self.parser
        self.fallback_stream_chain = self.prompt | self.llm_2 | self.parser

        self.agent = create_agent(
            model=self.llm_1,
            tools=[Create_Graph],
            system_prompt="""You are NEXUS RAG, a document-grounded assistant.
Use the supplied document context. Do not invent document facts or data.
If the answer is absent from context, say so.
When users request visualizations, use Create_Graph. For multiple distinct
charts, call the tool once per chart. Random/example data is allowed only
when explicitly requested by the user.
Never output Plotly JSON, artifact IDs, image URLs, Markdown image syntax,
HTML, or JavaScript. The application renders charts. Briefly describe
successfully generated chart(s) in your final response."""
        )

    def get_session_history(self, session_id: str):
        if session_id not in self.chat_history:
            self.chat_history[session_id] = []
        return self.chat_history[session_id]

    def load_documents(self, path: str):

        folder = Path(path)

        if not folder.exists() or not folder.is_dir():
            raise ValueError(f"Invalid document folder: {path}")

        loaders = [
            DirectoryLoader(
                str(folder),
                glob="**/*.txt",
                loader_cls=TextLoader,
                loader_kwargs={"encoding": "utf-8"},
                silent_errors=False,
            ),
            DirectoryLoader(
                str(folder),
                glob="**/*.pdf",
                loader_cls=PyPDFLoader,
                silent_errors=False,
            ),
            DirectoryLoader(
                str(folder),
                glob="**/*.docx",
                loader_cls=Docx2txtLoader,
                silent_errors=False,
            ),
            DirectoryLoader(
                str(folder),
                glob="**/*.csv",
                loader_cls=CSVLoader,
                loader_kwargs={"encoding": "utf-8"},
                silent_errors=False,
                use_multithreading=True,
                max_concurrency=4,
            ),
        ]

        documents = []
        for loader in loaders:
            documents.extend(loader.load())

        if not documents:
            raise ValueError(f"No supported documents found in {path}")

        print(f"Documents loaded: {len(documents)}")
        return documents

    def split_document(self, docs):

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=1500,
            chunk_overlap=100,
            length_function=len
        )

        chunks = splitter.split_documents(docs)

        if not chunks:
            raise ValueError("No chunks were generated.")

        print(f"Chunks generated: {len(chunks)}")
        return chunks

    def setup_ensemble_retriever(self, chunks):

        bm25_retriever = BM25Retriever.from_documents(chunks)
        bm25_retriever.k = 5

        faiss_retriever = self.vector_db.as_retriever(
            search_kwargs={"k": 5}
        )

        self.ensemble_retriever = EnsembleRetriever(
            retrievers=[bm25_retriever, faiss_retriever],
            weights=[0.5, 0.5]
        )

    def create_vector_db(self, chunks):

        index_folder = Path(self.index_path)
        index_folder.mkdir(parents=True, exist_ok=True)

        self.vector_db = FAISS.from_documents(
            documents=chunks,
            embedding=self.embeddings
        )

        self.vector_db.save_local(str(index_folder))
        self.setup_ensemble_retriever(chunks)

        print(f"FAISS index saved at: {index_folder}")
        print("Ensemble retriever initialized.")

        return self.vector_db

    def load_vector_db(self):

        index_folder = Path(self.index_path)

        if not (index_folder / "index.faiss").exists():
            raise FileNotFoundError(f"FAISS index not found at: {index_folder}")

        self.vector_db = FAISS.load_local(
            str(index_folder),
            self.embeddings,
            allow_dangerous_deserialization=True
        )

        # The index is loaded from this application's own trusted local storage.
        chunks = list(self.vector_db.docstore._dict.values())
        self.setup_ensemble_retriever(chunks)

        print(f"FAISS index loaded from: {index_folder}")
        print("Ensemble retriever initialized.")

        return self.vector_db

    def retrieve_document_objects(self, question: str, k: int = 5):
        """Return retrieved Document objects using the app's hybrid retriever."""

        if self.ensemble_retriever is None:
            raise RuntimeError("Ensemble retriever is not initialized.")

        if not isinstance(question, str) or not question.strip():
            raise ValueError("Question cannot be empty.")

        if k < 1:
            raise ValueError("k must be greater than 0.")

        bm25_retriever, faiss_retriever = self.ensemble_retriever.retrievers
        bm25_retriever.k = k
        faiss_retriever.search_kwargs["k"] = k

        return self.ensemble_retriever.invoke(question)

    def retrieve_documents(self, question: str, k: int = 5):
        """Return formatted context from the same hybrid retrieval method."""

        retrieved_chunks = self.retrieve_document_objects(question, k=k)

        context = "\n\n".join(
            f"[Source: {Path(doc.metadata.get('source', 'Unknown')).name}]\n"
            f"{doc.page_content}"
            for doc in retrieved_chunks
        )

        return context

    def ask(self, question: str, context: str):

        return self.chain.invoke({
            "context": context,
            "question": question,
            "history": []
        })

    def chat(self, question: str, session_id: str, k: int = 5):

        context = self.retrieve_documents(question, k=k)
        history = self.get_session_history(session_id)

        response = self.chain.invoke({
            "question": question,
            "context": context,
            "history": history
        })

        history.extend([
            HumanMessage(content=question),
            AIMessage(content=response)
        ])

        # Keep only the latest 8 messages (4 user/assistant exchanges).
        if len(history) > 8:
            del history[:-8]

        return response

    def _stream_response_chunks(self, inputs):
        """Yield primary-provider chunks, falling back only before output starts."""

        primary_chunks = []

        try:
            for chunk in self.primary_stream_chain.stream(inputs):
                if chunk:
                    primary_chunks.append(chunk)
                    yield chunk
        except Exception as error:
            if primary_chunks:
                raise RuntimeError(
                    "The primary LLM stream was interrupted after output began. "
                    "Please retry the question."
                ) from error

        # Switching providers after exposing partial text could duplicate or
        # contradict that text, so fallback is safe only before the first chunk.
        if not primary_chunks:
            fallback_chunks = []

            try:
                for chunk in self.fallback_stream_chain.stream(inputs):
                    if chunk:
                        fallback_chunks.append(chunk)
                        yield chunk
            except Exception as error:
                message = (
                    "The primary LLM failed before producing output, and the "
                    "Gemini fallback stream also failed."
                )
                raise RuntimeError(message) from error

            if not fallback_chunks:
                raise RuntimeError(
                    "Both LLM providers returned an empty response."
                )

    def stream_chat(self, question: str, session_id: str, k: int = 5):
        """
        Return a text iterator and retrieved-source metadata separately.

        The conversation history is updated only after the stream completes
        successfully, so interrupted partial answers are never saved as final.
        """

        retrieved_chunks = self.retrieve_document_objects(question, k=k)

        context = "\n\n".join(
            f"[Source: {Path(doc.metadata.get('source', 'Unknown')).name}]\n"
            f"{doc.page_content}"
            for doc in retrieved_chunks
        )

        # Source metadata comes from retrieved Documents, not generated text.
        sources = []
        seen_sources = set()
        for doc in retrieved_chunks:
            source_path = doc.metadata.get("source")
            if not source_path:
                continue

            filename = Path(source_path).name
            page = doc.metadata.get("page")
            source_key = (filename, page)

            if source_key in seen_sources:
                continue

            seen_sources.add(source_key)
            source = {"filename": filename}
            if page is not None:
                source["page"] = page
            sources.append(source)

        history = self.get_session_history(session_id)
        inputs = {
            "question": question,
            "context": context,
            "history": list(history),
        }

        def generate():
            full_response = []

            for chunk in self._stream_response_chunks(inputs):
                full_response.append(chunk)
                yield chunk

            final_response = "".join(full_response)
            if not final_response.strip():
                raise RuntimeError("The LLM providers returned an empty response.")

            history.extend([
                HumanMessage(content=question),
                AIMessage(content=final_response),
            ])

            # Keep only the latest 8 messages (4 user/assistant exchanges).
            if len(history) > 8:
                del history[:-8]

        return generate(), sources

    def chat_with_tools(self, question: str, session_id: str, k: int = 5):
        """Run document-grounded agent tool calling and return text, sources and charts."""
        import json

        retrieved_chunks = self.retrieve_document_objects(question, k=k)
        context = "\\n\\n".join(
            f"[Source: {Path(doc.metadata.get('source', 'Unknown')).name}]\\n{doc.page_content}"
            for doc in retrieved_chunks
        )

        sources, seen_sources = [], set()
        for doc in retrieved_chunks:
            source_path = doc.metadata.get("source")
            if not source_path:
                continue
            filename, page = Path(source_path).name, doc.metadata.get("page")
            key = (filename, page)
            if key not in seen_sources:
                seen_sources.add(key)
                source = {"filename": filename}
                if page is not None:
                    source["page"] = page
                sources.append(source)

        history = self.get_session_history(session_id)
        agent_messages = list(history) + [
            HumanMessage(content=f"Document context:\\n{context}\\n\\nQuestion: {question}")
        ]
        result = self.agent.invoke({"messages": agent_messages})

        charts = []
        for message in result["messages"]:
            if isinstance(message, ToolMessage):
                try:
                    payload = json.loads(message.content)
                    if payload.get("artifact_type") == "plotly":
                        figure = get_artifact(payload["artifact_id"])
                        if figure is not None:
                            charts.append(figure)
                except (ValueError, TypeError, KeyError, AttributeError):
                    continue

        answer = next(
            (message.content for message in reversed(result["messages"])
             if message.type == "ai" and isinstance(message.content, str) and message.content),
            "I couldn't generate a response. Please try again."
        )
        history.extend([HumanMessage(content=question), AIMessage(content=answer)])
        if len(history) > 8:
            del history[:-8]
        return answer, sources, charts

    def clear_history(self, session_id: str):
        self.chat_history[session_id] = []

    def ingest(self, path: str):

        documents = self.load_documents(path)
        chunks = self.split_document(documents)
        self.create_vector_db(chunks)

        return {
            "documents_loaded": len(documents),
            "chunks_created": len(chunks),
            "index_path": self.index_path
        }
