# Are light relics and sterile neutrinos allowed by BBN and CMB?

At fixed Ωbh2=0.02237 standard BBN with ΔNeff=0 gives Yp and D/H consistent with Planck Neff=2.99±0.17, 0.32σ from 3.044, and a fully thermalized ΔNeff=1 sterile is excluded at 6.2σ in Neff with Δχ2_BBN=23.1 and overclosure. Limits assumed fixed baryon density and τn without full marginalization, and resonant DW production was not tested.

> Light relics, dark radiation and the early universe: find where the joint constraints from primordial nucleosynthesis (helium-4 and deuterium), the CMB acoustic and damping scales, and sterile-neutrino production leave room for, or decisively exclude, new physics. Quantify degeneracies and tensions in sigma.

| | |
|---|---|
| Run | `20261225-232803-crowd-s0` (2026-12-25 23:28) |
| Strategy | crowd, 24 members x 4 cycles |
| Models | ergo, mistral-large-4-nvfp4, muse-spark-bf16 |
| MCP servers | bbn, sbbn, lattice, cmb |
| Cost | 55.5 min, 15.3 M tokens, 196 calls to MCP tools (49 failed), 309 to built-in helpers, 51 runs of code the agents wrote (9 failed) |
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

- [Paper](paper/paper.pdf): the scientific content of the run, written as a physics paper ([LaTeX source and figures](paper/))
- [Report](report.md): what the swarm did and how far it got
- [Crowd dynamics](https://nesar-ai-assistant.github.io/hep-swarm-research/runs/20261225-232803-crowd-s0/trace.html#dynamics): who built on, checked and objected to whom, per cycle
- [Trace viewer](https://nesar-ai-assistant.github.io/hep-swarm-research/runs/20261225-232803-crowd-s0/trace.html): findings, reviews and every agent's conversation
- [Result files](data/)
