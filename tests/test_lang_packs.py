import sys
import types
import warnings

import pytest

from yasbd import BoundaryDetector, get_supported_langs, rules
from yasbd.exceptions import LangPackError
from yasbd.rules import load_external_lang_packs, load_rule
from yasbd.rules.base import Rules


def _make_fake_lang_pack(name: str, profiles: list | None = None) -> types.ModuleType:
    """Create a fake language pack module and inject it into sys.modules."""
    mod = types.ModuleType(name)
    if profiles is not None:
        mod.PROFILES = profiles
    sys.modules[name] = mod
    return mod


@pytest.fixture(autouse=True)
def _cleanup():
    """Clean up injected modules after each test."""
    yield
    for name in list(sys.modules):
        if name.startswith("_test_lang_pack_"):
            del sys.modules[name]


def test_supported_language_lists_are_independent(monkeypatch):
    monkeypatch.setattr(rules, "_warned_about_get_supported_langs", False)
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        codes = get_supported_langs()
        assert isinstance(codes, list)
        codes.remove("en")
        fresh = get_supported_langs()

    assert len(caught) == 1
    assert caught[0].category is DeprecationWarning
    assert "SUPPORTED_LANGUAGES" in str(caught[0].message)
    assert caught[0].filename == __file__
    assert "en" in fresh
    assert tuple(fresh) == rules.SUPPORTED_LANGUAGES


def test_supported_languages_are_immutable_and_shared():
    from yasbd import SUPPORTED_LANGUAGES
    from yasbd.utils.language_classifier import PREFERRED

    assert isinstance(SUPPORTED_LANGUAGES, tuple)
    assert SUPPORTED_LANGUAGES is rules.SUPPORTED_LANGUAGES
    assert PREFERRED is SUPPORTED_LANGUAGES
    assert SUPPORTED_LANGUAGES[0] == "auto"
    assert SUPPORTED_LANGUAGES[1:] == tuple(sorted(set(SUPPORTED_LANGUAGES[1:])))


def test_import_error():
    """Test that load_external_lang_packs raises error for an unresolvable module."""
    with pytest.raises(LangPackError, match="could not be imported"):
        load_external_lang_packs(["_test_lang_pack_nonexistent"])


def test_no_profiles():
    """Test that load_external_lang_packs raises error when a module has no PROFILES."""
    _make_fake_lang_pack("_test_lang_pack_noprofiles")
    with pytest.raises(LangPackError, match="has no PROFILES list"):
        load_external_lang_packs(["_test_lang_pack_noprofiles"])


def test_non_rules_profile():
    """Test that load_external_lang_packs rejects a non-Rules subclass in PROFILES."""

    class NotRules:
        def apply(self, text, _preserve_quote_and_paren):
            return [len(text)]

    _make_fake_lang_pack("_test_lang_pack_notrules", profiles=[NotRules])
    with pytest.raises(LangPackError, match="Validation failed for 'NotRules'"):
        load_external_lang_packs(["_test_lang_pack_notrules"])


def test_handshake_override_apply():
    """Test that load_external_lang_packs rejects a profile overriding apply()."""

    class WrongReturn(Rules):
        def apply(self, _text, _preserve_quote_and_paren):
            return "not a list"

    _make_fake_lang_pack("_test_lang_pack_wrong_return", profiles=[WrongReturn])
    with pytest.raises(LangPackError, match="must not override apply"):
        load_external_lang_packs(["_test_lang_pack_wrong_return"])


def test_register_and_load():
    """Test that load_external_lang_packs returns a registry and load_rule returns an instance."""

    class FakeRules(Rules):
        pass

    _make_fake_lang_pack("_test_lang_pack_load", profiles=[FakeRules])
    registry = load_external_lang_packs(["_test_lang_pack_load"])
    assert "fake" in registry, "Profile not registered"
    assert registry["fake"][1] is FakeRules, "Wrong class in registry"
    instance = load_rule("fake", ext_registry=registry)
    assert isinstance(instance, FakeRules), "load_rule returned wrong type"


def test_lang_pack_takes_precedence():
    """Test that a lang pack profile overrides a built-in language code."""

    class EnRules(Rules):
        pass

    _make_fake_lang_pack("_test_lang_pack_override", profiles=[EnRules])
    registry = load_external_lang_packs(["_test_lang_pack_override"])
    instance = load_rule("en", ext_registry=registry)
    assert isinstance(instance, EnRules), "Lang pack did not override built-in EnRules"


def test_returns_empty_dict_for_empty_input():
    """Test that load_external_lang_packs returns empty dict for empty input."""
    registry = load_external_lang_packs([])
    assert registry == {}


def test_boundary_detector_with_external_lang_packs():
    """Test that BoundaryDetector loads external packs via external_lang_packs param."""

    class FakeRules(Rules):
        pass

    _make_fake_lang_pack("_test_lang_pack_bd", profiles=[FakeRules])
    detector = BoundaryDetector(lang="fake", external_lang_packs=["_test_lang_pack_bd"])
    assert detector.lang == "fake"
    rule = detector._get_rule("fake")
    assert isinstance(rule, FakeRules), "BoundaryDetector did not load external pack"
