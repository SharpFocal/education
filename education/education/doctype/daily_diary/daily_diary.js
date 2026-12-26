// Copyright (c) 2026, Frappe Technologies Pvt. Ltd. and contributors
// For license information, please see license.txt

frappe.ui.form.on('Daily Diary', {
  onload: function (frm) {
    frm.set_query('student', 'entries', function () {
      return {
        query: 'education.education.doctype.daily_diary.daily_diary.student_query',
        filters: { student_batch: frm.doc.student_batch },
      }
    })

    frm.set_query('subject', 'entries', function () {
      if (!frm.doc.course) {
        return {}
      }
      return {
        filters: { course: frm.doc.course },
      }
    })
  },
})
