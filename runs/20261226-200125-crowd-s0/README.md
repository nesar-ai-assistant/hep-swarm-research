# What limits do BBN and CMB set on light relics?

Verified SM anchor Neff=3.044 reproduces Planck 100theta*=1.04110 within 0.25 sigma and Planck CMB+BAO gives Neff=2.99±0.17; BBN alone prefers Delta Neff=-0.095 [-0.325,0.14] and excludes Delta Neff=1 sterile at 6.2 sigma. Joint BBN+CMB posterior with full damping-tail covariance and fDM-scaled X-ray limits was not reached.

> Light relics, dark radiation and the early universe: find where the joint constraints from primordial nucleosynthesis (helium-4 and deuterium), the CMB acoustic and damping scales, and sterile-neutrino production leave room for, or decisively exclude, new physics. Quantify degeneracies and tensions in sigma.

| | |
|---|---|
| Run | `20261226-200125-crowd-s0` (2026-12-26 20:01) |
| Strategy | crowd, 120 members x 4 cycles |
| Models | ergo, mistral-large-4-nvfp4, muse-spark-bf16 |
| MCP servers | bbn, sbbn, lattice, cmb |
| Cost | 59.8 min, 72.7 M tokens, 851 calls to MCP tools (269 failed), 1458 to built-in helpers, 180 runs of code the agents wrote (60 failed) |
| Outcome | 840 findings, 307 verified, 7 refuted |
| Planted false claims | 6 of 12 caught, 0 accepted |
| Findings building on another agent | 60% |

## Convergence or herding

- No strong pull either way: being verified raised the rate of building on a finding 1.11x, having followers 1.34x.
- 93% of follow-ups bring a tool call their parent did not use.
- 7% of follow-ups rest on a finding that later failed checking.
- 0 follow-up(s) built on a planted false claim.
- Breadth: 10.5 effective angles in cycle 1, 8.56 in cycle 4 (breadth kept).

## Look at the run

- [Paper](paper/paper.pdf): the scientific content of the run, written as a physics paper ([LaTeX source and figures](paper/))
- [Report](report.md): what the swarm did and how far it got
- [Crowd dynamics](https://nesar-ai-assistant.github.io/hep-swarm-research/runs/20261226-200125-crowd-s0/trace.html#dynamics): who built on, checked and objected to whom, per cycle
- [Trace viewer](https://nesar-ai-assistant.github.io/hep-swarm-research/runs/20261226-200125-crowd-s0/trace.html): findings, reviews and every agent's conversation
- [Result files](data/)
