// Copyright (c) 2023, Prafful Suthar and contributors
// For license information, please see license.txt

/* global frappe, $ */
frappe.link_fields = {
  set_link_fields_filter: frm => {
    if (frm.doc.for_doctype) {
      frappe.model.with_doctype(frm.doc.for_doctype, () => {
        const fields = $.map(
          frappe.get_doc('DocType', frm.doc.for_doctype).fields,
          d => {
            if (d.fieldtype === 'Link') {
              return d.options;
            } else {
              return null;
            }
          },
        );

        frm.fields_dict.permission_rule_links.grid.get_field(
          'link_doctype',
        ).get_query = function (doc) {
          return { filters: [['DocType', 'name', 'in', fields]] };
        };
      });
    }
  },
};

frappe.ui.form.on('Permission Rule', {
  setup: function (frm) {
    frappe.link_fields.set_link_fields_filter(frm);
  },

  for_doctype: function (frm) {
    frm.doc.permission_rule_links = [];
    frappe.link_fields.set_link_fields_filter(frm);
    frm.refresh_fields();
  },
});
