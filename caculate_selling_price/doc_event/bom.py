# Copyright (c) 2025, Scopen and contributors
# For license information, please see license.txt

import frappe
from frappe import _


def on_submit(doc, method):
	# Find Item PRice for the Bom ITEM
	prices = frappe.get_all("Item Price", filters={"item_code": doc.item})

	item = frappe.get_doc("Item", doc.item)
	if item.item_group is None:
		return

	item_group = frappe.get_doc("Item Group", item.item_group)

	if len(prices) > 0:
		price = frappe.get_doc("Item Price", prices[0])
		price.price_list_rate = doc.total_cost * (1 / item_group.custom_markup * 100)
		price.save()
	else:
		price = frappe.get_doc("Item Price")
		price.price_list_rate = doc.total_cost
		price.price_list = "???"
		price.uom = item.uom
		price.save()
