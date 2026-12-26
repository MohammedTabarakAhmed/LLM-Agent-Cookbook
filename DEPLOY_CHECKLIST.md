# Deployment checklist

## Files changed or added

- `app.py`: root Streamlit demo, two read-only tools, Groq timeout/error mapping, kill switch, input validation, trace, and request limits.
- `data/agent_reference.txt`: fixed bundled lookup content; lookup never accepts a path.
- `tests/test_app.py`: focused tests for tool containment, validation, limits, kill switch, traces, and provider errors.
- `requirements.txt`: exact Python 3.12 runtime and test dependency pins for the hosted app.
- `.streamlit/config.toml`: shared portfolio theme.
- `.env.example`, `.gitignore`: documented environment settings and local-secret/cache exclusions.
- `README.md`: deployment guide, pattern map, safety limits, and troubleshooting.

## Exact commands

```bash
cd LLM-Agent-Cookbook
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
cp .env.example .env
# Set a real GROQ_API_KEY in the local .env file for a live local request.
pytest -q
streamlit run app.py
```

## Owner-only steps

- Make the GitHub repository public for free Streamlit Community Cloud deployment.
- Create a Groq account and generate an API key.
- Create a Streamlit Community Cloud account, configure the repository/branch and root `app.py`, select Python 3.12, and paste `GROQ_API_KEY` plus optional settings into the app's TOML Secrets.
- Fill the `PASTE_STREAMLIT_URL_HERE` placeholder in the README after deployment.

## Verification and remaining limits

- The public deployment and real Groq requests have not been run; no production availability is claimed.
- The app process's daily counter can reset on restart and is not shared between replicas.
- Repository notebooks and `BlogGeneration/` are learning examples outside the hardened root demo; their optional dependencies and provider calls were not run or exhaustively reworked for public hosting.
- The formal license is absent; the README asks the owner to add one.
- A key-like `sk-` value was found in `GenAI_workflows/practice/6-Guardrails.ipynb` and replaced in the current file with a neutral placeholder. The value remains in historical commit `3cfff9b0`; history was not rewritten. The owner should revoke/rotate it if it was ever a valid credential.
- The post-edit current-file scan found no matching key-like value. Historical `password=` matches came from vendored virtual-environment/library source files; no active credential was confirmed among them.
