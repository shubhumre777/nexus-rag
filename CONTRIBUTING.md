# Contributing to NEXUS RAG

Thank you for your interest in contributing to NEXUS RAG.

## Before you start

- Check existing issues and pull requests to avoid duplicate work.
- For a substantial change, open or comment on an issue first to discuss the proposed approach.
- Keep pull requests focused and avoid unrelated changes.
- Never commit API keys, credentials, uploaded documents containing private data, or local environment files.

## Development setup

1. Fork the repository and clone your fork.
2. Create a focused branch from `main`.
3. Create and activate a virtual environment.
4. Install dependencies:

   ```bash
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

5. Configure the environment variables required by the application in your local environment. Do not commit secrets.

## Tests

Run the existing unit tests before opening a pull request:

```bash
python -m unittest discover -s tests -v
```

If you add or change behavior, include focused tests where practical. Do not claim tests passed unless you ran them and verified the result.

## Pull request process

- Open pull requests against `main`.
- Use a descriptive title and explain the problem, approach, and user-visible impact.
- Link related issues using GitHub closing keywords only when the PR fully resolves the issue (for example, `Closes #10`).
- Include test commands and their actual results.
- Mention configuration or dependency changes.
- Keep the PR limited to the intended scope; do not bundle formatting or refactors unrelated to the issue.
- Wait for CI to pass and for at least one human maintainer review/approval before merging.
- Address review comments and request another review after pushing updates.

## Code of conduct

Be respectful, constructive, and welcoming. Focus feedback on the work, not the person. Harassment, discrimination, personal attacks, and abusive behavior are not acceptable.

## Security issues

Do not publish credentials or exploit details in public issues. Report suspected vulnerabilities privately to the repository owner through GitHub's available private reporting channel.
