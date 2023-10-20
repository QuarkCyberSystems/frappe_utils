from functools import wraps
from typing import Callable

import frappe

from frappe_utils.common.pre_hook_validate import should_skip_hook


def exclude_doc_event_hooks(in_migrate=True):
    def decorator(func):
        def wrapper(self, method=None):
            if in_migrate and should_skip_hook():
                return True

            return func(self, method)

        return wrapper

    return decorator


def __generate_request_cache_key(args: tuple, kwargs: dict):
    """Generate a key for the cache."""
    if not kwargs:
        return hash(args)
    return hash((args, frozenset(kwargs.items())))


def utils_redis_cache(
    ttl: int | None = 3600, user: str | bool | None = None
) -> Callable:
    """Decorator to cache method calls and its return values in Redis

    args:
            ttl: time to expiry in seconds, defaults to 1 hour
            user: `true` should cache be specific to session user.
    """

    def wrapper(func: Callable = None) -> Callable:
        func_key = f"{func.__module__}.{func.__qualname__}"

        def clear_cache():
            frappe.cache().delete_keys(func_key)

        func.clear_cache = clear_cache
        func.ttl = ttl if not callable(ttl) else 3600

        @wraps(func)
        def redis_cache_wrapper(*args, **kwargs):
            config = {"disable_cache": False}  # default value
            val = None
            result = func(*args, **kwargs)

            # Check if result is a tuple
            if isinstance(result, tuple):
                # Extracting config
                for item in result:
                    if isinstance(item, dict) and "disable_cache" in item:
                        config = item

                length = len(result)
                if length == 2:
                    val = result[0]
                else:
                    # Get a subsequence of 'result' excluding the last element
                    val = result[: length - 1]
            else:
                val = result

            disable_cache = config.get("disable_cache")
            if disable_cache:
                return val

            func_call_key = func_key + str(
                __generate_request_cache_key(args, kwargs)
            )  # noqa: E501
            if frappe.cache().exists(func_call_key):
                return frappe.cache().get_value(func_call_key, user=user)
            else:
                val = func(*args, **kwargs)
                ttl = getattr(func, "ttl", 3600)
                frappe.cache().set_value(
                    func_call_key, val, expires_in_sec=ttl, user=user
                )
                return val

        return redis_cache_wrapper

    if callable(ttl):
        return wrapper(ttl)
    return wrapper
