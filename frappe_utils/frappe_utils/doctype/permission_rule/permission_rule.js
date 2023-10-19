// Copyright (c) 2023, Prafful Suthar and contributors
// For license information, please see license.txt

/* global frappe, $, cur_frm */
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

  refresh: frm => {
    addCustomButtons(frm);
  },

  for_doctype: function (frm) {
    frm.doc.permission_rule_links = [];
    frappe.link_fields.set_link_fields_filter(frm);
    frm.refresh_fields();
  },
});

function addCustomButtons(frm) {
  frm.add_custom_button('Assign to User', () => {
    frappe
      .new_doc('Assign Permission Rule', {
        for_doctype: frm.doc.for_doctype,
      })
      .then(() => {
        cur_frm.trigger('for_doctype').then(() => {
          cur_frm.clear_table('permission_rules');
          cur_frm.add_child('permission_rules', {
            permission_rule: frm.doc.name,
          });
          cur_frm.refresh_fields();
        });
      });
  });

  frm.add_custom_button('View Assigned Permissions', () => {
    frappe.set_route('list', 'Assign Permission Rule', {
      for_doctype: frm.doc.for_doctype,
      'Assign Permission Rule Link.permission_rule': frm.doc.name,
    });
  });
}
