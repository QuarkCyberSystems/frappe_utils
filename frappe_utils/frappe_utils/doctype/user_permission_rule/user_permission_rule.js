// Copyright (c) 2023, Prafful Suthar and contributors
// For license information, please see license.txt

/* global frappe */
frappe.ui.form.on('User Permission Rule', {
  setup: function (frm) {
    setPermissionRuleFilters(frm);
  },

  validate: function (frm) {
    checkForDuplicates(frm);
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

function checkForDuplicates(frm) {
  const permissionRuleLinkChild = frm.doc.permission_rules;

  const permissionRuleLinkFilteredList = permissionRuleLinkChild.map(item => ({
    permission_rule: item.permission_rule,
  }));

  const seen = new Set();
  for (const item of permissionRuleLinkFilteredList) {
    const value = `${item.link_doctype}-${item.link_name}`;
    if (seen.has(value)) {
      frappe.throw(
        /* eslint-disable */
        __(
          /* eslint-enable */
          '<strong>Duplicate</strong> Permission Rule are <strong>not</strong> allowed',
        ),
      );
    }
    seen.add(value);
  }
}
