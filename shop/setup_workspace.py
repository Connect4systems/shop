import frappe
import json


def create_shop_workspace():
    workspace_name = "Shop"

    if frappe.db.exists("Workspace Sidebar", workspace_name):
        frappe.delete_doc("Workspace Sidebar", workspace_name, force=True)

    if frappe.db.exists("Workspace", workspace_name):
        frappe.delete_doc("Workspace", workspace_name, force=True)

    ws = frappe.get_doc({
        "doctype": "Workspace",
        "title": "Shop",
        "label": "Shop",
        "module": "Shop",
        "app": "shop",
        "public": 1,
        "icon": "shopping-cart",
        "content": json.dumps([
            {
                "id": "point_of_sale",
                "type": "shortcut",
                "data": {
                    "shortcut_name": "Point of Sale",
                    "col": 3
                }
            },
            {
                "id": "material_request",
                "type": "shortcut",
                "data": {
                    "shortcut_name": "Material Request",
                    "col": 3
                }
            }
        ])
    })

    ws.insert(ignore_permissions=True)

    sidebar = frappe.get_doc({
        "doctype": "Workspace Sidebar",
        "title": "Shop",
        "app": "shop",
        "standard": 1,
        "items": [
            {
                "label": "Shop",
                "link_type": "Workspace",
                "link_to": ws.name,
                "type": "Link",
                "icon": "shopping-cart"
            }
        ]
    })

    sidebar.insert(ignore_permissions=True)

    frappe.db.commit()

    return "SUCCESS: Shop Workspace and Sidebar created"
