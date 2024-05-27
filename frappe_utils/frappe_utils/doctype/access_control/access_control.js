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
    setPermissionRuleFilters(frm);
  },

  refresh(frm) {
    addCustomButtons(frm);
    renderRoleEditor(frm);
    setPermissionRuleFilters(frm);
    frm.trigger('set_applicable_for_constraint');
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

    frm.clear_table('has_permission_rule');
    frm.add_child('has_permission_rule');
    setPermissionRuleFilters(frm);
    frm.refresh_fields();
  },

  apply_to_all_doctypes: frm => {
    frm.trigger('set_applicable_for_constraint');
  },

  enable_user_permission: frm => {
    if (!frm.doc.enable_user_permission) {
      frm.set_value('for_doctype', '');
    }

    if (frm.doc.enable_user_permission === 0) {
      clearUserPermission(frm);
    }

    frm.trigger('set_applicable_for_constraint');
  },

  set_applicable_for_constraint: frm => {
    frm.toggle_reqd(
      'applicable_for',
      !frm.doc.apply_to_all_doctypes && frm.doc.enable_user_permission,
    );

    if (frm.doc.apply_to_all_doctypes && frm.doc.applicable_for) {
      frm.set_value('applicable_for', null, null, true);
    }
  },
});

function renderRoleEditor(frm) {
  if (frm.roles_editor) {
    frm.roles_editor.wrapper.empty();
  }

  const role_area = $('<div class="role-editor">').appendTo(
    frm.fields_dict.roles_html.wrapper,
  );

  frm.roles_editor = new frappe.RoleEditor(role_area, frm, false);

  frm.roles_editor.show();
}

function addCustomButtons(frm) {
  frm.add_custom_button('Assign to User', () => {
    frappe
      .new_doc('User Access Control', {
        module: frm.doc.module,
      })
      .then(() => {
        cur_frm.trigger('for_doctype').then(() => {
          cur_frm.clear_table('access_controls');
          cur_frm.add_child('access_controls', {
            access_control: frm.doc.name,
          });
          cur_frm.refresh_fields();
        });
      });
  });

  frm.add_custom_button('View Assigned Access Controls', () => {
    frappe.set_route('list', 'User Access Control', {
      module: frm.doc.module,
      'User Access Control Link.access_control': frm.doc.name,
    });
  });
}

function setPermissionRuleFilters(frm) {
  frm.fields_dict.has_permission_rule.grid.get_field(
    'permission_rule',
  ).get_query = () => {
    return {
      filters: [['Permission Rule', 'for_doctype', '=', frm.doc.for_doctype]],
    };
  };
}

function clearUserPermission(frm) {
  frm.doc.for_value = '';
  frm.doc.applicable_for = '';
  frm.doc.apply_to_all_doctypes = 0;
  frm.doc.is_default = 0;
  frm.refresh_fields();
}
