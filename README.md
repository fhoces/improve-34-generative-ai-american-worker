# Improvement of "Generative AI, the American worker, and the future of work" (Kinder, de Souza Briggs, Muro and Liu)

Brookings Metro, web report of 10 October 2024.

**What was improved, and how it was checked: see the report, [IMPROVEMENT-REPORT.md](IMPROVEMENT-REPORT.md).**

**Level since 29 December 2026: 5 of 6.** The census project's match rule changed that day to within 10 percent of the printed number, with no rounding condition; see the note of that date at the end of the report. 29 December 2026: level 4 to 5, match rule changed to within 10 percent of the printed number (was 4 percent and rounding).

This repository holds one improvement made by the census of quantitative analyses of AI and the US economy: Python code, written from the
report by the census project, that computes the share of all US workers in occupations with at least half of their tasks exposed to GPT-4,
from public files. Everything is in `improved/`. It holds none of the authors' materials and no input data.

## Where to get the original materials

- **The report**: https://www.brookings.edu/articles/generative-ai-the-american-worker-and-the-future-of-work/. The authors published no code
  and no data for it. Section 2 of the report of this improvement lists the places searched.
- **Exposure scores by occupation** (Eloundou, Manning, Mishkin and Rock, "GPTs are GPTs", public): https://github.com/openai/GPTs-are-GPTs,
  file `data/occ_level.csv`.
- **Employment by occupation** (US Bureau of Labor Statistics, Occupational Employment and Wage Statistics, May 2022, national, public):
  https://www.bls.gov/oes/tables.htm, file `national_M2022_dl.xlsx`. The site may refuse scripts; download it in a browser.
- The exposure estimates that OpenAI shared with the authors (1,016 occupations, as the report says) are not public.

## Running

Python 3 with pandas and openpyxl. From `improved/`, with the two files placed as `inputs/eloundou/occ_level.csv` and
`inputs/bls/national_M2022_dl.xlsx`:

    python3 code/run_all.py inputs     # main and side shares, checks, diagnostics
    python3 test/test_chain.py         # hand-computed answer on made-up files
    python3 test/plant.py              # four planted errors, each must make the test fail

Hashes of the input files are in `improved/inputs/SOURCES.tsv`.
