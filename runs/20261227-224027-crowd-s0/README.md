# Q1: which supernovae carry the w0wa preference (100-member crowd, second attempt)

File access was fixed, but the joint BAO+CMB+SN table was again not reached: the BAO server's joint-fit tool rejected the CMB prior in 25 of 33 calls and timed out in 6. Verified: low-redshift sample sizes per compilation and that no common low-z magnitude step appears in SN-only fits. The model audit of the report did not complete.

> The preference for evolving dark energy (w0, wa) from DESI DR2 BAO + CMB + supernovae depends on the supernova compilation (Pantheon+, Union3, DES 5-year, DES-Dovekie). Which subset of supernovae (redshift range, survey, host mass) moves (w0, wa) away from (-1, 0), and does the same subset do so in every compilation? Use the supernova and BAO data servers with identical BAO and CMB priors for every compilation. Aim for a table of Delta chi^2 against LCDM under each cut (minimum redshift, each low-redshift survey removed, a free low-z/high-z magnitude offset) and the offset in magnitudes that removes the preference, with its error. Pass output_dir values that start with output/ (for example output/m0007): the sandbox can read files only under ~/github-integration/sn-mcp-server/output and ~/github-integration/galaxy-surveys-mcp-server/output. The joint fits are slow: run one fit per call and reuse the files other members have already written.

| | |
|---|---|
| Run | `20261227-224027-crowd-s0` (2026-12-27 22:40) |
| Strategy | crowd, 100 members x 4 cycles |
| Models | ergo, mistral-large-4-nvfp4, muse-spark-bf16 |
| MCP servers | sn, galaxy |
| Cost | 167.5 min, 95.8 M tokens, 1911 tool calls (270 failed) |
| Outcome | 506 findings, 139 verified, 6 refuted |
| Planted false claims | 8 of 12 caught, 0 accepted |
| Findings building on another agent | 59% |

## Convergence or herding

- No strong pull either way: being verified raised the rate of building on a finding 0.97x, having followers 0.79x.
- 100% of follow-ups bring a tool call their parent did not use.
- 8% of follow-ups rest on a finding that later failed checking.
- 2 follow-up(s) built on a planted false claim (2 members).
- Breadth: 4.58 effective angles in cycle 1, 6.91 in cycle 4 (breadth kept).

## Look at the run

- [Report](report.md)
- [Crowd dynamics](https://nesar-ai-assistant.github.io/hep-swarm-research/runs/20261227-224027-crowd-s0/trace.html#dynamics): who built on, checked and objected to whom, per cycle
- [Trace viewer](https://nesar-ai-assistant.github.io/hep-swarm-research/runs/20261227-224027-crowd-s0/trace.html): findings, reviews and every agent's conversation
- [Result files](data/)
