// Copyright (c) 2024, Prafful Suthar and contributors
// For license information, please see license.txt

frappe.ui.form.on('Access Control', {
  setup: frm => {
    frm.set_query('applicable_for', () => {
      return {
        query:
          'frappe.core.doctype.user_permission.user_permission.get_applicable_for_doctype_list',
        doctype: frm.doc.for_doctype,
      };
    });
  },

  refresh(frm) {
    if (frm.roles_editor) {
      frm.roles_editor.wrapper.empty();
    }

    const role_area = $('<div class="role-editor">').appendTo(
      frm.fields_dict.roles_html.wrapper,
    );

    frm.roles_editor = new frappe.RoleEditor(role_area, frm, false);

    frm.roles_editor.show();
  },

  for_doctype: frm => {
    frm.set_query('for_doctype', () => {
      return {
        filters: {
          issingle: 0,
          istable: 0,
        },
      };
    });
  },

  apply_to_all_doctypes: frm => {
    frm.trigger('set_applicable_for_constraint');
  },

  set_applicable_for_constraint: frm => {
    frm.toggle_reqd('applicable_for', !frm.doc.apply_to_all_doctypes);

    if (frm.doc.apply_to_all_doctypes && frm.doc.applicable_for) {
      frm.set_value('applicable_for', null, null, true);
    }
  },
});
