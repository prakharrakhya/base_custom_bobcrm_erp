# Copyright (c) 2026, BobCRM and contributors
# For license information, please see license.txt

import frappe


@frappe.whitelist()
def hide_other_workspaces():
	"""Hide all workspaces except BobCRM - callable API"""
	if not frappe.has_permission("Workspace", "write"):
		frappe.throw("You don't have permission to modify workspaces")
	
	hidden_count = 0
	
	# Get all workspaces that are not BobCRM
	workspaces = frappe.get_all("Workspace", 
		filters={"name": ["!=", "BobCRM"]},
		pluck="name"
	)
	
	# Hide each workspace
	for workspace in workspaces:
		try:
			frappe.db.set_value("Workspace", workspace, "is_hidden", 1)
			hidden_count += 1
		except Exception as e:
			frappe.log_error(f"Error hiding workspace {workspace}: {e}")
			
	# Make sure BobCRM is visible and public
	if frappe.db.exists("Workspace", "BobCRM"):
		frappe.db.set_value("Workspace", "BobCRM", {
			"is_hidden": 0,
			"public": 1
		})
	
	frappe.db.commit()
	
	return {
		"success": True,
		"hidden_workspaces": hidden_count,
		"message": f"Successfully hidden {hidden_count} workspaces. Only BobCRM is now visible."
	}


@frappe.whitelist()
def show_only_bobcrm():
	"""Ensure only BobCRM workspace is visible"""
	return hide_other_workspaces()


@frappe.whitelist()
def get_crm_stats():
	"""Get CRM statistics for dashboard"""
	stats = {}
	
	try:
		# Count open leads
		stats["open_leads"] = frappe.db.count("CRM Lead", {"status": "Open"}) or 0
		
		# Count all leads
		stats["total_leads"] = frappe.db.count("CRM Lead") or 0
		
		# Count open deals
		stats["open_deals"] = frappe.db.count("CRM Deal", {"status": ["in", ["Open", "In Progress"]]}) or 0
		
		# Count all deals
		stats["total_deals"] = frappe.db.count("CRM Deal") or 0
		
		# Count pending activities
		stats["pending_activities"] = frappe.db.count("CRM Activity", {"status": ["in", ["Open", "In Progress"]]}) or 0
		
		# Count all activities
		stats["total_activities"] = frappe.db.count("CRM Activity") or 0
		
		# Total deal value
		result = frappe.db.sql("""
			SELECT COALESCE(SUM(deal_value), 0) as total
			FROM `tabCRM Deal`
			WHERE status IN ('Open', 'In Progress')
		""", as_dict=True)
		stats["total_deal_value"] = result[0].total if result else 0
		
		# Won deals value
		won_result = frappe.db.sql("""
			SELECT COALESCE(SUM(deal_value), 0) as total
			FROM `tabCRM Deal`
			WHERE status = 'Won'
		""", as_dict=True)
		stats["won_deal_value"] = won_result[0].total if won_result else 0
		
	except Exception as e:
		frappe.log_error(f"Error getting CRM stats: {e}")
	
	return stats