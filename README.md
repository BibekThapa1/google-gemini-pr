# gemini-pr

A small Python example project showing how to call Google Gemini (Generative AI) from a simple script.

This repository contains a minimal demo (`main.py`) that reads an API key from the environment and calls a Gemini model using the `google-genai` client.

## What this project demonstrates

- Reading configuration from environment variables (via a `.env` file)
- Calling the Google Generative AI (Gemini) API with the `google-genai` client

## Requirements

- Python 3.12 or newer
- An API key for Google's Generative AI (Gemini) service. The project expects the key in an environment variable named `GEMINI_API_KEY`.

Dependencies are declared in `pyproject.toml` and include:

- google-genai
- google-generativeai
- python-dotenv

## Installation

Create a virtual environment and install dependencies. From the repository root:

```bash
python -m venv .venv
source .venv/bin/activate
# Install editable (recommended when developing) using the pyproject.toml
pip install -e .
```

If you prefer to install the dependencies directly, you can run:

```bash
pip install google-genai google-generativeai python-dotenv
```

## Setup

Create a `.env` file in the project root (this repository uses `python-dotenv` to load variables). At minimum set:

```env
GEMINI_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with the API key you obtained from your Google Cloud / Generative AI credentials.

Important: Do not commit your API keys to version control. Add `.env` to `.gitignore` if it's not already there.

## Usage

The included example script `main.py` demonstrates a very small usage pattern:

```bash
# Ensure the venv is active and .env is present
python main.py
```

The script will read `GEMINI_API_KEY` from the environment and call `client.models.generate_content(...)`. You can change the prompt text inside `main.py` to experiment with different requests.

Example `main.py` behavior (already present in this repo):

- Loads `.env`
- Reads `GEMINI_API_KEY`
- Creates `genai.Client(api_key=...)`
- Calls `client.models.generate_content(...)` with a short prompt

## Configuration

- Model selection: `main.py` currently uses `model="gemini-3-flash-preview"`. Update the model name as needed.
- Prompt / input: change the `contents` argument in `main.py` to experiment with different inputs.

## Development

- Follow the typical workflow: create feature branches, open a PR, keep changes small and focused.
- Run linters and formatters you prefer (not included in this template).

## Troubleshooting

- If you see authentication errors, confirm `GEMINI_API_KEY` is set and valid.
- If network or API errors occur, verify your network access and that your API key has the correct permissions/quota.

## License

No `LICENSE` file was detected in the repository. If you intend to publish or share this code, add a `LICENSE` file at the project root (for example, MIT, Apache-2.0, or another license).

## Next steps / Suggestions

- Add tests that mock the generative client for CI-friendly testing.
- Add a `requirements.txt` or lockfile if you need pinned dependencies for deployments.
- Add a `LICENSE` file if you want to make the project open source.

## Contact

If you have questions, add an issue in the repo or include contact info here.

---

Notes / assumptions:
- This README was generated based on the presence of `main.py` and `pyproject.toml` in the repository. The example usage assumes you will provide a valid `GEMINI_API_KEY`.
