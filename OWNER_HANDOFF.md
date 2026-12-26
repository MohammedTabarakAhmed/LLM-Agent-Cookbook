# Owner handoff

## Owner-only actions

1. If the key-like string in historical commit `3cfff9b0` was ever used as a real credential, revoke or rotate it now. Do not place the replacement in Git or this file.
2. Create a Groq API key in the Groq console. Enter `GROQ_API_KEY` only in Streamlit Community Cloud Secrets or a local `.env` on the owner's machine.
3. Make the repository public for free Streamlit Community Cloud hosting. Repository visibility is not changed by this handoff.
4. Sign in to `share.streamlit.io` with GitHub, create a new app for this repository, select the default branch, set the main file to `app.py`, paste Secrets in TOML format, and deploy.
5. After deployment, replace `[Live demo](PASTE_STREAMLIT_URL_HERE)` in `README.md` with the deployed URL and push the documentation update.

## Resume draft

- **Verified link claim:** `https://github.com/MohammedTabarakAhmed/LLM-Agent-Cookbook`
- **Live demo link:** `PASTE_STREAMLIT_URL_HERE` — to confirm after owner deployment.

Suggested resume line: "Built a bounded, read-only Streamlit agent demo with restricted tool execution and Groq provider error handling; live deployment and provider-key availability are to confirm."
