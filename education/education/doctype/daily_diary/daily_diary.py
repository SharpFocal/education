# Copyright (c) 2026, Frappe Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt


import frappe
from frappe import _
from frappe.model.document import Document

from education.education.doctype.student_batch_name.student_batch_name import (
	get_batch_students,
)


class DailyDiary(Document):
	def validate(self):
		if not self.entries:
			frappe.throw(_("Add at least one entry."))


@frappe.whitelist()
@frappe.validate_and_sanitize_search_inputs
def student_query(doctype, txt, searchfield, start, page_len, filters):
	"""Return students enrolled in the selected batch."""
	filters = filters or {}
	students = get_batch_students(filters.get("student_batch"))
	if not students:
		return []

	names = [student["student"] for student in students]
	return frappe.db.sql(
		"""
		SELECT name, student_name
		FROM `tabStudent`
		WHERE name IN %(names)s
			AND (name LIKE %(txt)s OR ifnull(student_name, '') LIKE %(txt)s)
		ORDER BY
			if(locate(%(_txt)s, name), locate(%(_txt)s, name), 99999),
			student_name
		LIMIT %(start)s, %(page_len)s
		""",
		{
			"names": names,
			"txt": f"%{txt}%",
			"_txt": txt.replace("%", ""),
			"start": start,
			"page_len": page_len,
		},
	)
