// Copyright (c) 2023, Prafful Suthar and contributors
// For license information, please see license.txt
/* global frappe */

frappe.ui.form.on('Composite Key', {
  onload: frm => {
    if (!frm.doc__islocal) {
      setFieldOptions(frm);
    }
  },

  for_doctype: function (frm) {
    frm.set_value('composite_key_field', '');
    setFieldOptions(frm);
  },
});

function setFieldOptions(frm) {
  if (frm.doc.for_doctype) {
    frappe.call({
      method: 'frappe_utils.custom_methods.get_meta',
      args: {
        doctype: frm.doc.for_doctype,
      },
      freeze: true,
      callback: r => {
        const metaFields = r.message.fields;
        const validFields = metaFields
          .filter(df => df.fieldtype === 'Data')
          .map(df => df.fieldname);
        frm.set_df_property('composite_key_field', 'options', validFields);

        frm.get_field('composite_fields').grid.update_docfield_property(
          'field_name',
          'options',
          metaFields.map(df => df.fieldname),
        );
      },
    });
  }
}
