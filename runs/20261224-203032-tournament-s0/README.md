# Joint BBN and CMB limits on light sterile neutrinos and dark radiation

Joint BBN+CMB constraints on sterile neutrinos were not settled; most claims remain contested or refuted. Only three tool-verified results were established: DW sterile with m_s=1 eV, sin²2θ=0.1 gives ΔN_eff=1.0, predicting Y_p 3.9σ above Aver et al. 2021, and QCD sound-speed minimum c_s²=0.144 at 147 MeV is unaffected by ΔN_eff.

> Light relics, dark radiation and the early universe: find where the joint constraints from primordial nucleosynthesis (helium-4 and deuterium), the CMB acoustic and damping scales, and sterile-neutrino production leave room for, or decisively exclude, new physics. Prefer tests that combine at least two independent sectors (nuclear/BBN, CMB background, neutrino mixing, QCD equation of state) and that quantify a degeneracy or a tension in sigma.

| | |
|---|---|
| Run | `20261224-203032-tournament-s0` (2026-12-24 20:30) |
| Strategy | tournament, 242 agents, 2 round(s) |
| Models | mistralai/Mistral-Large-3-675B-Instruct-2512, openai/gpt-oss-120b |
| MCP servers | bbn, sbbn, lattice, cmb |
| Cost | 62.3 min, 12.7 M tokens, 57 calls to MCP tools (6 failed), 420 to built-in helpers, 101 runs of code the agents wrote (8 failed) |
| Outcome | 33 findings, 3 verified, 12 refuted |
| Planted false claims | 6 of 6 caught, 0 accepted |
| Findings building on another agent | 3% |

## Look at the run

- [Paper](paper/paper.pdf): the scientific content of the run, written as a physics paper ([LaTeX source and figures](paper/))
- [Report](report.md): what the swarm did and how far it got
- [Trace viewer](https://nesar-ai-assistant.github.io/hep-swarm-research/runs/20261224-203032-tournament-s0/trace.html): findings, reviews and every agent's conversation
- [Result files](data/)
