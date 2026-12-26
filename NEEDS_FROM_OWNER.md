# Needs from owner

## Priority 1 — Rotate the historical credentials

**Repo:** LLM Agent Cookbook

**What I need:** Revoke and recreate the real credentials represented by the historical key-like notebook strings.

- Commit `3cfff9b0`, `GenAI_workflows/practice/6-Guardrails.ipynb:248`, began with `sk-q***`.
- Commit `9aef12a0`, `HITL/1-Humanintheloop.ipynb:490`, began with `xoxE***`.

**Why:** Git history was not rewritten. The first must be treated as a potentially exposed provider key; the Slack-like string must be treated as an exposed Slack credential if it was ever real.

**Exact steps:** In the Groq console, revoke the former key and create a new one only if a live Groq integration is needed. In Slack, revoke the former bot/app credential and create a replacement if a Slack integration is needed. Enter replacements only in your secret manager or a local `.env`; never paste them here or commit them.

**Before public:** Complete this rotation before making the Cookbook public.

## Priority 2 — Visibility

**What I need:** Make the ML-AWS, Cookbook, and AICA repositories public after their credentials and keys are handled.

**Why:** Streamlit Community Cloud free hosting requires public repositories for these demos.

**Exact steps:** After rotation and provider setup, change repository visibility to public on GitHub for:

- `MohammedTabarakAhmed/Machine-Learning`
- `MohammedTabarakAhmed/LLM-Agent-Cookbook`
- `MohammedTabarakAhmed/AICA`

Keep `MohammedTabarakAhmed/integrated-traffic-management` private unless you intentionally choose otherwise. ITMS now has passing Java unit builds, but its Docker fine/Kafka walkthrough is not yet runtime-verified.

## Priority 3 — Streamlit deployments

**Repos:** ML-AWS, Cookbook, AICA

**What I need:** Create the owner-side Streamlit Community Cloud deployments.

**ML-AWS exact setup:**

1. Sign in at [share.streamlit.io](https://share.streamlit.io) with GitHub.
2. Choose `MohammedTabarakAhmed/Machine-Learning`, default branch `main`, main file `app.py`.
3. Add no provider secret; optional names are `DEMO_ENABLED` and `MAX_DAILY_REQUESTS`.
4. Deploy, then replace `[Live demo](PASTE_STREAMLIT_URL_HERE)` with the deployed URL.

**Cookbook exact setup:**

1. Sign in at [share.streamlit.io](https://share.streamlit.io) with GitHub.
2. Choose `MohammedTabarakAhmed/LLM-Agent-Cookbook`, default branch `main`, main file `app.py`.
3. Add only the secret name `GROQ_API_KEY` in Streamlit Secrets, plus optional `GROQ_MODEL`, `DEMO_ENABLED`, and `MAX_DAILY_REQUESTS`.
4. Deploy, then replace `[Live demo](PASTE_STREAMLIT_URL_HERE)` with the deployed URL.

**AICA exact setup:**

1. Sign in at [share.streamlit.io](https://share.streamlit.io) with GitHub.
2. Choose `MohammedTabarakAhmed/AICA`, default branch `main`, main file `app.py`.
3. Add `GROQ_API_KEY` and/or `GEMINI_API_KEY` by secret name, plus optional `GROQ_MODEL`, `GEMINI_MODEL`, `DEMO_MODE=true`, `DEMO_ENABLED`, and `MAX_DAILY_REQUESTS`.
4. Deploy, then replace `[Live demo](PASTE_STREAMLIT_URL_HERE)` with the deployed URL.

Never enter or paste secret values into Git, README files, chat, or this file.

## Priority 4 — Complete the ITMS runtime check

**Repo:** ITMS

**What I need:** A host with enough Docker memory and uninterrupted startup time to run the full stack.

**Exact steps:**

```bash
cd integrated-traffic-management
make up
make seed
```

Allocate at least 8 GB to Docker; 16 GB or more is safer. If `make up` reports healthy containers and the portal opens, verify:

- a violation-created fine appears,
- `itms.violation.recorded` fires,
- `itms.violation.points-warning` fires at 12/18 points,
- `itms.violation.licence-suspended` fires at 24 points.

The Java build passed and ITMS is pushed, but this environment stopped the Docker startup during service health startup due local resource/time constraints. The Docker runtime remains unverified.

**Decision:** default to recording the walkthrough video only after a successful runtime check; if you want a shorter setup video now, say so.

## Priority 5 — Resume and project-choice decisions

**What I need:** Decide which project should be featured first on a resume.

**Suggested default:** ML-AWS should be first because it is the most visible Streamlit catalog and has the largest verified local test/UI coverage.

**What I need:** Decide whether to record the ITMS walkthrough immediately or wait until Docker runtime checks pass.

**Suggested default:** Wait until `make up`, `make seed`, fine creation, and the three Kafka event checks pass.

## Cannot complete locally

- Screenshots: headless desktop and 390 px viewport reviews were possible, but no persistent screenshot attachment tool was used in this run.
- Cookbook fake-key HTTP 401: live provider network did not return 401; mocked test mapping passed.
- AICA fake-key HTTP 401/403: live provider network did not return authentication status; mocked test mappings passed.
- ITMS Docker stack: not completed within this environment timeout. Maven 3.9.9, Docker, and Docker Compose are available, and all Maven modules passed, but runtime fine/Kafka checks remain open.
