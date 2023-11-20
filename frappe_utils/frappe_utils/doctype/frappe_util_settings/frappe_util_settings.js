// Copyright (c) 2023, Prafful Suthar and contributors
// For license information, please see license.txt
/* global frappe, __ */

frappe.ui.form.on('Frappe Util Settings', {
  refresh: function (frm) {
    frm.add_custom_button(__('Sync Masters'), function () {
      frappe.call({
        method: 'frappe_utils.commands.site.sync_masters_api',
        callback: r => {},
      });
    });
  },
});
