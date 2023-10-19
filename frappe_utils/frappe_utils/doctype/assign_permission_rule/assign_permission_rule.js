// Copyright (c) 2023, Prafful Suthar and contributors
// For license information, please see license.txt

/* global frappe */
frappe.ui.form.on('Assign Permission Rule', {
  setup: function (frm) {
    setPermissionRuleFilters(frm);
  },

  for_doctype: function (frm) {
    frm.clear_table('permission_rules');
    frm.add_child('permission_rules');
    setPermissionRuleFilters(frm);
    frm.refresh_fields();
  },
});

function setPermissionRuleFilters(frm) {
  frm.fields_dict.permission_rules.grid.get_field('permission_rule').get_query =
    () => {
      return {
        filters: [['Permission Rule', 'for_doctype', '=', frm.doc.for_doctype]],
      };
    };
}
