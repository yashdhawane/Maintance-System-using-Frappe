import random
from datetime import date, timedelta

import frappe

PRIORITIES = [
    "Low",
    "Medium",
    "High"
]

OUTLETS = [
    "MUM001",
    "MUM002",
    "MUM003",
    "PUN001",
    "PUN002",
    "BLR001",
    "BLR002",
    "HYD001",
    "DEL001",
    "GUR001"
]

ISSUES = [
    "Air Conditioner",
    "Refrigerator",
    "Electrical",
    "Plumbing",
    "Oven",
    "Coffee Machine",
    "POS Machine"
]

def cleanup():

    doctypes = [

        "Work Order",
        "Maintenance Request",
        "Maintenance Schedule",

        "Outlet Contact",

        "Employee",

        "PM Task",

        "Asset",

        "Vendor",

        "Outlet",

        "Zonal Office",

        "Asset Type",

        "Issue Classification",

        "City"

    ]

    for dt in doctypes:

        try:

            names = frappe.get_all(dt, pluck="name")

            for name in names:
                frappe.delete_doc(
                    dt,
                    name,
                    force=True,
                    ignore_permissions=True
                )

        except Exception:
            pass


def insert(doc):
    try:
        doc.insert(
            ignore_permissions=True,
            ignore_links=True
        )
    except frappe.DuplicateEntryError:
        pass

def create_cities():

    cities = [

        "Mumbai",
        "Pune",
        "Bengaluru",
        "Hyderabad",
        "Delhi",
        "Gurgaon"

    ]

    for city in cities:

        doc = frappe.new_doc("City")

        doc.city_name = city
        doc.country = "India"
        

        insert(doc)


def create_issue_classifications():

    issues = [
        ("Air Conditioner", "HVAC"),
        ("Refrigerator", "Mechanical"),
        ("Electrical", "Electrical"),
        ("Plumbing", "Plumbing"),
        ("Oven", "Mechanical"),
        ("Coffee Machine", "Mechanical"),
        ("POS Machine", "Electrical"),
        ("Internet", "Electrical"),
        ("Lighting", "Electrical"),
        ("Furniture", "General")
    ]

    for issue, category in issues:

        doc = frappe.new_doc("Issue Classification")

        doc.issue_name = issue
        doc.category = category
        doc.description = f"{issue} related issue"

        insert(doc)

def create_asset_types():

    asset_types = [

        ("Air Conditioner", "HVAC"),

        ("Refrigerator", "Kitchen Equipment"),

        ("Electrical Panel", "Electrical"),

        ("Water Pipeline", "Plumbing"),

        ("Oven", "Kitchen Equipment"),

        ("Coffee Machine", "Kitchen Equipment"),

        ("POS Machine", "IT Equipment")

    ]

    for asset, category in asset_types:

        doc = frappe.new_doc("Asset Type")

        doc.asset_type_name = asset
        doc.category = category
        doc.description = asset

        insert(doc)

def create_zonal_offices():

    offices = [

        ("Mumbai Zone", "Mumbai"),

        ("Pune Zone", "Pune"),

        ("Bangalore Zone", "Bengaluru"),

        ("Hyderabad Zone", "Hyderabad"),

        ("Delhi Zone", "Delhi"),

        ("Gurgaon Zone", "Gurgaon")

    ]

    for office, city in offices:

        doc = frappe.new_doc("Zonal Office")

        doc.office_name = office
        doc.city = city
        doc.zone_head = "Administrator"

        insert(doc)

def create_outlets():

    outlets = [

        ("MUM001", "Andheri", "Mumbai", "Mumbai Zone"),
        ("MUM002", "Powai", "Mumbai", "Mumbai Zone"),
        ("MUM003", "Bandra", "Mumbai", "Mumbai Zone"),

        ("PUN001", "Hinjewadi", "Pune", "Pune Zone"),
        ("PUN002", "Baner", "Pune", "Pune Zone"),

        ("BLR001", "Whitefield", "Bengaluru", "Bangalore Zone"),
        ("BLR002", "Indiranagar", "Bengaluru", "Bangalore Zone"),

        ("HYD001", "Hitech City", "Hyderabad", "Hyderabad Zone"),

        ("DEL001", "Connaught Place", "Delhi", "Delhi Zone"),

        ("GUR001", "Cyber Hub", "Gurgaon", "Gurgaon Zone")

    ]

    for code, outlet, city, zone in outlets:

        doc = frappe.new_doc("Outlet")

        doc.outlet_code = code
        doc.outlet_name = outlet
        doc.city = city
        doc.zonal_office = zone
        doc.status = "Active"

        insert(doc)

