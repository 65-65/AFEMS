# AFEMS — Aether Forge Enterprise Management Suite

**Browser-first cloud web application** for Aether Forge Consulting Ltd. Staff access the hosted application through a web browser. No Python, Django or AFEMS desktop installation is required on staff computers.

## Company identity

The interface follows the Aether Forge company profile palette:

- Deep navy: `#101A2B`
- Gold: `#C8A34A`
- Warm ivory: `#F6F2E9`
- White: `#FFFFFF`

The branded theme is applied to the staff dashboard, sign-in screen, public enquiry page and Django management console.

## Current application scope

- Staff authentication and Django administration console.
- Executive dashboard with client, employee, lead, engagement, invoice, expense, project-task, tax-obligation, audit-finding and payroll indicators.
- Public client enquiry intake form.
- Employee and department records; HR status, employment categories, leave requests and payroll runs/payslips.
- CRM clients, leads and service catalogue.
- Engagements, project tasks and consultant timesheets.
- Invoices, receipts, expenses and vendor records.
- Tax obligation calendar and filing acknowledgement fields.
- Audit findings, risk register and sustainability metrics.
- Document register, assets, support tickets, approval records and audit-log model.
- PostgreSQL support, WhiteNoise static-file serving, Gunicorn and a cloud deployment blueprint.

## Cloud deployment (recommended)

This package includes `render.yaml` for a managed web service and PostgreSQL database. To publish AFEMS:

1. Create a GitHub repository under an account controlled by Aether Forge.
2. Upload the contents of this `afems` folder to the repository root (not the enclosing ZIP folder).
3. Create a hosting account with Render and connect the repository.
4. Use the repository's Blueprint deployment option and select `render.yaml`.
5. Review the web-service and PostgreSQL plan/costs before confirming deployment. The blueprint creates a managed database and web service; hosting is not free by default.
6. Wait for the build and pre-deploy migration/seed steps to finish. The host will provide an HTTPS web address.
7. Open `/admin/` on that web address and create the first administrator through the provider's Shell using `python manage.py createsuperuser`.
8. Sign in at `/accounts/login/` or open the dashboard root `/`.
9. Add a custom company domain later if desired, and update `ALLOWED_HOSTS` and `CSRF_TRUSTED_ORIGINS` to match it.

**No live website is created by extracting this ZIP.** Aether Forge must own and authorise the GitHub and hosting accounts, select a paid hosting/database plan, and control the resulting domain and credentials. Never send passwords or secret keys in chat.

## Local preview (optional only)

For developers who want a local preview, use Python 3.12+, install `requirements.txt`, configure `.env`, then run:

```bash
python manage.py migrate --run-syncdb
python manage.py seed_afems
python manage.py createsuperuser
python manage.py runserver
```

Open `http://127.0.0.1:8000/`. Local preview is optional; normal staff users only need the hosted browser URL.

## Important production limitations

This is an operational application foundation, not a fully production-certified enterprise ERP. Payroll records store reviewed payroll components but do **not** yet calculate Kenya statutory deductions. Configure and independently verify current PAYE, NSSF, SHIF and Affordable Housing Levy rules with a qualified payroll/tax professional before payroll use. Do not use it to submit statutory returns automatically.

Bank feeds, M-Pesa collection, KRA/iTax/eTIMS submission, digital signatures, client-specific portal authentication, full double-entry accounting, audit working-paper sign-off, advanced BI, and automated document retention require additional engineering, authorised provider access and testing. The public enquiry form is for initial enquiries only; do not submit confidential tax or financial documents through it.

Before real client/employee data is entered, complete granular role and client-level permissions, MFA, secure document upload, privacy notices/consent review, retention and data-subject procedures, independent security testing, backup restoration testing, and a data-protection impact assessment where appropriate. The current Django admin permissions are model-level, not fine-grained client/record-level isolation.

## Main URLs

- `/` — staff dashboard (login required)
- `/accounts/login/` — staff sign-in
- `/admin/` — management console
- `/enquiry/` — public client enquiry form
- `/health/` — health check

Default timezone is `Africa/Nairobi`; financial currency fields default to KES where configured.
