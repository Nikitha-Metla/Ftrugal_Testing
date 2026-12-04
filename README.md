# Frugal Testing Assignment 1 — Q1 to Q3
Implementation stack: Python 3.10+, Selenium 4, pytest, requests.

## Setup (Windows / VS Code)

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Run Q1:
```bash
cd Q1_UI_Automation
pytest -v --html=reports/q1-report.html --self-contained-html
```

Run Q2:
```bash
cd ../Q2_API_Automation
pytest -v --html=reports/q2-report.html --self-contained-html
```

Q3 written answer is in `Q3_Locators/locators_and_prompt.md`.

## Important
- Selenium Manager (included with Selenium 4.6+) manages the Chrome driver. Chrome must be installed.
- Q1 uses explicit waits; there are no fixed sleeps.
- Q1 follows Page Object Model, reads negative-login data from JSON, and captures screenshots for failed tests.
- Q2 uses the public Restful-Booker sandbox. It can be temporarily unavailable and resets periodically. If unavailable, record that fact and use a Postman mock server or a local mock as permitted by the assignment.
- Review and understand the code before submission. Run it yourself and record the required walkthrough videos showing output, source code, and AI prompt history.
