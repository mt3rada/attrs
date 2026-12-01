# SPDX-License-Identifier: MIT

"""
Tests for `attr._make._resolve_default_aliases`.
"""

from attr._make import _resolve_default_aliases

from .utils import simple_attr


def test_sets_default_alias_when_missing():
    """
    An attribute without an alias gets its default alias, with leading
    underscores stripped, and is marked as using the default.
    """
    a = simple_attr("_secret").evolve(alias=None, alias_is_default=False)

    _resolve_default_aliases([a])

    assert "secret" == a.alias
    assert a.alias_is_default is True


def test_keeps_explicit_alias():
    """
    An attribute that already has an alias is left untouched.
    """
    a = simple_attr("x").evolve(alias="custom", alias_is_default=False)

    _resolve_default_aliases([a])

    assert "custom" == a.alias
    assert a.alias_is_default is False


def test_resolves_every_attribute():
    """
    Every attribute in the sequence is handled, not just the first one.
    """
    attrs = [
        simple_attr(name).evolve(alias=None, alias_is_default=False)
        for name in ("a", "_b", "__c")
    ]

    _resolve_default_aliases(attrs)

    assert ["a", "b", "c"] == [a.alias for a in attrs]
