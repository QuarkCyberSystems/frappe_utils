import unittest


class TestQueryBuilderPerms(unittest.TestCase):
    def set_up(self):
        # add user1 as our test user
        # add test data
        # Example
        #   add customer (cust-1, cust-2, cust-3)
        #   add warehouse (war-1, war-2, war-3)
        #   add invoice multiple invoices with combination of cust + warehouse

        # Add User Permissions for our use1
        # add perimssion he has access to cust1 for invoice
        # make a query builder (check readme or here - https://gitlab.com/castlecraft/frappe_utils#examples) # noqa: E501
        # run above query via `has_valid_perms` and make sure only correct
        # invoices are visible

        # similarly check for at least 3 cases
        pass

    def test_single_doc_permission(self):

        pass

    def test_multi_doc_permissions(self):

        pass

    def test_query_builder_with_join(self):

        pass

    def test_query_builder_with_groups(self):

        pass
