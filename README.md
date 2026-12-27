# TeamTuneZoho

WorkforceAIGhost is a FastAPI backend for a Zoho Cliq HR assistant. It routes incoming messages through HR workflows and returns a text response to the Cliq webhook.

## Features

- Intent-based HR workflows, including task breakdown, meeting summaries, mood and workload analysis, and productivity guidance
- Gemini-powered response generation
- English, Tamil, and Tanglish language handling
- Optional MongoDB message logging
- FastAPI interactive API documentation

## Requirements

- Python 3.11
- A Google Gemini API key for AI-generated responses
- A MongoDB connection string only if MongoDB logging is needed

## Run locally

Create and activate a virtual environment, then install the dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

On macOS or Linux, activate the environment and copy the configuration template with:

```bash
source .venv/bin/activate
cp .env.example .env
```

Set `GEMINI_API_KEY` in `.env`. `MONGO_URL` is optional; when it is unset, MongoDB logging is disabled. `MONGO_DB_NAME` defaults to `workforceaighost`.

Start the development server:

```bash
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

Open [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) to explore the API.

## Webhook API

### `POST /cliq/webhook`

The webhook accepts a JSON payload with a message and an optional sender:

```json
{
  "message": {
    "text": "Help me break this project into tasks"
  },
  "sender": {
    "name": "Alex"
  }
}
```

The response contains a `text` field:

```json
{
  "text": "..."
}
```

The handler also accepts message text at the top level and sender information in a `user` field. See the OpenAPI documentation for the current request and response behavior.

## Configuration

| Variable | Required | Description |
| --- | --- | --- |
| `GEMINI_API_KEY` | For Gemini responses | Google Gemini API key |
| `MONGO_URL` | No | MongoDB connection string; enables message logging when set |
| `MONGO_DB_NAME` | No | Database name; defaults to `workforceaighost` |

Use `.env.example` as a template. Keep actual credentials in your local `.env` file or deployment secret manager; never commit them.

## Deployment

The repository includes a `render.yaml` Blueprint configuration. Set `GEMINI_API_KEY` and, if required, `MONGO_URL` as secrets in the Render dashboard before deploying. The service installs dependencies from `requirements.txt` and starts the FastAPI application with Uvicorn.

## License

This project is licensed under the MIT License. See [LICENSE](./LICENSE).
