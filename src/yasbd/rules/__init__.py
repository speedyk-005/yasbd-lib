import difflib
import warnings
from importlib import import_module
from pathlib import Path
from threading import Lock

from yasbd.exceptions import LangPackError, UnsupportedLanguageError
from yasbd.utils.logger import log_info
from yasbd.rules.base import Rules


def _validate_profile(profile: type, name: str) -> None:
    """Validate a Rules subclass.

    Checks that the profile inherits from ``Rules`` and does not override
    ``apply()``.
    """
    if not issubclass(profile, Rules):
        raise TypeError(
            f"Profile {profile.__name__!r} in module {name!r} does not inherit from Rules."
        )

    if profile.apply is not Rules.apply:
        raise TypeError(f"Profile {profile.__name__!r} must not override apply().")


def _resolve_lang_code(profile: type[Rules]) -> str:
    """Resolve and validate the registration language code for a Rules profile.

    Uses ``profile.LANG`` when defined and not ``None``; otherwise falls back to
    ``profile.__name__.removesuffix("Rules").lower()``.
    """
    explicit_lang = getattr(profile, "LANG", None)
    if explicit_lang is None:
        return profile.__name__.removesuffix("Rules").lower()

    if not isinstance(explicit_lang, str):
        raise TypeError(
            f"Profile {profile.__name__!r} LANG must be a non-empty str, "
            f"got {type(explicit_lang).__name__}."
        )

    if not explicit_lang.strip() or explicit_lang != explicit_lang.strip():
        raise TypeError(
            f"Profile {profile.__name__!r} LANG must be a non-empty string "
            "without leading or trailing whitespace."
        )

    return explicit_lang.lower()


def load_external_lang_packs(names: list[str], *, verbose: bool = False) -> dict:
    """Import and validate external language pack modules.

    Each module must expose a ``PROFILES`` list of ``Rules`` subclasses. Each
    profile may declare an optional class-level ``LANG`` attribute (a non-empty
    ``str`` without leading or trailing whitespace, normalized to lowercase).
    When ``LANG`` is omitted or ``None``, the language code falls back to
    ``profile.__name__.removesuffix("Rules").lower()``. Subclasses inherit
    ``LANG`` unless they override it or explicitly set ``LANG = None`` to
    restore class-name fallback.

    Caution:
        This function imports arbitrary Python modules by name. Only load lang
        packs from sources you trust — an untrusted module can execute
        arbitrary code at import time.

    Args:
        names: Module names resolvable from the Python path
            (e.g. ``["yasbd_indic", "yasbd_legal"]``).
        verbose: Enable verbose logging.

    Returns:
        Dict of ``{lang_code: (pack_name, Rules_class)}`` entries.

    Raises:
        LangPackError: If a language pack module cannot be imported, has no
            ``PROFILES`` list, or contains an invalid profile.
    """
    registry: dict = {}
    for name in names:
        try:
            mod = import_module(name)
        except ImportError:
            raise LangPackError(
                f"Language pack module {name!r} could not be imported. "
                "Make sure it is installed and on the Python path.\n"
                f"💡 Try: pip install {name}"
            ) from None

        profiles = getattr(mod, "PROFILES", None)
        if profiles is None:
            raise LangPackError(
                f"Language pack module {name!r} has no PROFILES list. "
                "Each language pack module must expose a PROFILES list of Rules subclasses."
            )

        for profile in profiles:
            try:
                _validate_profile(profile, name)
                lang_code = _resolve_lang_code(profile)
                if lang_code in registry:
                    prev_name, _ = registry[lang_code]
                    warnings.warn(
                        f"Language pack {name!r} overrides {prev_name!r}"
                        f" for lang {lang_code!r}",
                        stacklevel=2,
                    )
                registry[lang_code] = (name, profile)
                log_info(
                    verbose,
                    "Registered {} ({}) from {}",
                    lang_code,
                    profile.__name__,
                    name,
                )
            except (TypeError, RuntimeError) as e:
                raise LangPackError(
                    f"Validation failed for {profile.__name__!r} in module {name!r}.\n"
                    f"Details: {e!s}"
                ) from e

    return registry


def _discover_supported_languages() -> tuple[str, ...]:
    rules_dir = Path(__file__).parent
    langs = {
        f.stem
        for f in rules_dir.iterdir()
        if f.suffix == ".py" and f.stem not in ("_template", "base", "__init__")
    }
    return ("auto", *sorted(langs))


SUPPORTED_LANGUAGES: tuple[str, ...] = _discover_supported_languages()
"""Immutable tuple of ``auto`` followed by the sorted built-in language codes."""

_warning_lock = Lock()
_warned_about_get_supported_langs = False


def get_supported_langs() -> list[str]:
    """Return a new list of supported language codes for compatibility.

    Use ``yasbd.SUPPORTED_LANGUAGES`` for read-only access or
    ``list(yasbd.SUPPORTED_LANGUAGES)`` for a mutable copy. External language
    packs are registered separately for each detector.

    Returns:
        A fresh list with ``auto`` first, then the sorted built-in language codes.

    Warns:
        DeprecationWarning: On the first call. This function will be removed
            in a future major release.
    """
    global _warned_about_get_supported_langs  # noqa: PLW0603
    with _warning_lock:
        first_call = not _warned_about_get_supported_langs
        _warned_about_get_supported_langs = True
    if first_call:
        warnings.warn(
            "get_supported_langs() returns a list copy (since v1.1.0) "
            "and will be removed in a future major release. "
            "Use SUPPORTED_LANGUAGES for immutable access.",
            DeprecationWarning,
            stacklevel=2,
        )
    return list(SUPPORTED_LANGUAGES)


def load_rule(lang: str, *, ext_registry: dict, verbose: bool = False) -> Rules:
    """Import and instantiate the rule module for *lang*.

    Checks *ext_registry* first; falls back to the built-in rules directory.

    Args:
        lang: Language code (e.g. ``"en"``, ``"fr"``).
        ext_registry: Dict of ``{lang_code: (pack_name, Rules_class)}``
            entries to check before built-in rules.
        verbose: Enable verbose logging.

    Returns:
        The instantiated rule object.

    Raises:
        UnsupportedLanguageError: If no rule module exists for *lang*.
    """
    if profile_data := ext_registry.get(lang):
        name, cls = profile_data
        log_info(verbose, "{} ({}) is loaded successfully", lang, name)
        return cls()

    try:
        rule_module = import_module(f"yasbd.rules.{lang}")
    except ModuleNotFoundError as e:
        if lang not in str(e):
            raise
        msg = (
            f"{lang!r} doesn't fit any cutting profile I know.\n"
            f"Supported language codes:\n  {' · '.join(SUPPORTED_LANGUAGES)}"
        )
        if close := difflib.get_close_matches(lang, SUPPORTED_LANGUAGES, n=3, cutoff=0.5):
            msg += f"\n\n💭 Perhaps you meant {' or '.join(repr(c) for c in close)}?"
        raise UnsupportedLanguageError(msg) from None

    log_info(verbose, "{} (built-in) is loaded successfully", lang)
    return getattr(rule_module, f"{lang.capitalize()}Rules")()
