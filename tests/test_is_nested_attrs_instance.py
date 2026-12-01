# SPDX-License-Identifier: MIT

"""
Tests for `attr._funcs._is_nested_attrs_instance`.
"""

import pytest

import attr

from attr._funcs import _is_nested_attrs_instance


@attr.s
class C:
    x = attr.ib()


class Plain:
    pass


@pytest.mark.parametrize("value", [None, 1, 1.5, "s", b"b", True, int])
def test_atomic_values_are_not_nested(value):
    """
    Values of atomic types are never recursed into.
    """
    assert _is_nested_attrs_instance(value) is False


def test_plain_instance_is_not_nested():
    """
    Instances of classes without *attrs* attributes are not recursed into.
    """
    assert _is_nested_attrs_instance(Plain()) is False


def test_attrs_instance_is_nested():
    """
    Instances of *attrs* classes are recursed into.
    """
    assert _is_nested_attrs_instance(C(1)) is True


def test_attrs_class_itself_is_not_nested():
    """
    An *attrs* class object (as opposed to an instance) is not recursed into,
    because its own class is `type`.
    """
    assert _is_nested_attrs_instance(C) is False