def create_vendors():

    vendors = [

        ("Blue Star Services","Mumbai"),
        ("Daikin Care","Mumbai"),
        ("LG Commercial","Pune"),
        ("Samsung Service","Bengaluru"),
        ("Voltas Support","Delhi"),
        ("KitchenFix","Hyderabad"),
        ("Prime Facility","Mumbai"),
        ("QuickServe","Gurgaon"),
        ("Carrier Services","Chennai"),
        ("Hitachi Cooling","Kolkata"),
        ("CoolTech Engineers","Ahmedabad"),
        ("Metro Maintenance","Jaipur"),
        ("Urban Facility","Noida"),
        ("FreshAir Systems","Lucknow"),
        ("National HVAC","Indore")

    ]

    for name, city in vendors:

        doc = frappe.new_doc("Vendor")

        doc.vendor_name = name
        doc.city = city
        doc.contact_person = "Manager"
        doc.email = name.lower().replace(" ","") + "@demo.com"
        doc.mobile = "9999999999"
        doc.status = "Active"

        insert(doc)

def create_employees():

    employee_names = [f"Technician {i}" for i in range(1, 51)]

    for i, name in enumerate(employee_names, start=1):

        emp = frappe.new_doc("Employee")

        emp.employee_no = f"EMP{i:03d}"
        emp.employee_name = name
        emp.department = "Maintenance"
        emp.job_title = "Maintenance Technician"
        emp.email = f"{name.lower()}@demo.com"
        emp.mobile = f"900000{i:04d}"

        emp.zonal_office = random.choice([
            "Mumbai Zone",
            "Pune Zone",
            "Bangalore Zone",
            "Hyderabad Zone",
            "Delhi Zone",
            "Gurgaon Zone"
        ])

        # Assign 1–3 outlets
        for outlet in random.sample(OUTLETS, random.randint(1, 3)):
            emp.append(
                "assigned_outlets",
                {
                    "outlet": outlet
                }
            )

        # Assign 2–4 skills
        skills = random.sample(
            ISSUES,
            random.randint(2, 4)
        )

        for skill in skills:
            emp.append(
                "skills",
                {
                    "issue_classification": skill
                }
            )

        insert(emp)

def create_outlet_contacts():

    for i in range(30):


        doc = frappe.new_doc(
            "Outlet Contact"
        )

        doc.contact_name = f"Outlet User {i+1}"

        doc.email = f"outlet{i+1}@demo.com"

        doc.mobile = f"88888{i:05d}"

        doc.designation = random.choice([
            "Store Manager",
            "Assistant Store Manager",
            "Kitchen Manager",
            "Shift Manager",
            "Restaurant Manager",
            "Supervisor"
        ])

        doc.assigned_outlets = []

        for outlet in random.sample(
            OUTLETS,
            random.randint(1,2)
        ):


            doc.outlet = random.choice(OUTLETS)

        insert(doc)

def create_assets():

    asset_types = [
        "Air Conditioner",
        "Refrigerator",
        "Electrical Panel",
        "Water Pipeline",
        "Oven",
        "Coffee Machine",
        "POS Machine"
    ]

    manufacturers = [
        "Blue Star",
        "Daikin",
        "LG",
        "Samsung",
        "Voltas"
    ]

    outlets = frappe.get_all(
        "Outlet",
        fields=["name"]
    )

    count = 1

    for outlet in outlets:

        for i in range(12):

            asset_type = random.choice(asset_types)

            asset = frappe.new_doc("Asset")

            asset.asset_name = f"{asset_type}-{count}"

            asset.asset_type = asset_type

            asset.outlet = outlet.name

            asset.manufacturer = random.choice(manufacturers)

            asset.model = f"M-{random.randint(100,999)}"

            asset.serial_no = f"SN{random.randint(100000,999999)}"

            asset.install_date = date.today() - timedelta(days=random.randint(200,1200))

            asset.warranty_expiry = date.today() + timedelta(days=random.randint(50,900))

            asset.status = random.choice([
                "Working",
                "Under Maintenance",
                "Out of Service"
            ])

            insert(asset)

            count += 1


