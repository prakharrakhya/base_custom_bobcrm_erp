app_name = "custom_sector_crm"
app_title = "BobCRM"
app_publisher = "BobCRM"
app_description = "Basic CRM using ERPNext features"
app_email = "bob@crm.com"
app_license = "mit"

# Apps
# ------------------

required_apps = ["erpnext"]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
app_include_css = "/assets/custom_sector_crm/css/custom_sector_crm.css"
app_include_js = "/assets/custom_sector_crm/js/custom_sector_crm.js"

# Home Pages
# ----------

# application home page (will override Website Settings)
home_page = "app/bobcrm"

# website user home page (by Role)
role_home_page = {
	"Sales User": "app/bobcrm",
	"Sales Manager": "app/bobcrm",
	"System Manager": "app/bobcrm",
}

# Default Workspace
default_workspace = "BobCRM"

# Installation
# ------------

before_install = "custom_sector_crm.setup.install.before_install"
after_install = "custom_sector_crm.setup.install.after_install"

# After Migrate - Hide workspaces after every migration
after_migrate = ["custom_sector_crm.setup.install.after_migrate"]

# Boot Session
boot_session = "custom_sector_crm.startup.boot.boot_session"