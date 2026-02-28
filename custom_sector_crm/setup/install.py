# Copyright (c) 2026, BobCRM and contributors
# For license information, please see license.txt

import frappe


def before_install():
	"""Run before installing the app"""
	pass


def after_install():
	"""Run after installing the app - This runs when app is installed on a new site"""
	print("BobCRM: Running after_install hook...")
	hide_all_workspaces_except_bobcrm()
	setup_website_settings()
	frappe.db.commit()
	print("BobCRM: Installation complete - Only BobCRM workspace is visible")


def after_migrate():
	"""Run after every migrate - ensures workspaces stay hidden"""
	hide_all_workspaces_except_bobcrm()
	frappe.db.commit()


def hide_all_workspaces_except_bobcrm():
	"""Hide all workspaces except BobCRM"""
	try:
		# Get all workspaces
		all_workspaces = frappe.get_all("Workspace", pluck="name")
		
		hidden_count = 0
		for workspace in all_workspaces:
			if workspace != "BobCRM":
				# Hide this workspace
				frappe.db.set_value("Workspace", workspace, "is_hidden", 1, update_modified=False)
				hidden_count += 1
		
		# Ensure BobCRM is visible
		if frappe.db.exists("Workspace", "BobCRM"):
			frappe.db.set_value("Workspace", "BobCRM", {
				"is_hidden": 0,
				"public": 1
			}, update_modified=False)
		
		print(f"BobCRM: Hidden {hidden_count} workspaces, only BobCRM is visible")
		
	except Exception as e:
		print(f"BobCRM: Error hiding workspaces - {e}")
		frappe.log_error(f"BobCRM: Error hiding workspaces - {e}")


def setup_website_settings():
	"""Configure website settings for BobCRM"""
	try:
		# Set home page
		frappe.db.set_single_value("Website Settings", "home_page", "app/bobcrm")
	except Exception as e:
		print(f"BobCRM: Could not set website settings - {e}")


def setup_roles():
	"""Ensure necessary roles exist"""
	roles = ["Sales User", "Sales Manager"]
	for role in roles:
		if not frappe.db.exists("Role", role):
			frappe.get_doc({
				"doctype": "Role",
				"role_name": role,
				"desk_access": 1
			}).insert(ignore_permissions=True)