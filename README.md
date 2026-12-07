# Resume-to-Job Match Checker

*A practical way to see how closely your resume lines up with a role.*

I built this small app to make the first step of a job application less confusing. Paste in your resume and a job description, and it shows which skills appear in both, along with keywords from the job post that it could not find in your resume.

It is deliberately transparent: the result is a keyword comparison, not a prediction of whether a company will shortlist you.

## What it can do

- Paste resume content or upload a plain-text resume
- Compare detected skills with a job description
- See matching skills and possible gaps side by side
- Download a simple report to review later

## Run it on your computer

1. Install Python 3.10 or newer.
2. Create and activate a virtual environment:

```bash
python -m venv .venv
# Windows
.venv\\Scripts\\activate
# macOS or Linux
source .venv/bin/activate
```

3. Install packages and start the app:

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Run the tests

```bash
pytest -q
```

## A note about the results

The skill list is predefined and the score measures keyword coverage only. It does not understand context, judge skill proficiency, or reproduce a real applicant-tracking system.

## Project files

- `app.py` — Streamlit interface
- `core.py` — comparison logic
- `requirements.txt` — required packages
- `test_job_match.py` — automated checks
