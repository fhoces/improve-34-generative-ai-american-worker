# Generative AI, the American worker, and the future of work (Kinder, de Souza Briggs, Muro and Liu, 2024): code written from the report

The report and what was found are described in [../IMPROVEMENT-REPORT.md](../IMPROVEMENT-REPORT.md).

- `code/settings.json`: every choice the report leaves open, with its place in the report (rater, statistic, threshold, crosswalk, denominator).
- `code/chain.py`: reads the exposure file and the BLS file, joins O*NET occupations to BLS codes, weights by employment and computes the shares.
- `code/run_all.py`: one command, `python3 code/run_all.py inputs [out folder]`; writes `out/checks.txt`, `out/results.txt`, `out/diagnostics.txt`.
- `test/test_chain.py`: a small made-up pair of files with an answer computed by hand (45.0 and 55.0 percent).
- `test/plant.py`: four planted errors (group rows kept, occupations counted instead of workers, a shorter merge key, the maximum instead of the mean), each in a fresh copy; all must make the test fail.
- `log/frozen.txt`: the note written before any result: the target, the match rule, the inputs and every choice. `log/diagnostics-note.txt`: written after the result.
- `out/choices.tsv`: the list of choices with their place in the report.
