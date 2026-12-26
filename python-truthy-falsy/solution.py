from typing import Any


def is_truthy(value: Any) -> bool:
    """
    Return the truthiness of `value` exactly as Python's own
    rules would determine it (equivalent to bool(value), but
    implement the logic explicitly rather than calling bool()
    directly, handle None, numbers, strings, lists, tuples,
    dicts, and sets).
    """
    if value == False or value == "false" or value == 0 or value == 0.0 or value == "" or value == [] or value == () or value == {} or value == set() or value == None :
        return False
    else:
        return True

def first_truthy(values: list) -> Any | None:
    """
    Return the first value in `values` that is truthy. If no
    value in the list is truthy, return None.
    Do not use Python's built-in `any()`, implement the scan
    explicitly using is_truthy-style checks.
    """
    for i in range(len(values)):
        if is_truthy(values[i]) == True:
            return values[i]
        else:
            if i < len(values):
                i += 1
            else:
                return None
