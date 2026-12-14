import sys
import types
import warnings

import pytest

from yasbd import BoundaryDetector, UnsupportedLanguageError, get_supported_langs, rules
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


def test_boundary_detector_external_languages_are_sorted_and_immutable():
    class ZzRules(Rules):
        LANG = "zz"

    class AaRules(Rules):
        LANG = "aa"

    _make_fake_lang_pack("_test_lang_pack_zz", profiles=[ZzRules])
    _make_fake_lang_pack("_test_lang_pack_aa", profiles=[AaRules])

    detector = BoundaryDetector(
        lang="en",
        external_lang_packs=["_test_lang_pack_zz", "_test_lang_pack_aa"],
    )

    assert detector.external_languages == ("aa", "zz")
    assert isinstance(detector.external_languages, tuple)
    with pytest.raises(AttributeError):
        detector.external_languages = ()
    assert BoundaryDetector(lang="en").external_languages == ()


def test_explicit_lang_registration_and_lookup():
    """Test that explicit LANG registers under LANG instead of class-derived name."""

    class EsperantoRules(Rules):
        LANG = "eo"

    _make_fake_lang_pack("_test_lang_pack_explicit", profiles=[EsperantoRules])
    registry = load_external_lang_packs(["_test_lang_pack_explicit"])

    assert "eo" in registry
    assert "esperanto" not in registry
    assert registry["eo"] == ("_test_lang_pack_explicit", EsperantoRules)

    detector = BoundaryDetector(lang="eo", external_lang_packs=["_test_lang_pack_explicit"])
    assert detector.lang == "eo"
    assert isinstance(detector._get_rule("eo"), EsperantoRules)
    assert list(detector.segment("Saluton. Kiel vi fartas?")) == [
        "Saluton.",
        "Kiel vi fartas?",
    ]

    with pytest.raises(UnsupportedLanguageError, match="esperanto"):
        BoundaryDetector(lang="esperanto", external_lang_packs=["_test_lang_pack_explicit"])


def test_explicit_lang_none_falls_back_to_class_name():
    """Test that LANG = None falls back to class-name derivation."""

    class NoneFallbackRules(Rules):
        LANG = None

    _make_fake_lang_pack("_test_lang_pack_none", profiles=[NoneFallbackRules])
    registry = load_external_lang_packs(["_test_lang_pack_none"])
    assert "nonefallback" in registry
    assert registry["nonefallback"][1] is NoneFallbackRules


@pytest.mark.parametrize(
    "raw_lang,expected_key",
    [
        ("EO", "eo"),
        ("Eo", "eo"),
        ("Pt-BR", "pt-br"),
    ],
)
def test_explicit_lang_case_normalization(raw_lang, expected_key):
    """Test that uppercase and mixed-case LANG values are normalized to lowercase."""

    class CaseRules(Rules):
        LANG = raw_lang

    pack_name = f"_test_lang_pack_case_{expected_key}"
    _make_fake_lang_pack(pack_name, profiles=[CaseRules])
    registry = load_external_lang_packs([pack_name])

    assert expected_key in registry
    assert registry[expected_key][1] is CaseRules

    detector = BoundaryDetector(lang=raw_lang, external_lang_packs=[pack_name])
    assert detector.lang == expected_key
    assert isinstance(detector._get_rule(expected_key), CaseRules)


@pytest.mark.parametrize(
    "invalid_lang",
    [
        pytest.param("", id="empty-str"),
        pytest.param("   ", id="spaces-only"),
        pytest.param("\t\n", id="tabs-newlines-only"),
        pytest.param(" eo", id="leading-space"),
        pytest.param("eo ", id="trailing-space"),
        pytest.param(" eo ", id="surrounding-space"),
        pytest.param(0, id="int-zero"),
        pytest.param(123, id="int-nonzero"),
        pytest.param(False, id="bool-false"),
        pytest.param(True, id="bool-true"),
        pytest.param(["eo"], id="list"),
        pytest.param(("eo",), id="tuple"),
        pytest.param({"eo"}, id="set"),
        pytest.param({}, id="dict"),
    ],
)
def test_invalid_explicit_lang_rejected(invalid_lang):
    """Test that invalid LANG values raise LangPackError via profile validation."""

    class BadLangRules(Rules):
        LANG = invalid_lang

    pack_name = "_test_lang_pack_invalid_lang"
    _make_fake_lang_pack(pack_name, profiles=[BadLangRules])

    with pytest.raises(LangPackError) as exc_info:
        load_external_lang_packs([pack_name])

    msg = str(exc_info.value)
    assert "BadLangRules" in msg
    assert pack_name in msg
    assert "LANG" in msg


def test_duplicate_explicit_lang_warns_and_uses_later_profile():
    """Test that duplicate explicit LANG codes emit a warning and retain the later profile."""

    class FirstAuxRules(Rules):
        LANG = "eo"

    class SecondAuxRules(Rules):
        LANG = "eo"

    _make_fake_lang_pack("_test_lang_pack_dup_1", profiles=[FirstAuxRules])
    _make_fake_lang_pack("_test_lang_pack_dup_2", profiles=[SecondAuxRules])

    with pytest.warns(UserWarning, match=r"overrides.*for lang 'eo'"):
        registry = load_external_lang_packs(["_test_lang_pack_dup_1", "_test_lang_pack_dup_2"])

    assert registry["eo"] == ("_test_lang_pack_dup_2", SecondAuxRules)


@pytest.mark.parametrize("explicit_first", [True, False])
def test_collision_between_explicit_and_derived_lang(explicit_first):
    """Test collisions between explicit LANG and class-derived code warn and keep later."""

    class EsperantoRules(Rules):
        LANG = "eo"

    class EoRules(Rules):
        pass

    if explicit_first:
        profiles = [EsperantoRules, EoRules]
        expected_cls = EoRules
    else:
        profiles = [EoRules, EsperantoRules]
        expected_cls = EsperantoRules

    _make_fake_lang_pack("_test_lang_pack_collision", profiles=profiles)

    with pytest.warns(UserWarning, match=r"overrides.*for lang 'eo'"):
        registry = load_external_lang_packs(["_test_lang_pack_collision"])

    assert registry["eo"] == ("_test_lang_pack_collision", expected_cls)


def test_explicit_lang_overrides_builtin():
    """Test that explicit LANG overrides a built-in language code."""

    class CustomEnglishRules(Rules):
        LANG = "en"

    _make_fake_lang_pack("_test_lang_pack_override_builtin", profiles=[CustomEnglishRules])
    detector = BoundaryDetector(
        lang="en", external_lang_packs=["_test_lang_pack_override_builtin"]
    )
    assert isinstance(detector._get_rule("en"), CustomEnglishRules)


def test_explicit_lang_inheritance_override_and_opt_out():
    """Test LANG inheritance, subclass override, and opt-out with LANG = None."""

    class BaseAuxRules(Rules):
        LANG = "eo"

    class InheritedAuxRules(BaseAuxRules):
        pass

    class OverriddenAuxRules(BaseAuxRules):
        LANG = "io"

    class OptOutAuxRules(BaseAuxRules):
        LANG = None

    _make_fake_lang_pack(
        "_test_lang_pack_inherit",
        profiles=[InheritedAuxRules, OverriddenAuxRules, OptOutAuxRules],
    )
    registry = load_external_lang_packs(["_test_lang_pack_inherit"])

    assert registry["eo"][1] is InheritedAuxRules
    assert registry["io"][1] is OverriddenAuxRules
    assert registry["optoutaux"][1] is OptOutAuxRules
