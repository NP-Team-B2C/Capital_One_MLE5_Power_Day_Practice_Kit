# Capital One MLE 5 Power Day: practice kit

Practice material for two Power Day rounds: the Agentic AI round and the Coding Case / Problem Solving
round. Folders 1 and 2 are the companion to the interview guide (Chapters 8 and 9); folder 3 is a
standalone guide to the Coding Case round, with its own code. Everything here is synthetic practice
material; none of it is Capital One code, data or interview content, except that Case 1 of the coding
case guide builds on Capital One's public Sammy's Sandwich Shop practice case.

| Folder | Round | What it is |
|---|---|---|
| [`1_agentic_ai_lab/`](1_agentic_ai_lab/) | Agentic AI | A fraud-scoring service with planted bugs and timed task cards |
| [`2_coding_cases/`](2_coding_cases/) | Coding Case / Problem Solving | Four interviewer-led, 60-minute mock cases for a partner to run |
| [`3_coding_case_guide/`](3_coding_case_guide/) | Coding Case / Problem Solving | A full prep guide ([PDF](3_coding_case_guide/Capital_One_Coding_Case_Guide.pdf)), six worked cases, ten practice problems, code and notebooks |

**For the Coding Case round, start with `3_coding_case_guide/`:** read the guide and work through its
cases and practice problems, then run the `2_coding_cases/` mocks with a partner as timed dress
rehearsals. Virtual cards, cash-back rewards and an AI assistant appear in both folders with different
rules, data and numbers, so the mocks still give you fresh material.

## 1_agentic_ai_lab/
`txn-risk-service/` is a multi-file Python service (card fraud scoring) with planted bugs,
unfinished features, a slow path to optimise and an AI-generated patch to review. `TASKS.md`
holds timed task cards that mirror the reported round: about 20 minutes on a bug, reset, about
20 minutes on a feature, about 5 minutes explaining after each. `solutions/` holds a reference
implementation (26 passing tests) and debrief notes. Do not open it until you have tried a drill.

## 2_coding_cases/
Four interactive, interviewer-led cases. Each has `brief.md` (candidate view), `interviewer_notes.md`
(for your coach or practice partner: reveals, answers, rubric), starter code with planted bugs, data,
and `solution/solution.py` that prints every number in the notes.

| Case | Business question | Skills |
|---|---|---|
| 1 Virtual card rules | Do virtual card numbers pay for themselves? | Trace a rule by hand, debug, write a similar method, weighted fraud rate, payback |
| 2 Cash-back redesign | Move the portfolio to 3/2/1 category rewards? | Messy data, weighted averages, break-even spend lift, profit-neutral rate |
| 3 AI servicing assistant | Build an LLM servicing assistant? | Token unit cost, weighted containment, payback, optimisation vs business value |
| 4 Fraud threshold economics | Which threshold and which model? | Cost-weighted threshold, capacity constraint, serving cost, latency |

## 3_coding_case_guide/
A standalone prep guide for the Coding Case / Problem Solving round: the SOLVER method, clarifying
questions, the business math and Python toolkits, six worked cases, ten practice problems, a
mock-interview scorecard and a 14-day plan. Read it on GitHub as a
[PDF](3_coding_case_guide/Capital_One_Coding_Case_Guide.pdf) or download the
[Word version](3_coding_case_guide/Capital_One_Coding_Case_Guide.docx). Every case and practice problem
has starter code with a built-in self-check and a full solution; the CSVs are in `data/` and
Jupyter/Colab notebooks in `notebooks/`. More in [`3_coding_case_guide/README.md`](3_coding_case_guide/README.md).

| Case | Business question | Skills |
|---|---|---|
| 1 Sammy's Sandwich Shop | Should the franchise join a $5 promotion? | Weighted averages, unit cost, break-even, capacity step costs |
| 2 Virtual card numbers | Apply the rules, debug, extend: is the feature worth expanding? | Tracing, planted bugs, Luhn checksum, break-even adoption |
| 3 Cashback rewards redesign | 2% flat or 3%/1% categories? | Messy data, account P&L, weighted portfolio average |
| 4 Shipping cost | Cheapest carrier per order; volume discount; free shipping? | Constraints, cost of lateness, lookup tables, break-even |
| 5 Customer-service chatbot | Fix the routing code; is expanding the bot worth it? | Dry-run, rule order, break-even containment, build order |
| 6 Auto loans | Which loans to fund with a fixed budget? | Expected loss, break-even APR, greedy vs. exact selection |

## Requirements
- `1_agentic_ai_lab/`: Python 3.9 or later and pytest (`python -m pip install pytest`).
- `2_coding_cases/`: Python 3.9 or later. numpy is needed only to regenerate the Case 4 data
  (`case4_fraud_threshold_economics/data/make_data.py`); the CSV is already included.
- `3_coding_case_guide/`: Python 3.9 or later, standard library only. The notebooks also run in
  Google Colab.

## How to use with a coach
For `2_coding_cases/`:
1. Candidate gets only `brief.md` and the starter files. The coach reads `interviewer_notes.md`.
2. Run it as a 60-minute mock. The coach reveals information only when asked or at the stage marked.
3. Debrief with the rubric at the end of the notes, then run `solution/solution.py` together.

The guide's six cases run the same way, using the interviewer cards in the guide and the scorecard in
its Part D (see [`3_coding_case_guide/README.md`](3_coding_case_guide/README.md)).
