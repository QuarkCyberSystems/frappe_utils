// Copyright (c) 2023, Prafful Suthar and contributors
// For license information, please see license.txt
/* global $, frappe */
frappe.composite_key = {
  set_fieldname_select: frm => {
    if (frm.doc.for_doctype) {
      frappe.model.with_doctype(frm.doc.for_doctype, () => {
        const fields = $.map(
          frappe.get_doc('DocType', frm.doc.for_doctype).fields,
          d => {
            if (
              frappe.model.no_value_type.includes(d.fieldtype) &&
              !frappe.model.table_fields.includes(d.fieldtype)
            ) {
              return null;
            } else {
              return d;
            }
          },
        );
        const dataFields = fields
          .filter(df => df.fieldtype === 'Data')
          .map(d => {
            return { label: `${d.label} (${d.fieldtype})`, value: d.fieldname };
          });

        const compositeKeyFields = fields.map(d => {
          return { label: `${d.label} (${d.fieldtype})`, value: d.fieldname };
        });

        // add standard meta fields for composite keys
        frappe.model.std_fields.forEach(field => {
          if (field.fieldname === 'name') {
            compositeKeyFields.unshift({
              label: 'Name (Doc Name)',
              value: 'name',
            });
          } else {
            compositeKeyFields.push({
              label: `${field.label} (${field.fieldtype})`,
              value: field.fieldname,
            });
          }
        });

        frm.set_df_property('composite_key_field', 'options', dataFields);

        frm
          .get_field('composite_fields')
          .grid.update_docfield_property(
            'field_name',
            'options',
            compositeKeyFields,
          );
      });
    }
  },
};

frappe.ui.form.on('Composite Key', {
  onload: frm => {
    frappe.composite_key.set_fieldname_select(frm);
  },

  for_doctype: function (frm) {
    frm.set_value('composite_key_field', '');
    frm.doc.composite_fields = [];
    frm.refresh_fields();
    frappe.composite_key.set_fieldname_select(frm);
  },
});
