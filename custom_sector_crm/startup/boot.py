# Copyright (c) 2026, BobCRM and contributors
# For license information, please see license.txt

import frappe


def boot_session(bootinfo):
	"""Add BobCRM specific data to boot session"""
	if frappe.session.user == "Guest":
		return

	bootinfo.bobcrm = {
		"default_workspace": "BobCRM",
		"app_name": "BobCRM"
	}