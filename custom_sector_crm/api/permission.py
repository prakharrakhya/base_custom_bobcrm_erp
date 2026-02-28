# Copyright (c) 2026, BobCRM and contributors
# For license information, please see license.txt

import frappe


def has_app_permission():
	"""Check if user has permission to access BobCRM app"""
	# Allow all logged-in users to access the app
	if frappe.session.user == "Guest":
		return False

	# Check if user has any of the required roles
	allowed_roles = ["System Manager", "Sales User", "Sales Manager", "Administrator"]
	user_roles = frappe.get_roles(frappe.session.user)

	return any(role in user_roles for role in allowed_roles)