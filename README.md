
# OneApp — Repair CRM

A plug-and-play Repair CRM for ERPNext/Frappe (v15+), inspired by OneAssist-style workflows.

## Features
- Service Request pipeline (Visit Done → Picked → Estimation Shared → Approved → Re-estimate → Repair Completed → Delivered + Cancelled/BER/WRR)
- DocTypes: Service Request, Customer Device, Technician Assignment, Estimate (+items), Approval, Repair Job, Pickup & Delivery, SLA Policy, Reason Codes
- Auto status-history logging & milestone timestamps
- Client buttons for quick status updates
- Workspace with shortcuts
- Fixtures: Reason Codes, Standard SLA
- Dashboard Charts: Active Service Requests, Pending Approvals, SLA Breaches (stub)

## Frappe Cloud — Install
1. **Push to GitHub** (new repo) and make it public or connect your private repo.
2. In **Frappe Cloud Dashboard → Apps → Install Custom App**, paste the repo URL and deploy.
3. Open your **Site → Apps → Install App → oneapp**.
4. After install, go to Workspace **Repair CRM** and start using.

> Requires ERPNext installed on the site for master doctypes (Customer, Item, Employee).

## Local development (optional)
```bash
# inside a bench
bench get-app https://github.com/your-org/oneapp.git
bench --site your-site install-app oneapp
bench restart
```
