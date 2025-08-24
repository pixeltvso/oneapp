
import frappe
from frappe.utils import now_datetime

def on_update(doc, method=None):
    old = getattr(doc, "_doc_before_save", None)
    if not old:
        return
    if getattr(old, "status", None) != doc.status:
        row = doc.append("status_history", {})
        row.changed_on = now_datetime()
        row.status = doc.status
        row.remarks = getattr(doc, "status_change_remarks", None)
        row.changed_by = frappe.session.user

        ts_map = {
            "Visit Done": "visit_done_on",
            "Picked": "picked_on",
            "Estimation Shared": "estimation_shared_on",
            "Approved": "approved_on",
            "Repair Completed": "repair_completed_on",
            "Delivered": "delivered_on",
        }
        if doc.status in ts_map:
            doc.set(ts_map[doc.status], now_datetime())
