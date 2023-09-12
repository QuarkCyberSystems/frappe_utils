# Validate with granular permission from `User Permission`
# based on hook action.

# Note: Following hook is called `before_validate` for all
def validate(doc, method=None):

    # Check `get_user_permissions_as_hash` from frappe_sql_helper if
    #        it serves any purpose, It provides a bifercated hash of
    #        what access a user has.
    #        Ideally user permissions from frappe itself should be fine

    pass
