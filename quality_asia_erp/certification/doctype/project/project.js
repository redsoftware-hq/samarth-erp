// Copyright (c) 2024, Akshay Sharma and contributors
// For license information, please see license.txt

frappe.ui.form.on('PROJECT', {
	date_of_certification: function(frm) {
        certification_TAT(frm);
        surveillance_1_TAT(frm);

    },
    
    date_of_application: function(frm) {
        certification_TAT(frm);
    },

    date_of_surveillance_1_closure: function(frm) {
        surveillance_1_TAT(frm);
        surveillance_2_TAT(frm);
    },  

    date_of_surveillance_2_closure: function(frm) {
        surveillance_2_TAT(frm);
    }

});

function certification_TAT(frm) {
    let certificationDate = frm.doc.date_of_certification;
    let applicationDate = frm.doc.date_of_application;

    if (certificationDate && applicationDate) {
        let diffInDays = frappe.datetime.get_diff(certificationDate, applicationDate);
        frm.set_value('certification_tat_days', diffInDays);
    }
	else {
        frm.set_value('certification_tat_days', 0);
    }
}

function surveillance_1_TAT(frm) {
    let certification_Date = frm.doc.date_of_certification;
    let Date_surveillance_1 = frm.doc.date_of_surveillance_1_closure;

    if (Date_surveillance_1 && certification_Date){
        let surveillance_1_TAT_diffInDays = frappe.datetime.get_diff(Date_surveillance_1, certification_Date);
        frm.set_value('surveillance_1_tat', surveillance_1_TAT_diffInDays);
    }
    else {
        frm.set_value('surveillance_1_tat', 0);
    }
}




function surveillance_2_TAT(frm) {
    let Date_of_surveillance_1 = frm.doc.date_of_surveillance_1_closure;
    let Date_of_surveillance_2 = frm.doc.date_of_surveillance_2_closure;

    if (Date_of_surveillance_1 && Date_of_surveillance_2){
        let surveillance_2_TAT_diffInDays = frappe.datetime.get_diff(Date_of_surveillance_2, Date_of_surveillance_1);
        frm.set_value('surveillance_2_tat', surveillance_2_TAT_diffInDays);
    }
    else{
        frm.set_value('surveillance_2_tat', 0);
    }
}




