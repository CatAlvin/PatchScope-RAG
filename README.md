# PatchScope-RAG

**Graph-augmented Retrieval-Augmented Generation for explainable GitHub issue-to-edit localization.**

> 中文定位：给定一个 GitHub Issue 和修复前的代码仓库，系统返回最可能需要修改的文件、类、函数和测试，并给出可追溯的代码证据与依赖路径。

## Project status

`Planning / scaffold ready` — this repository intentionally starts small. Dependencies and modules will be added only when the corresponding experiment needs them.

## Why this project

A normal document chatbot answers “what does the document say?”. PatchScope-RAG tackles a harder and more measurable question:

> Given a bug report or feature request, which code locations are most likely to require changes, and why?

The project compares four retrieval systems under the same context budget:

1. lexical retrieval (BM25);
2. dense vector retrieval;
3. hybrid retrieval;
4. hybrid retrieval plus code-graph expansion.

The goal is not to claim that graph retrieval always wins. The goal is to identify **when** graph structure helps, when it adds noise, and how much evidence can be retrieved under a limited token budget.

## Planned output

For an issue, the system will produce a ranked report such as:

```text
Likely edit locations
1. src/.../cache.py::invalidate        score: 0.89
2. src/.../keys.py::build_cache_key    score: 0.81
3. tests/.../test_cache.py             score: 0.77

Evidence path
resolve_tenant -> build_cache_key -> invalidate -> test_cache_invalidation

Suggested tests
- default tenant behavior remains unchanged
- keys from different tenants are isolated
```

Every recommendation must include file paths and line ranges from the checked-out repository snapshot.

## Architecture

```text
GitHub issue / benchmark task
            |
            v
    Query normalization
            |
      +-----+------+
      |            |
      v            v
   BM25        Dense vectors
      |            |
      +-----+------+
            v
       Rank fusion
            |
            v
  Code graph expansion
  (imports/calls/tests)
            |
            v
 Context budget + reranking
            |
            v
 DeepSeek grounded analysis
            |
            v
 Ranked symbols + citations + graph
```

## Deliberate scope

### Included

- one main Python repository;
- 20–50 historical issue/patch tasks;
- pre-fix repository snapshots;
- AST-based symbol chunks;
- BM25, dense and hybrid retrieval;
- a lightweight repository graph;
- retrieval evaluation and ablation;
- DeepSeek-generated evidence-grounded reports;
- a small Streamlit demo.

### Excluded from the ten-day MVP

- automatic patch generation;
- multi-agent orchestration;
- Neo4j or a distributed database cluster;
- multi-language parsing;
- full SWE-bench execution;
- training an embedding model;
- production authentication and multi-user hosting.

## Quick start

### Windows PowerShell

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
python -m pytest
python -m patchscope_rag hello
```

### Ubuntu

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
python -m pytest
python -m patchscope_rag hello
```

## Documentation

- [Project specification](docs/PROJECT_SPEC.md)
- [Ten-day roadmap](docs/ROADMAP_10_DAYS.md)
- [Architecture and data contracts](docs/ARCHITECTURE.md)
- [Beginner learning guide](docs/BEGINNER_LEARNING_GUIDE.md)
- [Git and GitHub workflow](docs/GIT_WORKFLOW.md)
- [Experiment log template](docs/EXPERIMENT_LOG.md)

## Data and secrets

Do not commit API keys, downloaded repositories, benchmark snapshots, vector indexes, or large generated artifacts. Copy `.env.example` to `.env`; `.env` is ignored by Git.

## Evaluation target

The final report will include at least:

- File Recall@5 and Recall@10;
- Symbol Recall@10;
- MRR or NDCG@10;
- retrieval latency;
- retrieved context size;
- an error analysis split by single-file and cross-file tasks.

No performance number should appear in this README until it has been reproduced from a saved experiment configuration.

## License

MIT.
