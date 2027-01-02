# Do cluster surveys agree at common cosmology and mass scale?

No selection-modelled sigma8 per catalogue was established; raw no-selection profile sigma8 values are diagnostics only. Cross-matches established PSZ2 masses 17-25% low versus SPT-SZ/ACT/eRASS1 (PSZ2/SPT-SZ 0.827±0.026, 81 matches), while ACT/SPT-SZ agree at 0.968±0.012 (419 matches).

> eROSITA's first-survey cluster cosmology gives a high S8 consistent with the CMB, the Planck SZ counts historically gave a low value, and SPT and ACT lie between. At a common cosmology and mass definition, are the abundances of the cluster catalogues (eRASS1, PSZ2, ACT DR6, SPT-SZ, SPT-ECS, DES Y6) mutually consistent, and what relative mass bias reconciles them? Use the cluster data server: cross-match catalogues and measure mass ratios against redshift and mass, predict counts at a Planck cosmology for each selection function, and profile sigma8 per catalogue. Aim for sigma8 per catalogue under one mass scale and the mass-bias factor per catalogue that brings them together, with errors. Pass output_dir values that start with output/ (for example output/m0007): the sandbox can read files only under ~/github-integration/clusters-mcp-server/output.

| | |
|---|---|
| Run | `20261231-232054-crowd-s0` (2026-12-31 23:20) |
| Strategy | crowd, 100 members x 4 cycles |
| Models | ergo, mistral-large-4-nvfp4, muse-spark-bf16 |
| MCP servers | clusters |
| Cost | 89.0 min, 37.0 M tokens, 1636 calls to MCP tools (64 failed), 35 to built-in helpers, 201 agent-written scripts run (61 failed) |
| Outcome | 642 findings, 116 verified, 1 refuted |
| Planted false claims | 9 of 12 caught, 0 accepted |
| Findings building on another agent | 43% |

## Convergence or herding

- Too few follow-ups of shown findings to compare verified with popular (smallest group: 7, needs 20).
- 100% of follow-ups bring a tool call their parent did not use.
- 6% of follow-ups rest on a finding that later failed checking.
- 0 follow-up(s) built on a planted false claim.
- Breadth: 7.86 effective angles in cycle 1, 5.27 in cycle 4 (the crowd narrowed).

## Look at the run

- [Paper](paper/paper.pdf): the scientific content of the run, written as a physics paper ([LaTeX source and figures](paper/))
- [Report](report.md): what the swarm did and how far it got
- [Crowd dynamics](https://nesar-ai-assistant.github.io/hep-swarm-research/runs/20261231-232054-crowd-s0/trace.html#dynamics): who built on, checked and objected to whom, per cycle
- [Trace viewer](https://nesar-ai-assistant.github.io/hep-swarm-research/runs/20261231-232054-crowd-s0/trace.html): findings, reviews and every agent's conversation
- [Result files](data/)
