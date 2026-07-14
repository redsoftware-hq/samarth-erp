// Copyright (c) 2024, Akshay Sharma and contributors
// For license information, please see license.txt

frappe.ui.form.on('AUDIT REPORT REVIEW', {

	review_date: function(frm){
		CalculateTAT(frm);
	},


    report_submission_date: function(frm){
		CalculateTAT(frm);
	},
});

function CalculateTAT(frm){
		let reviewDate = frm.doc.review_date;
        let ReportSubmissionDate = frm.doc.report_submission_date;

	
		if (ReportSubmissionDate && reviewDate) {
			let diffInDays = frappe.datetime.get_diff(reviewDate, ReportSubmissionDate);
			frm.set_value('report_review_tat_days', diffInDays);
		}
		else {
			frm.set_value('report_review_tat_days', 0);
		}
	}
