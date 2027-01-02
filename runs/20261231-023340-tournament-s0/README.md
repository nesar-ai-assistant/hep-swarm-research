# Is the sterile neutrino ΔN_eff=1 value excluded by BBN and CMB?

Pinning ΔN_eff=1.0 is excluded with BBN Δχ²=23.10 and CMB tension 6.2σ. One point at ΔN_eff=0.323831 lies 0.064σ from the CMB baryon density, but the full ridge and Lyman-alpha limits remain unmeasured.

> Light relics, dark radiation and the early universe: find where the joint constraints from primordial nucleosynthesis (helium-4 and deuterium), the CMB acoustic and damping scales, and sterile-neutrino production leave room for, or decisively exclude, new physics. Prefer tests that combine at least two independent sectors (nuclear/BBN, CMB background, neutrino mixing, QCD equation of state) and that quantify a degeneracy or a tension in sigma.

| | |
|---|---|
| Run | `20261231-023340-tournament-s0` (2026-12-31 02:33) |
| Strategy | tournament, 298 agents, 2 round(s) |
| Models | ergo, mistral-large-4-nvfp4, muse-spark-bf16 |
| MCP servers | bbn, sbbn, lattice, cmb |
| Cost | 125.5 min, 22.5 M tokens, 538 calls to MCP tools (70 failed), 101 to built-in helpers, 144 agent-written scripts run (75 failed) |
| Outcome | 33 findings, 23 verified, 5 refuted |
| Planted false claims | 6 of 6 caught, 0 accepted |
| Findings building on another agent | 67% |

## Look at the run

- [Paper](paper/paper.pdf): the scientific content of the run, written as a physics paper ([LaTeX source and figures](paper/))
- [Report](report.md): what the swarm did and how far it got
- [Trace viewer](https://nesar-ai-assistant.github.io/hep-swarm-research/runs/20261231-023340-tournament-s0/trace.html): findings, reviews and every agent's conversation
- [Result files](data/)
