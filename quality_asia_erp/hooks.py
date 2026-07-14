from . import __version__ as app_version

app_name = "quality_asia_erp"
app_title = "Quality Asia Erp"
app_publisher = "Akshay Sharma"
app_description = "Quality Asia ERP"
app_icon = "octicon octicon-file-directory"
app_color = "grey"
app_email = "akshaysharma@nestorbird.com"
app_license = "MIT"

app_logo_url = "/assets/quality_asia_erp/images/Quality-asia-Final.jpg"


website_context = {
    "favicon": "/assets/quality_asia_erp/images/Quality-asia-Final.jpg",
    "splash_image": "/assets/quality_asia_erp/images/Quality-asia-Final.jpg",
}

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/quality_asia_erp/css/quality_asia_erp.css"
# app_include_js = "/assets/quality_asia_erp/js/quality_asia_erp.js"

# include js, css files in header of web template
# web_include_css = "/assets/quality_asia_erp/css/quality_asia_erp.css"
# web_include_js = "/assets/quality_asia_erp/js/quality_asia_erp.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "quality_asia_erp/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
#	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Installation
# ------------

# before_install = "quality_asia_erp.install.before_install"
# after_install = "quality_asia_erp.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "quality_asia_erp.uninstall.before_uninstall"
# after_uninstall = "quality_asia_erp.uninstall.after_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "quality_asia_erp.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
#	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
#	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
#	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
#	"*": {
#		"on_update": "method",
#		"on_cancel": "method",
#		"on_trash": "method"
#	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
#	"all": [
#		"quality_asia_erp.tasks.all"
#	],
#	"daily": [
#		"quality_asia_erp.tasks.daily"
#	],
#	"hourly": [
#		"quality_asia_erp.tasks.hourly"
#	],
#	"weekly": [
#		"quality_asia_erp.tasks.weekly"
#	]
#	"monthly": [
#		"quality_asia_erp.tasks.monthly"
#	]
# }

# Testing
# -------

# before_tests = "quality_asia_erp.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
#	"frappe.desk.doctype.event.event.get_events": "quality_asia_erp.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
#	"Task": "quality_asia_erp.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Request Events
# ----------------
# before_request = ["quality_asia_erp.utils.before_request"]
# after_request = ["quality_asia_erp.utils.after_request"]

# Job Events
# ----------
# before_job = ["quality_asia_erp.utils.before_job"]
# after_job = ["quality_asia_erp.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
#	"quality_asia_erp.auth.validate"
# ]


fixtures = [
    "Client Script",

	{
        "dt": "Workspace",
        "filters": {
            "name": [
                "in",
                [
                    "SUPPORT",
					"EXPENSES",
					"CERTIFICATION",
					"TRAININGS",
					"COMPLIANCES"
                ]
            ]}
    },

    {
        "dt": "Dashboard Chart",
        "filters": {
            "name": [
                "in",
                [
                    "Certification Status",
                    "Purchase Bills Analysis",
                    "Office Overheads Spends",
					"Expense Voucher Categorisation",
					"Project Status",
					"Client SignUps"
                ]
            ]}
    },
    

    {
        "dt": "Letter Head",
        "filters": {
            "name": [
                "in",
                [
                    "QUALITY ASIA",
                ]
            ]}
    },
	{
        "dt": "Role",
        "filters": {
            "name": [
                "in",
                [
                    "Accounts Executive",
                    "Jordensky",
					"Accreditation Auditor",
					"Accounting Firm",
					"Expense Approver",
					"Expense Maker",
					"QA Witness Auditor",
					"QA Compliance Manager",
					"QA Report Reviewer & CDG",
					"QA Auditor",
					"QA Marketing Executive",
					"QA Operations Executive",
					"QA Certification Manager"
                ]
            ]}
    },
        {
        "dt": "Module Profile",
        "filters": {
            "name": [
                "in",
                [
                    "Accounting Firm",
					"Marketing",
					"QA Management User",
					"QA ADMIN"
                ]
            ]}
    },

    {
        "dt": "Print Format",
        "filters": {
            "name": [
                "in",
                [
                    "Application Review",
                    "Lead",
                    "Transfer Request",
                    "Monthly Payroll",
                    "Multisite Annexure",
                    "Auditor Agreement",
					"Employee NDA",
					"Supplier NDA",
					"Certification Agreement",
					"Certification New",
					"Appointment Letter",
					"Lead Auditor Training Certificate",
					"Internal Auditor Certificate",
					"Lead Auditor Certificate",
                    "COMPLAINT CAR",
                    "Expense Voucher",
                    "AUDIT REPORT",
                    "PROFORMA INVOICE",
                    "PROJECT CHARTER",
                    "Master List of Documents",
                    "CAF",
                    "Audit Checklist",
                    "CPD",
                    "SPL QUOTATION",
                    "AUDIT PLAN",
                    "Synthesis Report (9001)",
                    "AUDIT REPORT REVIEW",
                    "Travel Refund Proforma",
                    "Auditor Qualification",
                    "COMMERCIALS",
                    "ISO QUOTATION",
                    "Training Plan & Record",
                    "Draft Certificate",
                    "Multisite Annexure (4+ Sites)",
                    "NC INTIMATION REPORT"
                ]
            ]}
    },
    
]