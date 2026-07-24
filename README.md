# Loan Default Service

A production-style machine learning project that predicts whether a loan applicant is likely to default.

The project demonstrates an end-to-end ML engineering workflow including:

- Data preprocessing
- Feature engineering
- Model training
- Model evaluation
- FastAPI deployment
- Docker
- Testing
- CI/CD

---

## Project Structure

```
loan-default-service/

src/
    loan_default/

tests/

configs/

scripts/

docs/

data/

models/
```

---

## Installation

Clone the repository

```bash
git clone <repository-url>
cd loan-default-service
```

Install dependencies

```bash
uv sync
```

---

## Run Tests

```bash
make test
```

---

## Run Linter

```bash
make lint
```

---

## Format Code

```bash
make format
```

---

## Run Application

```bash
make run
```

---

## Tech Stack

- Python 3.12
- FastAPI
- scikit-learn
- pandas
- Pydantic
- pytest
- Ruff
- MyPy
- GitHub Actions
- Docker (coming soon)

---

## Project Status

🚧 Release 1 — Project Scaffold

Current milestone:

- ✅ Project structure
- ✅ Configuration management
- ✅ Logging
- ✅ Testing
- ✅ CI

Next milestone:

- Loan Default Dataset
- Exploratory Data Analysis
- Feature Engineering