class GranularPermissionValidator:
    def __init__(self, custom_granular_permissions):
        self.custom_granular_permissions = custom_granular_permissions

    def has_custom_granular_permission(self):
        for perm in self.custom_granular_permissions:
            if perm.custom_granular_permission_check:
                return True

        return False
