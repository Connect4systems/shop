import frappe
import json


def create_shop_workspace():
	workspace_name = "Shop"
	shortcuts = [
		{
			"id": "pos",
			"type": "URL",
			"url": "/app/point-of-sale",
			"label": "POS",
		},
		{
			"id": "material_request",
			"type": "DocType",
			"link_to": "Material Request",
			"label": "Material Request",
		},
	]

	content = json.dumps(
		[
			{"id": "shortcut_header", "type": "header", "data": {"text": "Shortcuts", "col": 12}},
			*[
				{
					"id": shortcut["id"],
					"type": "shortcut",
					"data": {"shortcut_name": shortcut["label"], "col": 3},
				}
				for shortcut in shortcuts
			],
		]
	)

	if frappe.db.exists("Workspace", workspace_name):
		ws = frappe.get_doc("Workspace", workspace_name)
	else:
		ws = frappe.new_doc("Workspace")
		ws.name = workspace_name

	ws.update(
		{
			"title": workspace_name,
			"label": workspace_name,
			"module": "Shop",
			"app": "shop",
			"public": 1,
			"is_hidden": 0,
			"icon": "shopping-cart",
			"content": content,
		}
	)
	ws.set("shortcuts", [])
	for shortcut in shortcuts:
		ws.append(
			"shortcuts",
			{
				"type": shortcut["type"],
				"link_to": shortcut.get("link_to"),
				"url": shortcut.get("url"),
				"label": shortcut["label"],
			},
		)

	ws.save(ignore_permissions=True)

	if frappe.db.exists("Workspace Sidebar", workspace_name):
		sidebar = frappe.get_doc("Workspace Sidebar", workspace_name)
	else:
		sidebar = frappe.new_doc("Workspace Sidebar")
		sidebar.name = workspace_name

	sidebar.update(
		{
			"title": workspace_name,
			"app": "shop",
			"standard": 1,
		}
	)
	sidebar.set("items", [])
	sidebar.append(
		"items",
		{
			"label": workspace_name,
			"link_type": "Workspace",
			"link_to": ws.name,
			"type": "Link",
			"icon": "shopping-cart",
		},
	)
	sidebar.save(ignore_permissions=True)

	if frappe.db.exists("Desktop Icon", workspace_name):
		icon = frappe.get_doc("Desktop Icon", workspace_name)
	else:
		icon = frappe.new_doc("Desktop Icon")
		icon.name = workspace_name

	icon.update(
		{
			"label": workspace_name,
			"app": "shop",
			"standard": 1,
			"hidden": 0,
			"icon": "shopping-cart",
			"icon_type": "Link",
			"link_type": "Workspace Sidebar",
			"link_to": sidebar.name,
		}
	)
	icon.save(ignore_permissions=True)

	frappe.cache.delete_key("desktop_icons")
	frappe.cache.delete_key("bootinfo")

	frappe.db.commit()

	return "SUCCESS: Shop Workspace, Sidebar, and Desktop Icon created"
