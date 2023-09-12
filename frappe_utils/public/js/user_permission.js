/* global frappe */

frappe.ui.form.on('User Permission', {
  custom_granular_permission: frm => {
    setDefaultPermissions(frm);
  },
});

function setDefaultPermissions(frm) {
  if (!frm.doc.custom_granular_permission) {
    frm.set_value('custom_select', 0);
    frm.set_value('custom_read', 0);
    frm.set_value('custom_write', 0);
    frm.set_value('custom_create', 0);
    frm.set_value('custom_delete', 0);
    frm.set_value('custom_submit', 0);
    frm.set_value('custom_cancel', 0);
    frm.set_value('custom_amend', 0);
  } else {
    frm.set_value('custom_select', 1);
    frm.set_value('custom_read', 1);
  }
}
