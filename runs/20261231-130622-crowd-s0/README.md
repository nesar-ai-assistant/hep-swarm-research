# Joint BBN and CMB constraints on light sterile neutrinos and dark radiation

Verified BBN excludes fully thermalized BEST sterile at Δχ2=23.1 and limits extra radiation to ΔN_eff<0.548 at 95%, with Planck N_eff=2.99±0.17 consistent with SM; BBN-allowed keV Dodelson-Widrow points overclose. No verified CMB damping-tail ΔN_eff scan from bandpowers was established and the partial-thermalization mapping remains approximate.

> Light relics, dark radiation and the early universe: find where the joint constraints from primordial nucleosynthesis (helium-4 and deuterium), the CMB acoustic and damping scales, and sterile-neutrino production leave room for, or decisively exclude, new physics. Quantify degeneracies and tensions in sigma.

| | |
|---|---|
| Run | `20261231-130622-crowd-s0` (2026-12-31 13:06) |
| Strategy | crowd, 120 members x 4 cycles |
| Models | ergo, mistral-large-4-nvfp4, muse-spark-bf16 |
| MCP servers | bbn, sbbn, lattice, cmb |
| Cost | 325.2 min, 82.0 M tokens, 2239 calls to MCP tools (673 failed), 147 to built-in helpers, 198 agent-written scripts run (115 failed) |
| Outcome | 801 findings, 295 verified, 7 refuted |
| Planted false claims | 10 of 12 caught, 0 accepted |
| Findings building on another agent | 45% |

## Convergence or herding

- Too few follow-ups of shown findings to compare verified with popular (smallest group: 10, needs 20).
- 90% of follow-ups bring a tool call their parent did not use.
- 4% of follow-ups rest on a finding that later failed checking.
- 0 follow-up(s) built on a planted false claim.
- Breadth: 8.99 effective angles in cycle 1, 9.06 in cycle 4 (breadth kept).

## Look at the run

- [Paper](paper/paper.pdf): the scientific content of the run, written as a physics paper ([LaTeX source and figures](paper/))
- [Report](report.md): what the swarm did and how far it got
- [Crowd dynamics](https://nesar-ai-assistant.github.io/hep-swarm-research/runs/20261231-130622-crowd-s0/trace.html#dynamics): who built on, checked and objected to whom, per cycle
- [Trace viewer](https://nesar-ai-assistant.github.io/hep-swarm-research/runs/20261231-130622-crowd-s0/trace.html): findings, reviews and every agent's conversation
- [Result files](data/)