def create_pm_tasks():

    tasks = {

        "Air Conditioner":[
            "Clean Filter",
            "Check Gas Pressure",
            "Inspect Compressor"
        ],

        "Refrigerator":[
            "Clean Condenser",
            "Check Temperature",
            "Inspect Door Seal"
        ],

        "Coffee Machine":[
            "Clean Nozzle",
            "Descale Machine"
        ],

        "Oven":[
            "Inspect Heating Coil",
            "Clean Interior"
        ],

        "POS Machine":[
            "Software Update",
            "Printer Check"
        ],

        "Electrical Panel":[
            "Inspect Wiring",
            "Tighten Connections"
        ],

        "Water Pipeline":[
            "Leak Inspection",
            "Pressure Test"
        ]
    }

    for asset_type, task_list in tasks.items():

        for task in task_list:

            doc = frappe.new_doc("PM Task")

            doc.task_name = task

            doc.asset_type = asset_type

            doc.frequency = random.choice([
                "Monthly",
                "Quarterly",
                "Half Yearly"
            ])

            doc.standard_duration_minutes = random.choice([
                20,
                30,
                45,
                60
            ])

            for step in [

                "Visual Inspection",

                "Perform Task",

                "Verify Working"

            ]:

                doc.append(

                    "checklist",

                    {

                        "step_description": step,

                        "mandatory": 1

                    }

                )

            insert(doc)

def create_maintenance_schedules():

    assets = frappe.get_all(

        "Asset",

        fields=[

            "name",

            "asset_type"

        ]

    )

    for asset in assets:

        task = frappe.db.get_value(

            "PM Task",

            {

                "asset_type": asset.asset_type

            }

        )

        if not task:
            continue

        doc = frappe.new_doc(

            "Maintenance Schedule"

        )

        doc.asset = asset.name

        doc.pm_task = task

        doc.next_due_date = date.today() + timedelta(days=random.randint(5,60))

        doc.last_done_date = date.today() - timedelta(days=random.randint(20,90))

        doc.status = random.choice([
            "Pending",
            "Overdue",
            "Completed"
        ])

        insert(doc)



def create_requests_and_work_orders():

    assets = frappe.get_all(
        "Asset",
        fields=[
            "name",
            "asset_type",
            "outlet"
        ]
    )

    contacts = frappe.get_all(
        "Outlet Contact",
        pluck="name"
    )

    issues = frappe.get_all(
        "Issue Classification",
        pluck="name"
    )

    for i in range(180):

        asset = random.choice(assets)

        request = frappe.new_doc(
            "Maintenance Request"
        )

        request.asset = asset.name

        request.outlet = asset.outlet

        request.issue_classification = random.choice(issues)

        request.description = f"Issue reported on {asset.name}"

        request.priority = random.choice([
            "Low",
            "Medium",
            "High"
        ])

        request.status = "Open"

        request.raised_by = random.choice(
            contacts
        )

        request.insert(
            ignore_permissions=True
        )

        work = frappe.new_doc(
            "Work Order"
        )

        work.source_type = "Reactive"

        work.maintenance_request = request.name

        work.asset = asset.name

        work.priority = request.priority

        work.description = request.description

        work.status = random.choice([
            "Open",
            "Assigned",
            "In Progress",
            "Completed"
        ])


        work.due_date = date.today() + timedelta(
            days=random.randint(1,7)
        )

        if work.status == "Completed":

            work.completion_date = date.today()

        for step in [

            "Inspection",

            "Repair",

            "Testing"

        ]:

            work.append(
                "checklist",
                {
                    "step_description": step,
                    "result": random.choice([
                        "Pass",
                        "Fail",
                        "NA"    
                    ])
                }
            )

        for _ in range(
            random.randint(0,2)
        ):

            work.append(
                "spare_parts",
                {
                    "part_name": random.choice([
                        "Filter",
                        "Compressor",
                        "Fuse",
                        "Pipe",
                        "Fan Motor"
                    ]),
                    "quantity": random.randint(
                        1,
                        3
                    )
                }
            )

        work.insert(
            ignore_permissions=True
        )

    frappe.db.commit()

    print("Demo data created successfully.")


# -----------------------------
# ENTRY POINT
# -----------------------------
def create_demo_data():

    frappe.flags.ignore_permissions = True

    print("\nCleaning existing demo data...")
    cleanup()

    print("Creating master data...")
    create_cities()
    create_issue_classifications()
    create_asset_types()
    create_zonal_offices()
    create_outlets()

    create_vendors()
    create_employees()
    create_outlet_contacts()

    create_assets()
    create_pm_tasks()
    create_maintenance_schedules()

    create_requests_and_work_orders()

    frappe.db.commit()

    print("\nPart 1 Complete ✅")
    print("Run Part 2 after pasting it.")