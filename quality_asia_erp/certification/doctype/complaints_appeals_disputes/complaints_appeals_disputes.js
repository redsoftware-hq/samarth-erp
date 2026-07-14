// Copyright (c) 2024, Akshay Sharma and contributors
// For license information, please see license.txt



frappe.ui.form.on('COMPLAINTS APPEALS DISPUTES', {
    complaint_raised_date: function(frm) {
        calculateTAT(frm);
    },
    
    closure_date: function(frm) {
        calculateTAT(frm);
    }, 

    
});

function calculateTAT(frm) {
    let raisedDate = frm.doc.complaint_raised_date;
    let closureDate = frm.doc.closure_date;

    if (raisedDate && closureDate) {
        let diffInDays = frappe.datetime.get_diff(closureDate, raisedDate);
        frm.set_value('tat', diffInDays);
    }
	else {
        frm.set_value('tat', 0);
    }
}


