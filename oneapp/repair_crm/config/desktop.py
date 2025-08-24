
from frappe import _

def get_data():
    return [
        {
            "module_name": "Repair CRM",
            "category": "Modules",
            "label": _("Repair CRM"),
            "color": "blue",
            "icon": "octicon octicon-tools",
            "type": "module",
            "description": "Repair CRM DocTypes, reports and charts",
        }
    ]
