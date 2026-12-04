# 3_coding_case_guide/

Prep guide and practice pack for the Power Day **Coding Case / Problem Solving** round: a code-based
business case that mixes weighted averages, unit costs, revenue, profit and break-even with writing,
reading and fixing code, handling new information, and a final recommendation.

**Read the guide:** [PDF](Capital_One_Coding_Case_Guide.pdf) (opens here on GitHub) or
[Word](Capital_One_Coding_Case_Guide.docx) (download).

| File or folder | What it is |
|---|---|
| [`Capital_One_Coding_Case_Guide.pdf`](Capital_One_Coding_Case_Guide.pdf) | The full guide (142 pages), for reading directly on GitHub. |
| [`Capital_One_Coding_Case_Guide.docx`](Capital_One_Coding_Case_Guide.docx) | The same guide in Word. When Word asks to update fields on open, click Yes to refresh the contents page numbers. |
| [`cases/starter/`](cases/starter/) | Six cases with `# TODO` gaps. Running a file prints a PASS / FAIL / TODO self-check; add `--run` to run the whole case. |
| [`cases/solutions/`](cases/solutions/) | Full, tested solutions (the code shown in the guide). `--check` runs the self-check. |
| [`practice/starter/`](practice/starter/), [`practice/solutions/`](practice/solutions/) | Ten practice problems (P1-P10) with tests. P7 is a bug hunt: fix `monthly_summary()` in place. |
| [`data/`](data/) | Every dataset as CSV. The same data is embedded in the code, so the files are optional. |
| [`notebooks/`](notebooks/) | `Practice_Workbook.ipynb` (starters) and `Solutions.ipynb`. Open in Jupyter or Google Colab. |

## Where this fits in the kit

Start here for the Coding Case round. Once you have worked through the guide's cases and practice
problems, run the four mocks in [`../2_coding_cases/`](../2_coding_cases/) with a partner as timed dress
rehearsals. Virtual cards, cash-back rewards and an AI assistant appear in both folders with different
rules, data and numbers, so the mocks still give you fresh material.

## What the guide covers

- **Part A:** what the round tests, the SOLVER method, a clarifying-question bank, the business-math
  toolkit and the Python toolkit (patterns, bug catalogue, data-quality checks, performance).
- **Part B:** six interviewer-led cases, each with an interviewer card, hand math, code, planted bugs
  or messy data, new-information twists and a model recommendation.
- **Part C:** ten practice problems and quick math drills.
- **Part D:** how to run a mock, an interviewer scorecard, a 14-day plan, cheat sheets and sources.

| Case | Business question | Skills |
|---|---|---|
| 1 Sammy's Sandwich Shop | Should the franchise join a $5 promotion? | Weighted averages, unit cost, break-even, capacity step costs, bug hunt |
| 2 Virtual card numbers | Apply the rules, debug, extend; is the feature worth expanding? | Tracing, planted bugs, Luhn checksum, money and date formats, performance, break-even adoption |
| 3 Cashback rewards redesign | 2% flat or 3%/1% categories? | Messy data, account P&L, weighted portfolio average, capped-rewards bug |
| 4 Shipping cost | Cheapest carrier per order; volume discount; free shipping? | Constraints, ranked-penalty optimization, cost of lateness, lookup tables, break-even |
| 5 Customer-service chatbot | Fix the routing code; is expanding the bot worth it? | Dry-run, rule order, security bug, break-even containment, build order (knapsack) |
| 6 Auto loans | Which loans to fund with a fixed budget? | PD x LGD, break-even APR, dollar-weighted APR, greedy vs. exact selection |

Practice problems: P1 the average-of-averages trap, P2 bakery unit cost with step costs,
P3 vegan burger launch, P4 bus route levers, P5 yoga studio first month free, P6 ferry pricing with
two capacity limits, P7 bug hunt in a budgeting app, P8 messy transactions, P9 make the fraud report
fast, P10 cash-back tracker level by level.

## Running the code

Python 3.9 or later, standard library only (no pytest or numpy needed).

```bash
cd 3_coding_case_guide/cases/starter
python case1_sandwich.py            # self-check: PASS / FAIL / TODO for each part
python case1_sandwich.py --run      # run the whole case once your functions work

cd ../../practice/starter
python p01_average_of_averages.py   # runs the tests
```

## How to use with a coach

1. The candidate reads the case in the guide (Part B) with the interviewer card covered, or gets only the prompt.
2. The coach reveals facts only when asked and introduces each twist at the point marked in the guide.
3. Debrief with the scorecard in Part D, then compare with `cases/solutions/`.

## Notes

- Case 1 reuses the prices, sales mix and costs from Capital One's publicly published practice case
  (Sammy's Sandwich Shop); its coding steps, volume, capacity data and twists are added for practice.
  All other cases and numbers are synthetic, and none of it is Capital One code, data or interview content.
- The virtual card rules in Case 2 are invented for practice; they are not Capital One's
  authorization logic.
- The guide's sources for the round format are listed at the end of the guide.
