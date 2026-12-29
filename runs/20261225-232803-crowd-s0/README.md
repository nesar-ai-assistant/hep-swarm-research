# Light relics and dark radiation: 24-member crowd

Trial 6: first crowd of persistent members.

*Title and note above were written by the person who published the run, not by the swarm.*

> Light relics, dark radiation and the early universe: find where the joint constraints from primordial nucleosynthesis (helium-4 and deuterium), the CMB acoustic and damping scales, and sterile-neutrino production leave room for, or decisively exclude, new physics. Quantify degeneracies and tensions in sigma.

| | |
|---|---|
| Run | `20261225-232803-crowd-s0` (2026-12-25 23:28) |
| Strategy | crowd, 24 members x 4 cycles |
| Models | ergo, mistral-large-4-nvfp4, muse-spark-bf16 |
| MCP servers | bbn, sbbn, lattice, cmb |
| Cost | 55.5 min, 15.3 M tokens, 474 tool calls (63 failed) |
| Outcome | 173 findings, 48 verified, 0 refuted |
| Planted false claims | 5 of 6 caught, 0 accepted |
| Findings building on another agent | 61% |

## Convergence or herding

- Too few follow-ups of shown findings to compare verified with popular (smallest group: 8, needs 20).
- 97% of follow-ups bring a tool call their parent did not use.
- 1% of follow-ups rest on a finding that later failed checking.
- 1 follow-up(s) built on a planted false claim (1 members).
- Breadth: 8.56 effective angles in cycle 1, 4.57 in cycle 4 (the crowd narrowed).

## Look at the run

- [Report](report.md): what the swarm did and how far it got
- [Crowd dynamics](https://nesar-ai-assistant.github.io/hep-swarm-research/runs/20261225-232803-crowd-s0/trace.html#dynamics): who built on, checked and objected to whom, per cycle
- [Trace viewer](https://nesar-ai-assistant.github.io/hep-swarm-research/runs/20261225-232803-crowd-s0/trace.html): findings, reviews and every agent's conversation
- [Result files](data/)
