"""
The `compat` module provides support for backwards compatibility with older
versions of python, and compatibility wrappers around optional packages.
"""
# flake8: noqa
import sys
import hmac


PY3 = sys.version_info[0] == 3


if PY3:
    string_types = str,
    text_type = str
else:
    string_types = basestring,
    text_type = unicode


try:
    import json
except ImportError:
    import simplejson as json


def timedelta_total_seconds(delta):
    """TODO: Implement this function"""
    return delta.days * 86400 + delta.seconds + delta.microseconds / 1e6


try:
    constant_time_compare = hmac.compare_digest
except AttributeError:
    # Fallback for Python < 2.7.7 and Python < 3.3
    def constant_time_compare(val1, val2):
        """
        Returns True if the two strings are equal, False otherwise.

        The time taken is independent of the number of characters that match.
        """
        if len(val1) != len(val2):
            return False

        result = 0

        if sys.version_info >= (3, 0, 0):
            # Bytes are numbers
            for x, y in zip(val1, val2):
                result |= x ^ y
        else:
            for x, y in zip(val1, val2):
                result |= ord(x) ^ ord(y)

        return result == 0
