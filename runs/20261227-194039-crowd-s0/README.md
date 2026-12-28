# Q1: which supernovae carry the w0wa preference (100-member crowd, first attempt)

Question 1 of the question list. The crowd staged and verified the inputs but did not reach the joint fits: members' sandbox code could not read files the data servers wrote outside their output folders, and the supernova server's queue refused many calls.

> The preference for evolving dark energy (w0, wa) from DESI DR2 BAO + CMB + supernovae depends on the supernova compilation (Pantheon+, Union3, DES 5-year, DES-Dovekie). Which subset of supernovae (redshift range, survey, host mass) moves (w0, wa) away from (-1, 0), and does the same subset do so in every compilation? Use the supernova and BAO data servers with identical BAO and CMB priors for every compilation. Aim for a table of Delta chi^2 against LCDM under each cut (minimum redshift, each low-redshift survey removed, a free low-z/high-z magnitude offset) and the offset in magnitudes that removes the preference, with its error.

| | |
|---|---|
| Run | `20261227-194039-crowd-s0` (2026-12-27 19:40) |
| Strategy | crowd, 100 members x 4 cycles |
| Models | ergo, mistral-large-4-nvfp4, muse-spark-bf16 |
| MCP servers | sn, galaxy |
| Cost | 62.6 min, 54.2 M tokens, 1972 tool calls (402 failed) |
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

- [Report](report.md)
- [Crowd dynamics](https://nesar-ai-assistant.github.io/hep-swarm-research/runs/20261227-194039-crowd-s0/trace.html#dynamics): who built on, checked and objected to whom, per cycle
- [Trace viewer](https://nesar-ai-assistant.github.io/hep-swarm-research/runs/20261227-194039-crowd-s0/trace.html): findings, reviews and every agent's conversation
- [Result files](data/)
