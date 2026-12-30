# Improvement report: Generative AI, the American worker, and the future of work

| | |
|---|---|
| Study | Generative AI, the American worker, and the future of work |
| Authors | Molly Kinder, Xavier de Souza Briggs, Mark Muro and Sifan Liu (Brookings Metro), 2024 |
| Version used | Web report of 10 October 2024, https://www.brookings.edu/articles/generative-ai-the-american-worker-and-the-future-of-work/ |
| Census score before | 2 of 6: method described in detail; no code or data published |
| Census score after | 5 of 6 since 29 December 2026 (matches, from processed data or inputs as printed), under the match rule of that date: within 10 percent of the printed number (note of 29 December 2026 below). Before: 4 of 6: code written by the census project runs from public files (the cited exposure scores and BLS employment), and the main number does not come out; mark "our code" |
| Date | 28 December 2026 |
| Done by | Claude Opus 5.5 (code, checks, report), under the census project's improvement protocol |
| Cost | 4.13 dollars at API list prices: 1.66 for the searches, the code and its checks and 2.47 for the second check and this repository |

## 1. Summary
The authors published no code and no data, and named their employment source only in chart source lines.
We wrote the calculation from the report's appendix: the GPT-4 exposure scores of the cited study "GPTs are GPTs", weighted by BLS employment for May 2022.
It gives 27.4 percent of all workers in occupations with at least half of their tasks exposed, against "more than 30%" in the report, so the main number is a miss.

## 2. What the authors published
The report is a web page with a methods appendix. Its charts are drawn by a public chart service, and the data of each chart can be read there. They were read in the second check, after the result, and used only to judge the choices (section 6).
Searched on 28 December 2026: the report's page (no link to code or data), GitHub repository search under two sets of terms (nothing), DataCite by title (nothing).
Earlier searches of the census project (November 2026) found nothing in Zenodo, OSF, Harvard Dataverse or the authors' pages.
The appendix says that OpenAI shared its estimates with the authors and that they cover 1,016 occupations.

## 3. What was improved
A Python program (folder `code/`) computes the share of all workers in occupations where at least 50 percent of tasks are exposed, and the share at 10 percent.
Exposure is the "midrange" (beta) score by occupation from GPT-4 ratings, in the public file of "GPTs are GPTs". Occupations are matched to BLS employment by their SOC code and weighted by employment.
Every open choice is a named switch in `code/settings.json`, with its place in the report. Tests (folder `test/`) check the program on a small made-up pair of files with an answer computed by hand.

## 4. How it was checked
The match rule and every choice were written down before any share was computed.
The match rule of the census is written for a point: within 4 percent and, for a number of one or two digits, rounding to the printed digits. The main number is a bound, "more than 30%". It was applied as follows: the words allow values above 30.0 and below 35.0, since the sentence rounds to multiples of five; a match must lie in that range.
- Main number: 27.35 percent against "more than 30%". Miss.
- Side number, workers with at least 10 percent of tasks exposed: 79.87 percent against "some 85%" (a point: 81.6 to 88.4, rounding to 85). Miss.
- Each BLS occupation counted once: passed. BLS detailed employment adds up to 147.88 million against 147.89 million for all occupations: passed. 96.8 percent of all workers matched to an exposure score: passed.
- Made-up files: the program gives the hand-computed 45.0 and 55.0 percent. Four planted errors (BLS group rows kept, occupations counted instead of workers, a merge on a shorter code, the maximum instead of the mean within a code) each make the test fail.
- A run from a clean copy gives the same files.
- Second check, after the result: the exposure by occupation group of Figure 1 is close to the GPT-4 beta score weighted by BLS employment (75.2 against 75.1 percent for computer and mathematical work; on average 2.4 points apart over 22 groups, against 4.6 for the human beta score). This supports the choice of rater and statistic.
- Second check, after the result: with BLS employment for May 2024 the main share is 26.7 percent and the side share 79.8. The release does not explain the miss.
- Diagnostics, run after the result: human ratings give 22.2 percent; "more than" instead of "at least" 50 percent gives 25.5; dividing by matched workers only gives 28.3. Even if every unmatched worker counted as exposed, the share would be at most 30.6.

