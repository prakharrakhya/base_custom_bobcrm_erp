# Copyright (c) 2026, BobCRM and contributors
# For license information, please see license.txt

import frappe

no_cache = 1


def get_context(context):
	"""Get context for BobCRM landing page"""
	context.no_cache = 1

	# Redirect logged-in users directly to the app
	if frappe.session.user != "Guest":
		# Check if user has permission to access BobCRM
		from custom_sector_crm.api.permission import has_app_permission
		if has_app_permission():
			frappe.local.flags.redirect_location = "/app/bobcrm"
			raise frappe.Redirect

	context.title = "BobCRM"
	return context