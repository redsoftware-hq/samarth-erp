// Copyright (c) 2024, Akshay Sharma and contributors
// For license information, please see license.txt

frappe.ui.form.on('ProISO SignUp', {

	implmentation_completion_date: function(frm){
		Proiso_imp_tat(frm);

	},
    signing_date: function(frm) {
        Proiso_imp_tat(frm);
    },
});


function Proiso_imp_tat(frm) {
    let completionDate = frm.doc.implmentation_completion_date;
    let signingDate = frm.doc.signing_date;

    if (completionDate && signingDate) {
        let diffInDays = frappe.datetime.get_diff(completionDate, signingDate);
        frm.set_value('proiso_implementation_tat', diffInDays);
    } else {
        frm.set_value('proiso_implementation_tat', 0);
    }
}
