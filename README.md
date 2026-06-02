# RebTech Calculator

A Python calculator with a Flask web interface, built for course assignment. The project demonstrates version control with Git, automated testing with pytest, and a CI pipeline using GitHub Actions.

## What the application does

The calculator supports seven operations:

- Addition (a + b)
- Subtraction (a - b)
- Multiplication (a × b)
- Division (a ÷ b)
- Power (a ^ b)
- Square root (√a)
- Percentage (a / b × 100)

The logic lives in `calculator.py` and is completely separate from the web layer. The Flask app in `app.py` provides a browser-based UI on top of it for visuals. This means the calculator can be used directly from the terminal or tested without a running server.

## Project structure

```
rebtech-calculator/
├── .github/
│   └── workflows/
│       └── ci.yml
├── templates/
│   └── index.html
├── tests/
│   ├── test_calculator.py
│   └── test_smoke.py
├── app.py
├── calculator.py
├── requirements.txt
└── README.md
```

## How to run locally

Clone the repository and install dependencies:

```
pip install -r requirements.txt
```

Start the web interface:

```
python app.py
```

Then open http://localhost:5000 in your browser.

To run the calculator directly in the terminal without Flask:

```
python calculator.py
```

## How to run the tests

```
pytest tests/ -v
```

This runs both the unit tests and the smoke test. 

## How the CI pipeline works

The pipeline is defined in `.github/workflows/ci.yml` and triggers automatically on every push to `main`.

It runs four steps in sequence:

1. **Checkout** — pulls the repository code into the GitHub Actions runner
2. **Set up Python 3.12** — installs the correct Python version in the runner environment
3. **Install dependencies** — runs `pip install -r requirements.txt`
4. **Run tests** — executes all tests in the `tests/` folder using `pytest -v`

If any test fails, the pipeline fails and the commit is marked with a red cross on GitHub. Only passing commits get a green checkmark.

## Dependencies

- [Flask 3.1.1](https://flask.palletsprojects.com/) — web framework
- [pytest 8.3.5](https://docs.pytest.org/) — testing framework