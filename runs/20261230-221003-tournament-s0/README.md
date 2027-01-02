# Can a sterile neutrino survive joint BBN and CMB constraints?

A narrow island at ΔN_eff=0.03981 survives with a 1.59σ combined BBN+CMB pull, while the thermalized BEST point is excluded at 8.27σ. No map-level ΔN_eff or conditional tension curve was reached because the chains do not sample N_eff and the wrapper's n_ν switch is inert.

> Light relics, dark radiation and the early universe: find where the joint constraints from primordial nucleosynthesis (helium-4 and deuterium), the CMB acoustic and damping scales, and sterile-neutrino production leave room for, or decisively exclude, new physics. Prefer tests that combine at least two independent sectors (nuclear/BBN, CMB background, neutrino mixing, QCD equation of state) and that quantify a degeneracy or a tension in sigma.

| | |
|---|---|
| Run | `20261230-221003-tournament-s0` (2026-12-30 22:10) |
| Strategy | tournament, 313 agents, 2 round(s) |
| Models | ergo, mistral-large-4-nvfp4, muse-spark-bf16 |
| MCP servers | bbn, sbbn, lattice, cmb |
| Cost | 263.5 min, 24.0 M tokens, 494 calls to MCP tools (67 failed), 118 to built-in helpers, 176 agent-written scripts run (86 failed) |
| Outcome | 34 findings, 23 verified, 1 refuted |
| Planted false claims | 6 of 6 caught, 0 accepted |
| Findings building on another agent | 65% |

## Look at the run

- [Paper](paper/paper.pdf): the scientific content of the run, written as a physics paper ([LaTeX source and figures](paper/))
- [Report](report.md): what the swarm did and how far it got
- [Trace viewer](https://nesar-ai-assistant.github.io/hep-swarm-research/runs/20261230-221003-tournament-s0/trace.html): findings, reviews and every agent's conversation
- [Result files](data/)
