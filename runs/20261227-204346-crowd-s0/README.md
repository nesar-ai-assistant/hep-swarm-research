# Q41: are cluster counts consistent across catalogues (100-member crowd)

Reached pairwise mass ratios between catalogues and raw-count sigma8 per catalogue; no joint fit with selection functions. The report writer failed at the end of the run and the report was rewritten from the ledgers afterwards; the model audit of the report did not complete (citations were checked in code: 0 problems).

> eROSITA's first-survey cluster cosmology gives a high S8 consistent with the CMB, the Planck SZ counts historically gave a low value, and SPT and ACT lie between. At a common cosmology and mass definition, are the abundances of the cluster catalogues (eRASS1, PSZ2, ACT DR6, SPT-SZ, SPT-ECS, DES Y6) mutually consistent, and what relative mass bias reconciles them? Use the cluster data server: cross-match catalogues and measure mass ratios against redshift and mass, predict counts at a Planck cosmology for each selection function, and profile sigma8 per catalogue. Aim for sigma8 per catalogue under one mass scale and the mass-bias factor per catalogue that brings them together, with errors. Pass output_dir values that start with output/ (for example output/m0007): the sandbox can read files only under ~/github-integration/clusters-mcp-server/output.

| | |
|---|---|
| Run | `20261227-204346-crowd-s0` (2026-12-27 20:43) |
| Strategy | crowd, 100 members x 4 cycles |
| Models | ergo, mistral-large-4-nvfp4, muse-spark-bf16 |
| MCP servers | clusters |
| Cost | 80.8 min, 43.4 M tokens, 1950 tool calls (136 failed) |
| Outcome | 784 findings, 129 verified, 1 refuted |
| Planted false claims | 8 of 12 caught, 0 accepted |
| Findings building on another agent | 55% |

## Convergence or herding

- No strong pull either way: being verified raised the rate of building on a finding 0.63x, having followers 0.88x.
- 100% of follow-ups bring a tool call their parent did not use.
- 2% of follow-ups rest on a finding that later failed checking.
- 0 follow-up(s) built on a planted false claim.
- Breadth: 5.81 effective angles in cycle 1, 5.93 in cycle 4 (breadth kept).

## Look at the run

- [Report](report.md)
- [Crowd dynamics](https://nesar-ai-assistant.github.io/hep-swarm-research/runs/20261227-204346-crowd-s0/trace.html#dynamics): who built on, checked and objected to whom, per cycle
- [Trace viewer](https://nesar-ai-assistant.github.io/hep-swarm-research/runs/20261227-204346-crowd-s0/trace.html): findings, reviews and every agent's conversation
- [Result files](data/)
