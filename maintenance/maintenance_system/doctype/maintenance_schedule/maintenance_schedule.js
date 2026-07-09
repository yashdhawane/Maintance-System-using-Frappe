// Copyright (c) 2026, yashdhawane and contributors
// For license information, please see license.txt

frappe.ui.form.on("Maintenance Schedule", {
    refresh(frm) {

        if (frm.is_new()) return;

        frm.add_custom_button("Generate Work Order", () => {

            frappe.call({
                method:
"maintenance.maintenance_system.doctype.maintenance_schedule.maintenance_schedule.create_work_order",

                args: {
                    schedule_name: frm.doc.name
                },

                callback(r) {

                    if (r.message) {

                        frappe.set_route(
                            "Form",
                            "Work Order",
                            r.message
                        );

                    }

                }

            });

        });

    }
});
