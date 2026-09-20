# Agents — A Practical Tour of Agentic AI Patterns

A hands-on reference repository covering the core building blocks of modern agentic AI systems — from basic LLM workflows to RAG variants, human-in-the-loop control, memory, and multi-agent orchestration with **LangChain**, **LangGraph**, and **DeepAgents**. Each folder is a self-contained, runnable example of one specific pattern, meant to be studied and reused rather than treated as a single monolithic app.

## What's Inside

| Folder | Pattern | Description |
|---|---|---|
| [`Workflow/`](./Workflow) | Composable LLM workflows | Prompt chaining, parallelization, routing, orchestrator-worker, and evaluator-optimizer patterns — the standard building blocks for structuring multi-step LLM pipelines. |
| [`GenAI_workflows/`](./GenAI_workflows) | LangChain fundamentals | Agent creation, LLM integration techniques, tool calling & message types, structured output, middleware summarization, and guardrails. |
| [`RAGs/`](./RAGs) | Retrieval-Augmented Generation | Three RAG variants — **Adaptive RAG**, **Agentic RAG**, and **Corrective RAG** — each handling retrieval quality and query routing differently. |
| [`VectorlessRAG/`](./VectorlessRAG) | RAG without a vector DB | Retrieval-augmented generation performed directly over a source PDF ([*Attention Is All You Need*](https://arxiv.org/abs/1706.03762)) without a traditional vector store. |
| [`memory/`](./memory) | Conversational memory | Chatbot with persistent memory, plus a hands-on vector store + retriever walkthrough. |
| [`HITL/`](./HITL) | Human-in-the-Loop | Patterns for pausing an agent graph to collect human approval/input before continuing execution. |
| [`DeepAgents/`](./DeepAgents) | Deep agent architectures | Building a basic "deep agent," context engineering & pluggable backends, and sub-agent delegation — plus a `skills/` library (AWS, LangGraph, Python, report-writing) used to extend agent capability. |
| [`Gateways/`](./Gateways) | Model/provider routing | A smart-router demo and techniques notebook for gateway-style LLM routing across providers/models. |
| [`BlogGeneration/`](./BlogGeneration) | End-to-end LangGraph app | A complete, deployable LangGraph application (not just a notebook) that generates blog content through a defined graph of LLM nodes — see its own README for setup. |

## Why This Repo Exists

Agentic AI tutorials are often scattered across blog posts and isolated snippets. This repo consolidates working, runnable implementations of the patterns that come up repeatedly when building production LLM systems: how to chain steps, when to use a graph instead of a chain, how to retrieve context reliably, how to keep a human in the loop, and how to give an agent long-term memory.

## Tech Stack

- **Orchestration:** LangChain, LangGraph, DeepAgents
- **LLMs:** Groq-hosted models (Llama, GPT-OSS, Qwen)
- **Retrieval:** FAISS and PDF-native retrieval (vectorless)
- **Environments:** Jupyter notebooks for exploration, a standalone `uv`-managed Python project for the deployable app (`BlogGeneration/`)

## Getting Started

Most patterns live as self-contained Jupyter notebooks:

```bash
git clone https://github.com/MohammedTabarakAhmed/Agents.git
cd Agents
pip install -r requirements.txt
jupyter notebook
```

Open any notebook in `RAGs/`, `Workflow/practice/`, `GenAI_workflows/practice/`, `memory/practice/`, `HITL/`, or `DeepAgents/` and run the cells top to bottom. Each notebook expects the relevant LLM/provider API key(s) to be set as environment variables (see the imports at the top of each notebook).

For the deployable **BlogGeneration** LangGraph app specifically:

```bash
cd BlogGeneration
uv sync
uv run app.py
```

## Notes

- These are learning/reference implementations, prioritizing clarity of the pattern over production hardening.
- `VectorlessRAG/1706.03762v7.pdf` is the source paper used to demonstrate retrieval directly over a document.

## License

Available for educational and personal portfolio use.
