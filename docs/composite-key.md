## Composite Key

Create custom composite keys for different DocType

1.  **For Doctype**: Choose the DocType for which you want to create a composite key.
2.  **Key Separator**: Define the separator character that will be used to separate fields in the composite key (Default to .)
3.  **Composite Key Field**: Select a field in the target DocType where the generated composite key will be stored.
4.  **Composite Fields**: Add fields from the target DocType that you want to include in the composite key. The order of fields in the Child Table determines their order in the composite key.

## Example

1. ![Composite Key](https://gitlab.com/castlecraft/frappe_utils/-/blob/main/docs/images/define-composite-key.png?ref_type=heads)
2. ![Generated Composite Key](https://gitlab.com/castlecraft/frappe_utils/-/blob/main/docs/images/generated-composite-key.png?ref_type=heads)
