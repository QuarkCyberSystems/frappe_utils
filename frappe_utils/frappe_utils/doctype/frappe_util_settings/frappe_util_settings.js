// Copyright (c) 2023, Prafful Suthar and contributors
// For license information, please see license.txt
/* global frappe, __ */

frappe.ui.form.on('Frappe Util Settings', {
  refresh: function (frm) {
    frm.add_custom_button(__('Sync Masters'), function () {
      frappe.dom.freeze();
      frappe.call({
        method: 'frappe_utils.commands.site.sync_masters_api',
        freeze: true,
        callback: res => {
          frappe.dom.unfreeze();
          frappe.msgprint(
            /* eslint-disable */
            'Sync master for all apps have been enqueued as a background process, they will be synchronized in background please check error log for failures',
            /* eslint-enable */
          );
        },
        error: res => {
          frappe.dom.unfreeze();
        },
      });
    });
  },
});
