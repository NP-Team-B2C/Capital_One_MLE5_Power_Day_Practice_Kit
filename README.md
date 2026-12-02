# Capital One MLE 5 Power Day: practice kit

Companion to the interview guide (Chapters 8 and 9). Everything here is synthetic practice
material written for this guide; none of it is Capital One code, data or interview content.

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
A standalone prep guide for the Coding Case / Problem Solving round (`Capital_One_Coding_Case_Guide.docx`,
with a PDF copy for reading on GitHub): the SOLVER method, clarifying questions, the business math and
Python toolkits, six worked cases (Sammy's Sandwich Shop, virtual card numbers, cashback redesign,
shipping, chatbot, auto loans), ten practice problems, a mock-interview scorecard and a 14-day plan.
The code is in `cases/` and `practice/` (starter and solution versions, each with a built-in
self-check), with CSVs in `data/` and Jupyter/Colab notebooks in `notebooks/`. Standard library only.
See `3_coding_case_guide/README.md`.

## Requirements
Python 3.9 or later and pytest (`python -m pip install pytest`). numpy is needed only to regenerate
the Case 4 data (`data/make_data.py`); the CSV is already included.

## How to use with a coach
1. Candidate gets only `brief.md` and the starter files. The coach reads `interviewer_notes.md`.
2. Run it as a 60-minute mock. The coach reveals information only when asked or at the stage marked.
3. Debrief with the rubric at the end of the notes, then run `solution/solution.py` together.
