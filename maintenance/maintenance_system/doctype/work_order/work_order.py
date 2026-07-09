import frappe
from frappe.model.document import Document


class WorkOrder(Document):

    def before_insert(self):

        if self.assigned_technician or self.vendor:
            return

        assign_best_technician(self)


def assign_best_technician(work_order):

    outlet = None
    issue = None

    # -------------------------
    # Reactive Maintenance
    # -------------------------
    if work_order.maintenance_request:

        request = frappe.get_doc(
            "Maintenance Request",
            work_order.maintenance_request
        )

        outlet = request.outlet
        issue = request.issue_classification

    # -------------------------
    # Planned Maintenance
    # -------------------------
    elif work_order.maintenance_schedule:

        schedule = frappe.get_doc(
            "Maintenance Schedule",
            work_order.maintenance_schedule
        )

        asset = frappe.get_doc(
            "Asset",
            schedule.asset
        )

        pm_task = frappe.get_doc(
            "PM Task",
            schedule.pm_task
        )

        outlet = asset.outlet
        issue = pm_task.issue_classification

    else:
        return

    employees = frappe.get_all(
        "Employee",
        pluck="name"
    )

    best_employee = None
    least_workload = 999999

    for emp in employees:

        employee = frappe.get_doc(
            "Employee",
            emp
        )

        outlet_match = any(
            row.outlet == outlet
            for row in employee.assigned_outlets
        )

        skill_match = any(
            row.issue_classification == issue
            for row in employee.skills
        )

        if not outlet_match or not skill_match:
            continue

        workload = frappe.db.count(
            "Work Order",
            {
                "assigned_technician": employee.name,
                "status": ["in", ["Open", "Assigned", "In Progress"]]
            }
        )

        if workload < least_workload:
            least_workload = workload
            best_employee = employee.name

    if best_employee:

        work_order.assigned_technician = best_employee
        work_order.status = "Assigned"

    else:

        vendor = get_random_vendor()

        if vendor:
            work_order.vendor = vendor


def get_random_vendor():

    vendors = frappe.get_all(
        "Vendor",
        pluck="name"
    )

    if not vendors:
        return None

    import random

    return random.choice(vendors)