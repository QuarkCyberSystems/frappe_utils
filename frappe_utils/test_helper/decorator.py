import frappe
from functools import wraps
from typing import Callable
from frappe_utils.test_helper.util_testing_helper import state, UtilTestingHelper


def bootstrap_doctype(doctype) -> Callable:
    def decorator(func):
        def wrapper(self, method=None):
            if state.get(doctype) and state[doctype]["bootstrap"] == True:
                print(
                    f"[bootstrap_doctype] {doctype} already bootstrapped."
                )  # noqa: T001, 501
                return

            return func(self, method)

        return wrapper

    return decorator


def spin_examples(doctype) -> Callable:
    def decorator(func):
        def wrapper(self, method=None):
            @wraps(func)
            def create_docs():
                docs = func(self, method)
                for doc in docs:
                    new_doc = frappe.get_doc(doc)
                    new_doc.insert()
                    UtilTestingHelper().append_tear_down_doc(doctype, new_doc.name)

                return True

            return create_docs

        return wrapper

    return decorator
