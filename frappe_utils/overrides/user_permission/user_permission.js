/* global frappe */

frappe.ui.form.on('User Permission', {
  refresh: frm => {
    handleActivePermissionRule(frm);
  },

  custom_granular_permission_check: frm => {
    setDefaultPermissions(frm);
  },
});

function handleActivePermissionRule(frm) {
  if (frm.doc.custom_has_permission_rule) {
    frm.disable_form();
    frm.set_intro('');
    frm.set_intro(
      'Following permissions are read-only as they have a active Permission Rule',
    );
  }
}

function setDefaultPermissions(frm) {
  if (!frm.doc.custom_granular_permission_check) {
    frm.set_value('custom_granular_permission_select', 0);
    frm.set_value('custom_granular_permission_read', 0);
    frm.set_value('custom_granular_permission_write', 0);
    frm.set_value('custom_granular_permission_create', 0);
    frm.set_value('custom_granular_permission_delete', 0);
    frm.set_value('custom_granular_permission_submit', 0);
    frm.set_value('custom_granular_permission_cancel', 0);
    frm.set_value('custom_granular_permission_amend', 0);
  } else {
    frm.set_value('custom_granular_permission_select', 1);
    frm.set_value('custom_granular_permission_read', 1);
  }
}
