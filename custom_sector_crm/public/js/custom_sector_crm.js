// BobCRM - Basic CRM using ERPNext features

frappe.provide("bobcrm");

$(document).ready(function() {
	console.log("BobCRM loaded");
	
	// Redirect to BobCRM workspace on login if on home
	if (frappe.get_route().length === 0) {
		frappe.set_route('Workspaces', 'BobCRM');
	}
});

// BobCRM namespace with quick actions
bobcrm = {
	// Quick actions using ERPNext doctypes
	new_lead: function() {
		frappe.new_doc("Lead");
	},

	new_customer: function() {
		frappe.new_doc("Customer");
	},

	new_opportunity: function() {
		frappe.new_doc("Opportunity");
	},

	new_contact: function() {
		frappe.new_doc("Contact");
	},

	// Navigate to BobCRM workspace
	go_home: function() {
		frappe.set_route("Workspaces", "BobCRM");
	}
};

// Keyboard shortcuts
frappe.ui.keys.add_shortcut({
	shortcut: "alt+l",
	action: function() { bobcrm.new_lead(); },
	description: __("New Lead"),
	page: "*"
});

frappe.ui.keys.add_shortcut({
	shortcut: "alt+c",
	action: function() { bobcrm.new_customer(); },
	description: __("New Customer"),
	page: "*"
});

frappe.ui.keys.add_shortcut({
	shortcut: "alt+o",
	action: function() { bobcrm.new_opportunity(); },
	description: __("New Opportunity"),
	page: "*"
});

frappe.ui.keys.add_shortcut({
	shortcut: "alt+h",
	action: function() { bobcrm.go_home(); },
	description: __("Go to BobCRM"),
	page: "*"
});