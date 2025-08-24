
import frappe

def validate(doc, method=None):
    total = 0.0
    for i in (doc.parts or []):
        i.amount = (i.qty or 0) * (i.rate or 0)
        total += i.amount
    total += (doc.labor_charges or 0)
    doc.total = total
