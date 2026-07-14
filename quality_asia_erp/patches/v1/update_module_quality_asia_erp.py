import frappe
def execute():
    try:
        frappe.db.sql(""" update `tabModule Def` set custom = 0 , app_name = 'quality_asia_erp' where name in ('Certification', 'COMPLIANCES','SUPPORT','TRAININGS','HR')""")
        frappe.db.commit()
    except Exception as e:
        frappe.db.rollback()
        print(e)
