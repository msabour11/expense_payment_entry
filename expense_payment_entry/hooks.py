app_name = "expense_payment_entry"
app_title = "Expense Payment Entry"
app_publisher = "Mohamed Sabour"
app_description = "Expnese Payment Entry"
app_email = "eng.mohammed.sabour@gmail.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "expense_payment_entry",
# 		"logo": "/assets/expense_payment_entry/logo.png",
# 		"title": "Expense Payment Entry",
# 		"route": "/expense_payment_entry",
# 		"has_permission": "expense_payment_entry.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/expense_payment_entry/css/expense_payment_entry.css"
# app_include_js = "/assets/expense_payment_entry/js/expense_payment_entry.js"

# include js, css files in header of web template
# web_include_css = "/assets/expense_payment_entry/css/expense_payment_entry.css"
# web_include_js = "/assets/expense_payment_entry/js/expense_payment_entry.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "expense_payment_entry/public/scss/website"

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

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "expense_payment_entry/public/icons.svg"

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
# 	"methods": "expense_payment_entry.utils.jinja_methods",
# 	"filters": "expense_payment_entry.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "expense_payment_entry.install.before_install"
# after_install = "expense_payment_entry.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "expense_payment_entry.uninstall.before_uninstall"
# after_uninstall = "expense_payment_entry.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "expense_payment_entry.utils.before_app_install"
# after_app_install = "expense_payment_entry.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "expense_payment_entry.utils.before_app_uninstall"
# after_app_uninstall = "expense_payment_entry.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "expense_payment_entry.notifications.get_notification_config"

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
# 		"expense_payment_entry.tasks.all"
# 	],
# 	"daily": [
# 		"expense_payment_entry.tasks.daily"
# 	],
# 	"hourly": [
# 		"expense_payment_entry.tasks.hourly"
# 	],
# 	"weekly": [
# 		"expense_payment_entry.tasks.weekly"
# 	],
# 	"monthly": [
# 		"expense_payment_entry.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "expense_payment_entry.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "expense_payment_entry.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "expense_payment_entry.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["expense_payment_entry.utils.before_request"]
# after_request = ["expense_payment_entry.utils.after_request"]

# Job Events
# ----------
# before_job = ["expense_payment_entry.utils.before_job"]
# after_job = ["expense_payment_entry.utils.after_job"]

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
# 	"expense_payment_entry.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

