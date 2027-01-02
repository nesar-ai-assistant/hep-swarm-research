# Joint BBN, CMB and sterile limits on light relics and dark radiation?

No joint BBN+CMB limit was established; the full likelihood grid and ACT baseline remain pending. BBN alone verified ΔN_eff<0.548 at 95% and excludes a fully thermalized eV sterile at 6.2σ (Δχ²=23.1).

> Light relics, dark radiation and the early universe: find where the joint constraints from primordial nucleosynthesis (helium-4 and deuterium), the CMB acoustic and damping scales, and sterile-neutrino production leave room for, or decisively exclude, new physics. Quantify degeneracies and tensions in sigma.

| | |
|---|---|
| Run | `20261231-055120-crowd-s0` (2026-12-31 05:51) |
| Strategy | crowd, 24 members x 4 cycles |
| Models | ergo, mistral-large-4-nvfp4, muse-spark-bf16 |
| MCP servers | bbn, sbbn, lattice, cmb |
| Cost | 434.8 min, 18.4 M tokens, 430 calls to MCP tools (131 failed), 28 to built-in helpers, 52 agent-written scripts run (19 failed) |
| Outcome | 138 findings, 40 verified, 2 refuted |
| Planted false claims | 4 of 6 caught, 0 accepted |
| Findings building on another agent | 49% |

## Convergence or herding

- Too few follow-ups of shown findings to compare verified with popular (smallest group: 3, needs 20).
- 94% of follow-ups bring a tool call their parent did not use.
- 13% of follow-ups rest on a finding that later failed checking.
- 0 follow-up(s) built on a planted false claim.
- Breadth: 8.86 effective angles in cycle 1, 5.93 in cycle 4 (the crowd narrowed).

## Look at the run

- [Paper](paper/paper.pdf): the scientific content of the run, written as a physics paper ([LaTeX source and figures](paper/))
- [Report](report.md): what the swarm did and how far it got
- [Crowd dynamics](https://nesar-ai-assistant.github.io/hep-swarm-research/runs/20261231-055120-crowd-s0/trace.html#dynamics): who built on, checked and objected to whom, per cycle
- [Trace viewer](https://nesar-ai-assistant.github.io/hep-swarm-research/runs/20261231-055120-crowd-s0/trace.html): findings, reviews and every agent's conversation
- [Result files](data/)
