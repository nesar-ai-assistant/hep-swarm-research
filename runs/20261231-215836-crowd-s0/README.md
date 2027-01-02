# Which supernova subset drives DESI DR2 BAO plus CMB w0 wa preference?

No verified joint DESI DR2 BAO+CMB+SNe w0 wa preference or magnitude offset was established. Verified work staged the identical prior (DESI DR2 13 BAO distances, Planck Om 0.3153±0.007, H0rd 99.17±0.76 km/s) and inventoried four SN compilations (Pantheon+ 1701/1590, DES-SN5YR 1829, Union3 22 nodes, DES-Dovekie 1820); SN-only fits hit the wa prior edge.

> The preference for evolving dark energy (w0, wa) from DESI DR2 BAO + CMB + supernovae depends on the supernova compilation (Pantheon+, Union3, DES 5-year, DES-Dovekie). Which subset of supernovae (redshift range, survey, host mass) moves (w0, wa) away from (-1, 0), and does the same subset do so in every compilation? Use the supernova and BAO data servers with identical BAO and CMB priors for every compilation. Aim for a table of Delta chi^2 against LCDM under each cut (minimum redshift, each low-redshift survey removed, a free low-z/high-z magnitude offset) and the offset in magnitudes that removes the preference, with its error.

| | |
|---|---|
| Run | `20261231-215836-crowd-s0` (2026-12-31 21:58) |
| Strategy | crowd, 100 members x 4 cycles |
| Models | ergo, mistral-large-4-nvfp4, muse-spark-bf16 |
| MCP servers | sn, galaxy |
| Cost | 82.1 min, 47.1 M tokens, 1776 calls to MCP tools (656 failed), 32 to built-in helpers, 149 agent-written scripts run (94 failed) |
| Outcome | 263 findings, 58 verified, 0 refuted |
| Planted false claims | 12 of 12 caught, 0 accepted |
| Findings building on another agent | 41% |

## Convergence or herding

- Too few follow-ups of shown findings to compare verified with popular (smallest group: 2, needs 20).
- 75% of follow-ups bring a tool call their parent did not use.
- 0% of follow-ups rest on a finding that later failed checking.
- 0 follow-up(s) built on a planted false claim.
- Breadth: 5.74 effective angles in cycle 1, 7.06 in cycle 4 (breadth kept).

## Look at the run

- [Paper](paper/paper.pdf): the scientific content of the run, written as a physics paper ([LaTeX source and figures](paper/))
- [Report](report.md): what the swarm did and how far it got
- [Crowd dynamics](https://nesar-ai-assistant.github.io/hep-swarm-research/runs/20261231-215836-crowd-s0/trace.html#dynamics): who built on, checked and objected to whom, per cycle
- [Trace viewer](https://nesar-ai-assistant.github.io/hep-swarm-research/runs/20261231-215836-crowd-s0/trace.html): findings, reviews and every agent's conversation
- [Result files](data/)
