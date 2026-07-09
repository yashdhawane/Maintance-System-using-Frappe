import frappe
from frappe.model.document import Document


class MaintenanceSchedule(Document):
    pass


@frappe.whitelist()
def create_work_order(schedule_name):

    schedule = frappe.get_doc(
        "Maintenance Schedule",
        schedule_name
    )

    existing = frappe.db.exists(
        "Work Order",
        {
            "maintenance_schedule": schedule.name
        }
    )

    if existing:
        return existing

    work_order = frappe.new_doc("Work Order")

    work_order.source_type = "Planned"

    work_order.maintenance_schedule = schedule.name

    work_order.asset = schedule.asset

    work_order.priority = "Medium"

    work_order.description = (
        f"Planned Maintenance - {schedule.pm_task}"
    )

    work_order.status = "Open"

    work_order.insert(
        ignore_permissions=True
    )

    return work_order.name