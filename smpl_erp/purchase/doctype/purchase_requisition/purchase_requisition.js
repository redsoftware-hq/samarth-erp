// Copyright (c) 2024, Akshay Sharma and contributors
// For license information, please see license.txt

frappe.ui.form.on('Purchase Requisition', {
    status: function(frm) {
        if (frm.doc.status === 'PURCHASED') {
            frm.set_df_property('bill', 'reqd', 1);
        } else {
            frm.set_df_property('bill', 'reqd', 0);
        }
    }
});
