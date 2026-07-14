// Copyright (c) 2024, Akshay Sharma and contributors
// For license information, please see license.txt

frappe.ui.form.on('AUDIT REPORT', {
	report_submission_date: function(frm){
		audit_report_TAT(frm);
	},
	last_date_of_audit: function(frm){
		audit_report_TAT(frm);
	}
});


function audit_report_TAT(frm){
	let ReportSubmitDate = frm.doc.report_submission_date;
	let LastDateOfAudit = frm.doc.last_date_of_audit;
	if (ReportSubmitDate && LastDateOfAudit){
		let diffInDays = frappe.datetime.get_diff(ReportSubmitDate, LastDateOfAudit);
		frm.set_value('audit_report_tat_days', diffInDays);
	}
	else{
		frm.set_value('audit_report_tat_days', 0);
	}
}