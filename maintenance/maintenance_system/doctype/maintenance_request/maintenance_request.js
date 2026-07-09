
frappe.ui.form.on("Maintenance Request", {

asset(frm) {

    if (!frm.doc.asset) return;

    frappe.db.get_value(
        "Asset",
        frm.doc.asset,
        "outlet"
    ).then((r) => {

        if (r.message && r.message.outlet) {
            frm.set_value("outlet", r.message.outlet);
        }

    });

},
setup(frm) {

    frm.set_query("asset", function () {

        return {
            filters: {
                outlet: frm.doc.outlet
            }
        };

    });

},
    refresh(frm) {

        if (frm.is_new()) {
            frappe.msgprint("Please save the Maintenance Request first.");
        return;
        }


        frm.add_custom_button("Create Work Order", function () {

            frappe.call({
                method: "maintenance.maintenance_system.doctype.maintenance_request.maintenance_request.create_work_order",

                args: {
                    request_name: frm.doc.name
                },

                callback: function (r) {

                    if (r.message) {

                        frappe.show_alert({
                            message: "Work Order Created",
                            indicator: "green"
                        });

                        frappe.set_route(
                            "Form",
                            "Work Order",
                            r.message
                        );
                    }
                }

            });

        });

    },
});