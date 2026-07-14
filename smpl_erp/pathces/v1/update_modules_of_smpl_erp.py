import frappe
def execute():
    try:
        frappe.db.sql(""" update `tabModule Def` set custom = 0 , app_name = 'smpl_erp' where name in ('Sales','Operations','HR','Purchase')""")
        frappe.db.commit()
    except Exception as e:
        frappe.db.rollback()
        print(e)