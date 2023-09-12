from frappe_utils.frappe_perm_parser.frappe_orm_helper.frappe_sql_helper import (  # noqa: E501 isort: skip
    get_user_permissions_as_hash,
    get_linked_doctypes,
    PermHash,
)
from frappe_utils.frappe_perm_parser.frappe_orm_helper.frappe_query_builder_helper import (  # noqa: E501 isort: skip
    get_linked_doc_references,
    append_query_condition,
)


class QueryBuilderStrategy:
    def get_doctype_list(self, qb=None):

        return get_linked_doctypes(qb.get_sql())

    def append_field_level_control(self, qb=None, doctypes=[], user=None):
        user_permission_hash = get_user_permissions_as_hash(user, doctypes)

        if len(user_permission_hash[PermHash.all]) > 0:
            for key, value in user_permission_hash[PermHash.all].items():
                # Remove doctype reference which dont have a table
                # reference in provided query
                doctype_references = get_linked_doc_references(key, doctypes)

                for doc, values in doctype_references.items():
                    qb = append_query_condition(
                        qb,
                        doc,
                        {
                            "fieldname": values.get("fieldname")[0],
                            "value": value,
                        },  # noqa: E501
                    )

        if len(user_permission_hash[PermHash.specific]) > 0:
            for key, value in user_permission_hash[PermHash.specific].items():
                doctype_references = get_linked_doc_references(key, doctypes)

                for perms in value:
                    qb = append_query_condition(
                        qb,
                        perms.get("applicable_for"),
                        {
                            "fieldname": doctype_references[
                                perms.get("applicable_for")
                            ].get("fieldname"),
                            "value": [perms.get("doc")],
                        },
                    )

        if len(user_permission_hash[PermHash.self]) > 0:
            # Remove doctype reference which dont have a table
            # reference in provided query

            for doc in doctypes:
                if doc in user_permission_hash[PermHash.self]:
                    qb = append_query_condition(
                        qb,
                        doc,
                        {
                            "fieldname": "name",
                            "value": user_permission_hash[PermHash.self].get(
                                doc
                            ),  # noqa: E501
                        },
                    )

        return qb

    def append_global_level_control(self, qb=None, doctypes=[], user=None):

        return qb
