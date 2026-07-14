app_name = "smpl_erp"
app_title = "Smpl Erp"
app_publisher = "Akshay Sharma"
app_description = "smpl_erp description"
app_email = "akshaysharma@nestorbird.com"
app_license = "MIT"


app_logo_url = "/assets/smpl_erp/images/Samarth Group Logo.jpg"

website_context = {
    "favicon": "/assets/smpl_erp/images/Samarth Group Logo.jpg",
    "splash_image": "/assets/smpl_erp/images/Samarth Group Logo.jpg",
}

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/smpl_erp/css/smpl_erp.css"
# app_include_js = "/assets/smpl_erp/js/smpl_erp.js"

# include js, css files in header of web template
# web_include_css = "/assets/smpl_erp/css/smpl_erp.css"
# web_include_js = "/assets/smpl_erp/js/smpl_erp.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "smpl_erp/public/scss/website"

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
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "smpl_erp.utils.jinja_methods",
# 	"filters": "smpl_erp.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "smpl_erp.install.before_install"
# after_install = "smpl_erp.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "smpl_erp.uninstall.before_uninstall"
# after_uninstall = "smpl_erp.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "smpl_erp.utils.before_app_install"
# after_app_install = "smpl_erp.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "smpl_erp.utils.before_app_uninstall"
# after_app_uninstall = "smpl_erp.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "smpl_erp.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"smpl_erp.tasks.all"
# 	],
# 	"daily": [
# 		"smpl_erp.tasks.daily"
# 	],
# 	"hourly": [
# 		"smpl_erp.tasks.hourly"
# 	],
# 	"weekly": [
# 		"smpl_erp.tasks.weekly"
# 	],
# 	"monthly": [
# 		"smpl_erp.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "smpl_erp.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "smpl_erp.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "smpl_erp.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["smpl_erp.utils.before_request"]
# after_request = ["smpl_erp.utils.after_request"]

# Job Events
# ----------
# before_job = ["smpl_erp.utils.before_job"]
# after_job = ["smpl_erp.utils.after_job"]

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
# 	"smpl_erp.auth.validate"
# ]

fixtures = [
    "Client Script",
    "Workspace",
    {
        "dt": "Print Format",
        "filters": {
            "name": [
                "in",
                [
                    "Banking Details",
                    "Client Agreement",
                    "Purchase Requisition",
                    "ProISO SignUp",
                    "Estimate Commercials",
                    "Quotation (Pricing Only)",
                    "Timesheet",
                    "Daily Timesheet",
                    "SMPL Audit Report",
                    "Proforma Invoice",
                    "Lead",
                    "Quotation (WO ManDays)",
                    "Meeting Attendance",
                    "MOM",
                    "Quotation"
                    
                ]
            ]}
    },


     {
        "dt": "Role",
        "filters": {
            "name": [
                "in",
                [
                    "Desk User",
                    "Accounts Executive",
                    "Expense Approver",
                    "SMPL Consultant",
                    "Jordensky",
                    "SMPL Manager",
                    "SMPL Sales Telecaller"
                ]
            ]}
    },

       {
        "dt": "Module Profile",
        "filters": {
            "name": [
                "in",
                [
                    "Accountant User",
                    "SMPL Consultant",
                    "Operations Manager",
                    "SMPL Sales Executive"
                ]
            ]}
    },      
]