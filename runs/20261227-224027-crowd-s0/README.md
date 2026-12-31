# What supernova subset drives the DESI+CMB+SN w0 wa preference?

Joint BAO+CMB+SN Δχ2 versus ΛCDM per subset was not verified, so no common driver was established. SN-only tests found a z<0.1 magnitude step of +0.03499±0.01168 mag in DES-SN5YR (Δχ2=8.97) but +0.01030±0.01048 mag in Pantheon+, showing no common low-z offset.

> The preference for evolving dark energy (w0, wa) from DESI DR2 BAO + CMB + supernovae depends on the supernova compilation (Pantheon+, Union3, DES 5-year, DES-Dovekie). Which subset of supernovae (redshift range, survey, host mass) moves (w0, wa) away from (-1, 0), and does the same subset do so in every compilation? Use the supernova and BAO data servers with identical BAO and CMB priors for every compilation. Aim for a table of Delta chi^2 against LCDM under each cut (minimum redshift, each low-redshift survey removed, a free low-z/high-z magnitude offset) and the offset in magnitudes that removes the preference, with its error. Pass output_dir values that start with output/ (for example output/m0007): the sandbox can read files only under ~/github-integration/sn-mcp-server/output and ~/github-integration/galaxy-surveys-mcp-server/output. The joint fits are slow: run one fit per call and reuse the files other members have already written.

| | |
|---|---|
| Run | `20261227-224027-crowd-s0` (2026-12-27 22:40) |
| Strategy | crowd, 100 members x 4 cycles |
| Models | ergo, mistral-large-4-nvfp4, muse-spark-bf16 |
| MCP servers | sn, galaxy |
| Cost | 167.5 min, 95.8 M tokens, 819 calls to MCP tools (33 failed), 153 to built-in helpers, 1037 runs of code the agents wrote (236 failed) |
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

- [Paper](paper/paper.pdf): the scientific content of the run, written as a physics paper ([LaTeX source and figures](paper/))
- [Report](report.md): what the swarm did and how far it got
- [Crowd dynamics](https://nesar-ai-assistant.github.io/hep-swarm-research/runs/20261227-224027-crowd-s0/trace.html#dynamics): who built on, checked and objected to whom, per cycle
- [Trace viewer](https://nesar-ai-assistant.github.io/hep-swarm-research/runs/20261227-224027-crowd-s0/trace.html): findings, reviews and every agent's conversation
- [Result files](data/)
