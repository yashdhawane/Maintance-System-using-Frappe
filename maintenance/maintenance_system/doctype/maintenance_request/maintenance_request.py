# Copyright (c) 2026, yashdhawane and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class MaintenanceRequest(Document):
    pass


def find_best_technician(outlet, issue_classification):
    """
    Find technician by:
    1. Assigned to outlet
    2. Has required skill
    3. Least active work orders
    """

    employees = frappe.get_all(
        "Employee",
        filters=[
            ["Employee Outlet", "outlet", "=", outlet],
            ["Employee", "department", "=", "Maintenance"]
        ],
        fields=["name", "employee_name"]
    )

    if not employees:
        return None

    candidates = []

    for emp in employees:

        has_skill = frappe.db.exists(
            "Employee Skill",
            {
                "parent": emp.name,
                "issue_classification": issue_classification
            }
        )

        if not has_skill:
            continue

        workload = frappe.db.count(
            "Work Order",
            {
                "assigned_technician": emp.name,
                "status": ["in", ["Assigned", "In Progress"]]
            }
        )

        candidates.append(
            {
                "employee": emp.name,
                "workload": workload
            }
        )

    if not candidates:
        return None

    candidates.sort(key=lambda x: x["workload"])

    return candidates[0]["employee"]


@frappe.whitelist()
def create_work_order(request_name):

    request = frappe.get_doc(
        "Maintenance Request",
        request_name
    )

    outlet = frappe.db.get_value(
        "Asset",
        request.asset,
        "outlet"
    )

    technician = find_best_technician(
        outlet,
        request.issue_classification
    )

    existing = frappe.db.exists(
        "Work Order",
        {
            "maintenance_request": request.name
        }
    )

    if existing:
        return existing

    work_order = frappe.new_doc("Work Order")

    work_order.source_type = "Reactive"
    work_order.maintenance_request = request.name
    work_order.asset = request.asset
    work_order.priority = request.priority
    work_order.description = request.description

    if technician:
        work_order.assigned_technician = technician
        work_order.status = "Assigned"
    else:
        work_order.status = "Open"

    work_order.insert(ignore_permissions=True)

    return work_order.name