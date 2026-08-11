# DevOps Practice Website

A simple Python Flask website for DevOps practice.

## Setup

1. Create a virtual environment:

   ```bash
   python -m venv .venv
   .\.venv\Scripts\activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run the app:

   ```bash
   python app.py
   ```

4. Open `http://127.0.0.1:5000` in your browser.

## Tests

Run tests with:

```bash
pip install pytest
pytest
```

## CI

A GitHub Actions workflow is included at `.github/workflows/python-app.yml`.