## 5. What it does not do
It does not reproduce the report's number. The exposure estimates the authors received from OpenAI cover 1,016 occupations; the public file covers 923, and whether the two differ cannot be checked from public material.
The employment counts behind the main number are not named. Figure 2 gives "2022 Jobs" by occupation group that are not the BLS May 2022 counts (10.5 million in management against 9.9 million; 3.4 million in healthcare support against 6.8 million). The authors may have used another source of employment, for example one that also gives the sex of workers, as the gender result needs. This cannot be checked from public material.
It does not build the gender result (36 percent of women, 25 percent of men), which needs employment by occupation and sex.
It does not rebuild the automation estimates or the charts.

## 6. Choices the paper does not state
- Rater: GPT-4 ratings, since the appendix speaks of "the predicted ChatGPT-4 exposure level" and the gender result names GPT-4 ratings. Human ratings: diagnostic only.
- Statistic: beta, the "midrange" score of the appendix.
- Threshold: at least 0.50.
- Employment: BLS Occupational Employment and Wage Statistics, May 2022, national. Figures 1 and 2 carry the year 2022, and Figure 3 gives "2022 Jobs" with BLS in its source line. Tables 1 and 2, also with BLS in their source line, give "Number of Jobs, 2023". The May 2023 file was not used (see section 4 for May 2024).
- Crosswalk: O*NET occupations to SOC codes by their first seven characters, mean within a code; BLS codes that join several SOC codes and end in 0 take the mean of the occupations under them; other codes are unmatched (3.2 percent of workers).
- Denominator: all workers in the BLS total, unmatched occupations counted as not exposed.
The list with places in the report is `out/choices.tsv`.

## 7. How to get the data
- Exposure scores: `data/occ_level.csv` in the public repository https://github.com/openai/GPTs-are-GPTs (Eloundou, Manning, Mishkin and Rock).
- Employment: BLS Occupational Employment and Wage Statistics, May 2022, national file `national_M2022_dl.xlsx`, from https://www.bls.gov/oes/tables.htm (the site may refuse scripts; download it in a browser).
Place them as `inputs/eloundou/occ_level.csv` and `inputs/bls/national_M2022_dl.xlsx`. The repository holds no data.

## 8. How to run it
Python 3 with pandas and openpyxl. From the folder `improved/`, with the two input files placed as in section 7:
`python3 code/run_all.py inputs` writes `out/checks.txt`, `out/results.txt`, `out/diagnostics.txt` and a table of matched occupations (`out/occupations_matched.csv`, left out of the repository).
`python3 test/test_chain.py` and `python3 test/plant.py` run the tests on made-up files.

## 9. Files
- `improved/code/`: `settings.json` (every choice), `chain.py` (the calculation), `run_all.py` (one command for all).
- `improved/test/`: the test on made-up files (`test_chain.py`) and the planted errors (`plant.py`).
- `improved/out/`: checks, results, diagnostics, the results of the tests and the list of choices.
- `improved/log/`: the note written before any result (`frozen.txt`) and the note on the diagnostics written after it.
- `improved/inputs/SOURCES.tsv`: the address, date and sha256 of each input file. The files themselves are not here.

## Note of 29 December 2026: the 10 percent match rule

On 29 December 2026 the project lead changed the census project's match rule: a re-run number matches when it is within 10 percent of the printed number and in the same direction. The condition that it also round to the printed digits was dropped, and a printed bound is compared as the printed number. This report was written under the earlier rule (within 4 percent, and in some cases rounding to the printed digits). Nothing in the code or the outputs changed. The report prints a bound, "more than 30 percent". Under the new rule a printed bound is compared as the printed number: 27.4 is 8.7 percent below 30, a match, although it lies below the bound. The side share, 79.9 against "some 85 percent", is 6.0 percent below.

29 December 2026: level 4 to 5, match rule changed to within 10 percent of the printed number (was 4 percent and rounding).
