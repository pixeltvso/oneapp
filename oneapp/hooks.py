
app_name = "oneapp"
app_title = "OneApp"
app_publisher = "Pixel Solutions"
app_description = "Repair-service CRM on ERPNext/Frappe"
app_email = "noreply@example.com"
app_license = "MIT"

# Include assets
app_include_js = "oneapp/public/js/service_request_client.js"

# Fixtures
fixtures = [
    {"dt": "Dashboard Chart", "filters": [["name","in",[
        "OneApp - Active Service Requests",
        "OneApp - Pending Approvals",
        "OneApp - SLA Breaches"
    ]]]},
    {"dt": "SLA Policy"},
    {"dt": "Reason Codes"},
]

# Doc events
doc_events = {
    "Service Request": {
        "on_update": "oneapp.repair_crm.doctype.service_request.service_request.on_update",
    },
    "Estimate": {
        "validate": "oneapp.repair_crm.doctype.estimate.estimate.validate",
    }
}

# Scheduler
scheduler_events = {
    "hourly": ["oneapp.tasks.check_sla_breaches"],
}
