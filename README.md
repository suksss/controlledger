# ControlLedger

Django 5.2 scaffold for a BSc final-year project on ISO/IEC 27001:2022 and ISO/IEC 42001:2023 readiness. The planned platform checks uploaded documents against controls, verifies quoted evidence against the source, and records a consultant’s decision.

## Layout

| Package | Planned responsibility |
| --- | --- |
| `config` | Django settings, URLs, ASGI and WSGI entry points |
| `assets` | Lab asset inventory, IP or URL, owner, business criticality, computed exposure and severity |
| `controls` | Framework and control records |
| `assessments` | Document evidence, lab port and service observations, NVD version matching and OWASP Dependency-Check findings |
| `risk` | Asset risk updates from new findings |
| `nonconformities` | Control-linked proposals that require consultant confirmation |

Project data must be synthetic or lab-generated. Technical checks are scoped to the student's own lab assets.

## Local setup

Use Python 3.13 and Docker Compose v2. From the repository root, copy `.env.example` to `.env` and replace the password placeholder with a private local password before starting PostgreSQL.

```sh
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
docker compose up -d --wait postgres
python manage.py check --database default
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Sign in at `http://127.0.0.1:8000/admin/` to manage controls, assets, findings, risk entries and non-conformities.

Django runs on the host and connects to PostgreSQL 16 on the loopback port specified in `.env`. Run `docker compose stop` to stop the database. The named volume preserves its data.

## Branches

Keep stable snapshots on `main` and integrate work on `develop`. Start each `feature/<module>` or `fix/<issue>` branch from `develop`, for example `git switch -c feature/assets develop`. Use pull requests for merges, including solo work, and tag sprint milestones.
