# Q2 API Automation

Run from this folder after installing the root `requirements.txt`:

```bash
pytest -v --html=reports/q2-report.html --self-contained-html
```

The tests perform the required Restful-Booker lifecycle and negative cases.
The public sandbox can reset or become unavailable. Expected status codes used:
- POST /auth: 200
- POST /booking: 200
- GET existing booking: 200
- PUT with valid token: 200
- DELETE: 201
- PUT without token: 403
- GET nonexistent booking: 404
- GET deleted booking: 404

If the public API returns a different result because of a sandbox outage or changed behaviour, capture the actual response and explain it in the walkthrough rather than changing assertions just to force a pass.
