import unittest
from types import SimpleNamespace

from rag import Rag


class FakeStreamingChain:
    def __init__(self, chunks=(), error=None):
        self.chunks = list(chunks)
        self.error = error

    def stream(self, inputs):
        for chunk in self.chunks:
            yield chunk
        if self.error is not None:
            raise self.error


class RagStreamingTests(unittest.TestCase):
    def make_rag(self, primary, fallback):
        rag = Rag.__new__(Rag)
        rag.primary_stream_chain = primary
        rag.fallback_stream_chain = fallback

        documents = [
            SimpleNamespace(
                page_content="First policy passage",
                metadata={"source": "uploads/policy.pdf", "page": 0},
            ),
            SimpleNamespace(
                page_content="Second policy passage",
                metadata={"source": "uploads/policy.pdf", "page": 1},
            ),
            SimpleNamespace(
                page_content="FAQ passage",
                metadata={"source": "uploads/faq.txt"},
            ),
        ]
        rag.retrieve_document_objects = lambda question, k=5: documents
        rag.history = []
        rag.get_session_history = lambda session_id: rag.history
        return rag

    def test_streams_chunks_and_saves_complete_history(self):
        rag = self.make_rag(
            FakeStreamingChain(["Hello", " ", "world"]),
            FakeStreamingChain(),
        )

        answer_stream, sources = rag.stream_chat("question", "session")
        answer = "".join(answer_stream)

        self.assertEqual(answer, "Hello world")
        self.assertEqual(
            sources,
            [
                {"filename": "policy.pdf", "page": 0},
                {"filename": "policy.pdf", "page": 1},
                {"filename": "faq.txt"},
            ],
        )
        self.assertEqual(len(rag.history), 2)
        self.assertEqual(rag.history[0].content, "question")
        self.assertEqual(rag.history[1].content, "Hello world")

    def test_uses_fallback_when_primary_fails_before_first_chunk(self):
        rag = self.make_rag(
            FakeStreamingChain(error=RuntimeError("Groq unavailable")),
            FakeStreamingChain(["Gemini ", "answer"]),
        )

        answer_stream, _ = rag.stream_chat("question", "session")

        self.assertEqual("".join(answer_stream), "Gemini answer")
        self.assertEqual(rag.history[-1].content, "Gemini answer")

    def test_does_not_switch_provider_after_partial_output(self):
        rag = self.make_rag(
            FakeStreamingChain(
                ["partial"],
                error=RuntimeError("connection lost"),
            ),
            FakeStreamingChain(["fallback must not be used"]),
        )

        answer_stream, _ = rag.stream_chat("question", "session")

        with self.assertRaisesRegex(RuntimeError, "interrupted after output began"):
            list(answer_stream)

        self.assertEqual(rag.history, [])

    def test_empty_responses_raise_and_are_not_saved(self):
        rag = self.make_rag(FakeStreamingChain(), FakeStreamingChain())

        answer_stream, _ = rag.stream_chat("question", "session")

        with self.assertRaisesRegex(RuntimeError, "empty response"):
            list(answer_stream)

        self.assertEqual(rag.history, [])


if __name__ == "__main__":
    unittest.main()
