# LLM Agent Cookbook

This repository is a hands-on tour of agent design, from tool-calling and retrieval to memory, human approval, and multi-agent workflows. The public demo lets a recruiter watch a Groq-backed agent use two deliberately limited tools, without giving it access to a shell, arbitrary files, or network actions.

## Live demo

[Live demo](PASTE_STREAMLIT_URL_HERE)

## What this demonstrates

- Designing an agent loop that chooses among narrowly scoped tools.
- Parsing arithmetic safely without `eval` or `exec`.
- Restricting retrieval to a bundled reference document and showing file-independent, read-only tool behavior.
- Validating input, enforcing request budgets, mapping provider failures, and recording an execution trace.
- Exploring LangGraph, RAG, memory, and human-in-the-loop patterns in the repository's notebooks.

## Architecture

```text
Browser -> Streamlit app -> Groq chat completions
                         -> calculator (restricted AST)
                         -> reference lookup (bundled text only)
```

The root `app.py` is the only entry point for the hosted demo. It exposes exactly two tools: `calculator` and `reference_lookup`. Tool results and short validation summaries are shown in the optional execution trace; private chain-of-thought is not requested or displayed. Vector memory is off in the demo because it would require an additional embedding/model setup. Request caps are held in process memory and may reset when a free-hosted app restarts.

Repository pattern map:

| Pattern | Existing location |
|---|---|
| Agent/ReAct and tool selection | `GenAI_workflows/practice/1-creating_agents_using_newlangchain.ipynb`; `GenAI_workflows/practice/3-tool_calling&types_of_messages.ipynb` |
| Tool wrappers and provider integration | `GenAI_workflows/practice/3-tool_calling&types_of_messages.ipynb`; `BlogGeneration/src/llms/groqllm.py` |
| Persistent/vector memory | `memory/practice/1-chatbot_with_memory.ipynb`; `memory/practice/2-vectorestore_and_retriever.ipynb` |
| Retrieval patterns | `RAGs/AgenticRAG.ipynb`, `RAGs/CorrectiveRAG.ipynb`, and `RAGs/AdaptiveRAG.ipynb` |
| Execution tracing reference | Optional LangSmith integration is referenced by `BlogGeneration/app.py` and `BlogGeneration/src/graphs/graph_builder.py`; the hosted demo uses its own local, session-only trace. |
| Guardrails/safety examples | `GenAI_workflows/practice/6-Guardrails.ipynb` |
| Human approval | `HITL/1-Humanintheloop.ipynb` |
| Assertion-based test example | `DeepAgents/skills/python/examples/focused-test.md`; the demo also checks that answers are non-empty and bounded. |

The original notebooks and nested `BlogGeneration/` project remain learning material; they are not the hosted demo entry point. They may need provider credentials, optional dependencies, downloads, or additional hardening. The public Streamlit app does not import or run those examples.

## Requirements

- Python 3.12 (tested with Python 3.12.3).
- A modern browser; no local database, Docker, or model download is required.
- A Groq account and API key to use the hosted chat. The app can be opened without an API key, but requests will show a configuration message.
- The repository must be public for free deployment on Streamlit Community Cloud.
- Root `requirements.txt` contains the exact pinned runtime and test dependencies. Notebook and `BlogGeneration/` dependencies are separate and are not installed by the demo.

## Environment variables

| Variable | Required? | Default | If missing or wrong |
|---|---|---|---|
| `GROQ_API_KEY` | Yes, for chat | None | The app explains where to add it; invalid/expired/unauthorized keys show a plain-English replacement message. |
| `GROQ_MODEL` | No | `llama-3.3-70b-versatile` | The default is used; if the model is retired, update this value in hosting Secrets. |
| `DEMO_ENABLED` | No | `true` | `false` pauses the demo and makes no provider calls. |
| `MAX_DAILY_REQUESTS` | No | `200` | Controls the per-process daily request cap; it must be a non-negative integer. |

For Streamlit Community Cloud, put these in the app's Secrets as TOML, for example:

```toml
GROQ_API_KEY = "paste-your-key-here"
GROQ_MODEL = "llama-3.3-70b-versatile"
DEMO_ENABLED = "true"
MAX_DAILY_REQUESTS = "200"
```

Never commit a real `.env` file or API key.

## Run locally

```bash
git clone https://github.com/MohammedTabarakAhmed/LLM-Agent-Cookbook.git
cd LLM-Agent-Cookbook
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
cp .env.example .env
# Edit .env and replace the GROQ_API_KEY placeholder with your own key.
streamlit run app.py
```

## Deploy to Streamlit Community Cloud

1. Make this repository public, then sign in with GitHub at [share.streamlit.io](https://share.streamlit.io).
2. Click **New app**, choose this repository and branch, and set the main file path to `app.py`.
3. Open **Advanced settings** and choose Python 3.12.
4. Paste the variables from `.env.example` into **Secrets** using the TOML format above. Replace the key placeholder with a key generated by the site owner.
5. Click **Deploy**.

## Troubleshooting

- **Invalid or expired API key:** create a new key in Groq's console, update `GROQ_API_KEY` in the hosting dashboard's Secrets, then reboot the app.
- **Rate limit or quota reached:** wait and retry, or lower the daily cap in Secrets.
- **Slow first visit:** free hosting may sleep after inactivity; waking the app can take about a minute.
- **Model not found:** update `GROQ_MODEL` in Secrets to an available model and reboot.
- **Installation fails:** check that Python 3.12 is selected and reinstall into a fresh virtual environment.
- **Model file missing or incompatible:** this demo does not load saved model files. For a notebook that does, delete its cached model and restart so it can retrain or download again.
- **Plot images missing:** this demo does not generate plots; rerun the relevant notebook or its plot-generation script if you add plot assets.
- **Missing API key:** add `GROQ_API_KEY` to local `.env` or the hosting dashboard's Secrets.
- **Provider timeout/outage:** the UI gives a retry action; try again after the provider recovers.

## Safety and limits

The hosted app accepts questions up to 500 characters, strips control characters, allows at most 10 model requests per visitor session per hour, and uses a default app-process cap of 200 requests per day. It has a 30-second provider timeout and a four-round tool loop. The only tools are a restricted arithmetic parser and read-only lookup over one bundled text file. No user data or chat history is stored outside the active Streamlit session, and no database or vector memory is enabled. The process-memory daily counter may reset when free hosting restarts. The app does not run shell commands, access arbitrary paths, call other tools, or modify files. Model answers can be wrong; treat retrieved content and user questions as untrusted data.

## Known limitations

- A Groq API key is needed for live answers, and free provider quotas can be exhausted.
- The daily request counter is in memory, so it is not durable across restarts or multiple app replicas.
- This is a deliberately small teaching demo, not a production agent platform. Notebook examples and the nested BlogGeneration project are not automatically secured by the root app's limits.
- Vector memory and the full set of repository patterns are demonstrated in notebooks, not enabled in the hosted app.

## Historical secret notice

Historical commit `3cfff9b0` contained a key-like string in a guardrails notebook. It was removed from the current working tree, but Git history was not rewritten. The owner must rotate or revoke that credential if it was ever valid.

## License

No standard license file was found in the repository. The existing README describes educational and personal portfolio use; the owner should add a formal license before others reuse or redistribute the code.
