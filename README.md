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

## API Endpoints

This project exposes a small JSON API under the `/api/` prefix (see `gemini/urls.py` -> includes `apis.urls`). The endpoints are implemented in `apis/views.py` and routed in `apis/urls.py`.

Base path: `/api/`

1) Generate text response

- URL: `/api/generate/`
- Method: POST
- CSRF: endpoint is decorated with `@csrf_exempt` (no CSRF token required)
- Request JSON body:

```json
{
	"prompt": "Explain how AI works in a few words"
}
```

- Response JSON (success):

```json
{
	"response": "<generated text>",
	"id": 1,
	"prompt": "Explain how AI works in a few words"
}
```

- Side effects:
	- Saves a `Question` record to the database (`apis/models.py`) with `prompt` and `response` fields.
	- The view uses the `google.genai` client to call `client.models.generate_content(...)`. The API key is read from the `GEMINI_API_KEY` environment variable.

- Implemented in: `apis/views.py` (function `generate_reponse`) and routed in `apis/urls.py`.

Example curl (run from repo root, ensure `.env` is loaded into the environment or set `GEMINI_API_KEY`):

```bash
curl -X POST http://127.0.0.1:8000/api/generate/ \
	-H "Content-Type: application/json" \
	-d '{"prompt": "Explain how AI works in a few words"}'
```

2) Generate image

- URL: `/api/image/`
- Method: POST
- CSRF: endpoint is decorated with `@csrf_exempt`
- Request JSON body:

```json
{
	"prompt": "A sunset over the mountains, oil painting"
}
```

- Behavior & response:
	- Calls `client.models.generate_content(...)` with an image-capable model (see `apis/views.py`).
	- The view iterates `response.parts` and, when inline image data is available, saves it to `generated_image.png` in the project root via Pillow's `image.save(...)`.
	- Returns a JSON representation of the raw `response` object:

```json
{ "response": "<stringified response>" }
```

- Implemented in: `apis/views.py` (function `generate_image`) and routed in `apis/urls.py`.

Notes about file locations
- URL routing: `gemini/urls.py` includes `apis.urls` at `path('api/', include('apis.urls'))`.
- API routes: `apis/urls.py` defines `path('generate/', generate_reponse...)` and `path('image/', generate_image...)`.
- Views: `apis/views.py` contains the request handlers and uses `google.genai`.
- Model: `apis/models.py` contains `Question` with fields `prompt` and `response`.

Running locally
- Create and activate a venv and install dependencies (see Installation above).
- Create and apply migrations for the Django models:

```bash
python manage.py makemigrations
python manage.py migrate
```

- Run the development server:

```bash
python manage.py runserver
```

- Then POST to the endpoints (examples above). The server will listen by default on `http://127.0.0.1:8000/`.

Security and cautions
- The views are CSRF-exempt and accept POST bodies directly; do not expose this server to untrusted networks without adding authentication and proper CSRF/CORS protections.
- The `.env` file holds your `GEMINI_API_KEY`; do not commit it. Ensure `.gitignore` includes `.env`.
- The image endpoint saves `generated_image.png` to disk — consider changing the save path or returning images as encoded data if you need more robust handling.

