# Do supernova compilations drive evolving dark energy under identical BAO+CMB priors

The requested identical-prior Δχ² against ΛCDM versus redshift, survey-removal and low-/high-z offset cuts was not computed, so the supernova-driven (w0, wa) preference remains untested. Inputs were staged: 1590 Pantheon+ and 1829 DES-SN5YR SNe with 13-point DESI DR2 BAO and 100θ*=1.0411±0.00031 CMB prior; SN-only fits are consistent with ΛCDM.

> The preference for evolving dark energy (w0, wa) from DESI DR2 BAO + CMB + supernovae depends on the supernova compilation (Pantheon+, Union3, DES 5-year, DES-Dovekie). Which subset of supernovae (redshift range, survey, host mass) moves (w0, wa) away from (-1, 0), and does the same subset do so in every compilation? Use the supernova and BAO data servers with identical BAO and CMB priors for every compilation. Aim for a table of Delta chi^2 against LCDM under each cut (minimum redshift, each low-redshift survey removed, a free low-z/high-z magnitude offset) and the offset in magnitudes that removes the preference, with its error.

| | |
|---|---|
| Run | `20261227-194039-crowd-s0` (2026-12-27 19:40) |
| Strategy | crowd, 100 members x 4 cycles |
| Models | ergo, mistral-large-4-nvfp4, muse-spark-bf16 |
| MCP servers | sn, galaxy |
| Cost | 62.6 min, 54.2 M tokens, 1553 calls to MCP tools (289 failed), 306 to built-in helpers, 235 runs of code the agents wrote (113 failed) |
| Outcome | 429 findings, 99 verified, 2 refuted |
| Planted false claims | 9 of 12 caught, 0 accepted |
| Findings building on another agent | 52% |

## Convergence or herding

- Too few follow-ups of shown findings to compare verified with popular (smallest group: 12, needs 20).
- 99% of follow-ups bring a tool call their parent did not use.
- 6% of follow-ups rest on a finding that later failed checking.
- 0 follow-up(s) built on a planted false claim.
- Breadth: 5.08 effective angles in cycle 1, 9.63 in cycle 4 (breadth kept).

## Look at the run

- [Paper](paper/paper.pdf): the scientific content of the run, written as a physics paper ([LaTeX source and figures](paper/))
- [Report](report.md): what the swarm did and how far it got
- [Crowd dynamics](https://nesar-ai-assistant.github.io/hep-swarm-research/runs/20261227-194039-crowd-s0/trace.html#dynamics): who built on, checked and objected to whom, per cycle
- [Trace viewer](https://nesar-ai-assistant.github.io/hep-swarm-research/runs/20261227-194039-crowd-s0/trace.html): findings, reviews and every agent's conversation
- [Result files](data/)
