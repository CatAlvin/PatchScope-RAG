# PatchScope-RAG

A lightweight graph-augmented retrieval experiment for locating code that is
likely to change in response to a GitHub issue.

## Goal

Given a GitHub issue and the repository snapshot before its fix, rank the files
and code symbols most likely to require modification.

## Methods

1. BM25 retrieval
2. Dense retrieval
3. Hybrid retrieval with Reciprocal Rank Fusion
4. Hybrid retrieval with one-hop code graph expansion

## Evaluation

- File Recall@5
- File Recall@10
- Mean Reciprocal Rank
- Retrieval latency
- Qualitative success and failure cases

## Scope

- One Python repository
- Approximately 20 to 30 historical issues
- AST-based code chunks
- Local embedding index
- Lightweight NetworkX code graph
- DeepSeek used only for evidence-grounded explanation
- No automatic patch generation

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m scripts.step00_check_setup
```

## Project layout
- patchscope/: reusable retrieval logic
- scripts/: runnable experiment steps
- data/: small task definitions
- outputs/: selected metrics and figures
- workspace/: local repositories and generated indexes

---