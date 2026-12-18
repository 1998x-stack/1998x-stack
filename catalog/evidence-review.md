# Evidence review — 2026-12-18

This review is based on repository README excerpts, not independent execution. Status claims are maintainer-reported.

| Project | Evidence observed | Limitation / next verification |
|---|---|---|
| Generative-UI | V4 design search, five composition policies, geometry-based critic | Re-run evaluations and compare against single-pass generation |
| Agentic-Supply-Chain-Lab | Offline harness, traditional optimization, paired direct-decision experiments | Live model evaluation and negotiated coordination remain future work |
| ddz-rl-lab | v11 branch, deterministic simulator, DMC, cross-play, safe retries | No claim of convergence; independently reproduce win rates |
| Weight-Space-Programming | Checkpoint replay, tensor SHA256 verification, CPU forward and generation | Independent MATH-500 GPU scores and mechanism reproduction remain incomplete |
| pi-memory | P1 preview, scoped FTS5, approved notes, reported 3/3 Linux CI | Automatic capture, Wiki/L3 and Dreaming not implemented |
| qwen-swe-agent | Minimal coding agent, restricted shell, edit/undo, trace logging | Experimental; no independently verified SWE-bench score |
| mini-vllm | Versioned serving runtime, batching, paged KV, speculative decoding | Educational implementation; benchmark against production systems before performance claims |
| graphRagX | V2.3, four retrieval modes and pluggable backends | Compare retrieval quality and cost on fixed datasets |
| math-html-lesson | V2.7, offline HTML lessons and reusable SVG components | Validate mathematical correctness and learning outcomes separately |
| MuJoCo-Environment-Console | Self-hosted simulation and PPO/SAC training console | Reproduce deployment and training results |
| tjnj-analysis | Shanghai yearbook downloader and reproducible research pipeline | Coverage and dataset completeness not verified |
| Olah-style-posts | Evidence-oriented technical writing workflow and validation badge | Inspect generated articles and independently validate claims |

## Review rubric

Assess documentation, reproducibility, tests, experimental evidence, maintenance and originality separately. Unknown is not zero. Do not infer production readiness from README badges, repository size or stars. Keep upstream attribution and distinguish reproduction from novel research.

## Portfolio priorities

Lead with agent systems, model infrastructure and decision intelligence. Use interactive mathematics and visualization as supporting evidence of communication and product engineering. Maintain tutorials and exploratory repositories in the catalog rather than promoting every repository to flagship status.
