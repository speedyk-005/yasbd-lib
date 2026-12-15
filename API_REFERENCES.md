# Table of Contents

* [yasbd](#yasbd)
  * [register\_spacy\_component](#yasbd.register_spacy_component)
* [yasbd.\_vendor.radicli](#yasbd._vendor.radicli)
* [yasbd.\_vendor.radicli.cli](#yasbd._vendor.radicli.cli)
  * [Command](#yasbd._vendor.radicli.cli.Command)
    * [to\_static\_json](#yasbd._vendor.radicli.cli.Command.to_static_json)
    * [from\_static\_json](#yasbd._vendor.radicli.cli.Command.from_static_json)
    * [from\_function](#yasbd._vendor.radicli.cli.Command.from_function)
  * [Radicli](#yasbd._vendor.radicli.cli.Radicli)
    * [\_\_init\_\_](#yasbd._vendor.radicli.cli.Radicli.__init__)
    * [command](#yasbd._vendor.radicli.cli.Radicli.command)
    * [command\_with\_extra](#yasbd._vendor.radicli.cli.Radicli.command_with_extra)
    * [subcommand](#yasbd._vendor.radicli.cli.Radicli.subcommand)
    * [subcommand\_with\_extra](#yasbd._vendor.radicli.cli.Radicli.subcommand_with_extra)
    * [placeholder](#yasbd._vendor.radicli.cli.Radicli.placeholder)
    * [call](#yasbd._vendor.radicli.cli.Radicli.call)
    * [run](#yasbd._vendor.radicli.cli.Radicli.run)
    * [get\_parsers](#yasbd._vendor.radicli.cli.Radicli.get_parsers)
    * [parse](#yasbd._vendor.radicli.cli.Radicli.parse)
    * [format\_info](#yasbd._vendor.radicli.cli.Radicli.format_info)
    * [to\_static\_json](#yasbd._vendor.radicli.cli.Radicli.to_static_json)
    * [to\_static](#yasbd._vendor.radicli.cli.Radicli.to_static)
    * [document](#yasbd._vendor.radicli.cli.Radicli.document)
* [yasbd.\_vendor.radicli.document](#yasbd._vendor.radicli.document)
  * [document\_cli](#yasbd._vendor.radicli.document.document_cli)
* [yasbd.\_vendor.radicli.parser](#yasbd._vendor.radicli.parser)
  * [HelpFormatter](#yasbd._vendor.radicli.parser.HelpFormatter)
* [yasbd.\_vendor.radicli.static](#yasbd._vendor.radicli.static)
  * [StaticRadicli](#yasbd._vendor.radicli.static.StaticRadicli)
    * [run](#yasbd._vendor.radicli.static.StaticRadicli.run)
    * [load](#yasbd._vendor.radicli.static.StaticRadicli.load)
* [yasbd.\_vendor.radicli.util](#yasbd._vendor.radicli.util)
  * [SimpleFrozenDict](#yasbd._vendor.radicli.util.SimpleFrozenDict)
  * [Arg](#yasbd._vendor.radicli.util.Arg)
  * [ArgparseArg](#yasbd._vendor.radicli.util.ArgparseArg)
    * [to\_argparse](#yasbd._vendor.radicli.util.ArgparseArg.to_argparse)
    * [to\_static\_json](#yasbd._vendor.radicli.util.ArgparseArg.to_static_json)
    * [from\_static\_json](#yasbd._vendor.radicli.util.ArgparseArg.from_static_json)
  * [get\_arg](#yasbd._vendor.radicli.util.get_arg)
  * [find\_base\_type](#yasbd._vendor.radicli.util.find_base_type)
  * [stringify\_type](#yasbd._vendor.radicli.util.stringify_type)
  * [format\_type](#yasbd._vendor.radicli.util.format_type)
  * [expand\_error\_subclasses](#yasbd._vendor.radicli.util.expand_error_subclasses)
* [yasbd.boundary\_detector](#yasbd.boundary_detector)
  * [HookContext](#yasbd.boundary_detector.HookContext)
  * [BoundaryDetector](#yasbd.boundary_detector.BoundaryDetector)
    * [\_\_init\_\_](#yasbd.boundary_detector.BoundaryDetector.__init__)
    * [lang](#yasbd.boundary_detector.BoundaryDetector.lang)
    * [external\_languages](#yasbd.boundary_detector.BoundaryDetector.external_languages)
    * [detect](#yasbd.boundary_detector.BoundaryDetector.detect)
    * [segment](#yasbd.boundary_detector.BoundaryDetector.segment)
* [yasbd.cli](#yasbd.cli)
  * [segment](#yasbd.cli.segment)
  * [detect](#yasbd.cli.detect)
  * [clean](#yasbd.cli.clean)
  * [langs](#yasbd.cli.langs)
  * [main](#yasbd.cli.main)
* [yasbd.exceptions](#yasbd.exceptions)
  * [YasbdError](#yasbd.exceptions.YasbdError)
  * [UnsupportedLanguageError](#yasbd.exceptions.UnsupportedLanguageError)
  * [InvalidInputError](#yasbd.exceptions.InvalidInputError)
  * [LangPackError](#yasbd.exceptions.LangPackError)
  * [CleanStepError](#yasbd.exceptions.CleanStepError)
  * [HookError](#yasbd.exceptions.HookError)
* [yasbd.rules](#yasbd.rules)
  * [load\_external\_lang\_packs](#yasbd.rules.load_external_lang_packs)
  * [SUPPORTED\_LANGUAGES](#yasbd.rules.SUPPORTED_LANGUAGES)
  * [get\_supported\_langs](#yasbd.rules.get_supported_langs)
  * [load\_rule](#yasbd.rules.load_rule)
* [yasbd.rules.af](#yasbd.rules.af)
* [yasbd.rules.am](#yasbd.rules.am)
* [yasbd.rules.ar](#yasbd.rules.ar)
* [yasbd.rules.base](#yasbd.rules.base)
  * [CJK](#yasbd.rules.base.CJK)
  * [Rules](#yasbd.rules.base.Rules)
    * [\_\_init\_\_](#yasbd.rules.base.Rules.__init__)
    * [post\_process\_boundaries](#yasbd.rules.base.Rules.post_process_boundaries)
    * [apply](#yasbd.rules.base.Rules.apply)
* [yasbd.rules.bg](#yasbd.rules.bg)
* [yasbd.rules.bn](#yasbd.rules.bn)
* [yasbd.rules.cs](#yasbd.rules.cs)
* [yasbd.rules.da](#yasbd.rules.da)
* [yasbd.rules.de](#yasbd.rules.de)
* [yasbd.rules.el](#yasbd.rules.el)
* [yasbd.rules.en](#yasbd.rules.en)
* [yasbd.rules.es](#yasbd.rules.es)
* [yasbd.rules.fa](#yasbd.rules.fa)
* [yasbd.rules.fr](#yasbd.rules.fr)
* [yasbd.rules.hi](#yasbd.rules.hi)
* [yasbd.rules.ht](#yasbd.rules.ht)
* [yasbd.rules.hy](#yasbd.rules.hy)
* [yasbd.rules.id](#yasbd.rules.id)
* [yasbd.rules.it](#yasbd.rules.it)
* [yasbd.rules.ja](#yasbd.rules.ja)
* [yasbd.rules.kk](#yasbd.rules.kk)
* [yasbd.rules.ko](#yasbd.rules.ko)
* [yasbd.rules.lt](#yasbd.rules.lt)
* [yasbd.rules.ml](#yasbd.rules.ml)
* [yasbd.rules.mr](#yasbd.rules.mr)
* [yasbd.rules.my](#yasbd.rules.my)
* [yasbd.rules.nl](#yasbd.rules.nl)
* [yasbd.rules.pl](#yasbd.rules.pl)
* [yasbd.rules.pt](#yasbd.rules.pt)
* [yasbd.rules.ro](#yasbd.rules.ro)
* [yasbd.rules.ru](#yasbd.rules.ru)
* [yasbd.rules.sk](#yasbd.rules.sk)
* [yasbd.rules.sv](#yasbd.rules.sv)
* [yasbd.rules.sw](#yasbd.rules.sw)
* [yasbd.rules.th](#yasbd.rules.th)
* [yasbd.rules.tr](#yasbd.rules.tr)
* [yasbd.rules.uk](#yasbd.rules.uk)
* [yasbd.rules.ur](#yasbd.rules.ur)
* [yasbd.rules.vi](#yasbd.rules.vi)
* [yasbd.rules.zh](#yasbd.rules.zh)
* [yasbd.utils](#yasbd.utils)
* [yasbd.utils.cleaner](#yasbd.utils.cleaner)
  * [StreamCleaner](#yasbd.utils.cleaner.StreamCleaner)
    * [\_\_init\_\_](#yasbd.utils.cleaner.StreamCleaner.__init__)
* [yasbd.utils.input\_validator](#yasbd.utils.input_validator)
  * [validate\_inputs](#yasbd.utils.input_validator.validate_inputs)
* [yasbd.utils.lang\_code\_normalizer](#yasbd.utils.lang_code_normalizer)
  * [normalize\_lang](#yasbd.utils.lang_code_normalizer.normalize_lang)
* [yasbd.utils.language\_classifier](#yasbd.utils.language_classifier)
  * [classify\_language](#yasbd.utils.language_classifier.classify_language)
* [yasbd.utils.logger](#yasbd.utils.logger)
  * [log\_info](#yasbd.utils.logger.log_info)
* [yasbd.utils.paragraph\_stream](#yasbd.utils.paragraph_stream)
  * [ParagraphStream](#yasbd.utils.paragraph_stream.ParagraphStream)
    * [\_\_init\_\_](#yasbd.utils.paragraph_stream.ParagraphStream.__init__)
    * [\_\_next\_\_](#yasbd.utils.paragraph_stream.ParagraphStream.__next__)
    * [close](#yasbd.utils.paragraph_stream.ParagraphStream.close)
* [yasbd.utils.pysbd\_adapter](#yasbd.utils.pysbd_adapter)
  * [TextSpan](#yasbd.utils.pysbd_adapter.TextSpan)
  * [Segmenter](#yasbd.utils.pysbd_adapter.Segmenter)
    * [\_\_init\_\_](#yasbd.utils.pysbd_adapter.Segmenter.__init__)
    * [sentences\_with\_char\_spans](#yasbd.utils.pysbd_adapter.Segmenter.sentences_with_char_spans)
    * [segment](#yasbd.utils.pysbd_adapter.Segmenter.segment)
* [yasbd.utils.spacy\_component](#yasbd.utils.spacy_component)
  * [YasbdComponent](#yasbd.utils.spacy_component.YasbdComponent)
    * [\_\_call\_\_](#yasbd.utils.spacy_component.YasbdComponent.__call__)
  * [create\_yasbd](#yasbd.utils.spacy_component.create_yasbd)
* [yasbd.utils.trie](#yasbd.utils.trie)
  * [build\_optimized\_pattern](#yasbd.utils.trie.build_optimized_pattern)

<a id="yasbd"></a>

# yasbd

<a id="yasbd.register_spacy_component"></a>

#### register\_spacy\_component

```python
def register_spacy_component()
```

Register the yasbd spaCy pipeline component on demand.

Call this to add the ``yasbd`` component factory to spaCy's registry.
Requires spaCy v3+ to be installed.

Examples
--------
>>> import spacy
>>> from yasbd import register_spacy_component
>>> register_spacy_component()
>>> nlp = spacy.blank("en")
>>> nlp.add_pipe("yasbd", first=True, config={"lang": "en"})

<a id="yasbd._vendor.radicli"></a>

# yasbd.\_vendor.radicli

<a id="yasbd._vendor.radicli.cli"></a>

# yasbd.\_vendor.radicli.cli

<a id="yasbd._vendor.radicli.cli.Command"></a>

## Command Objects

```python
@dataclass
class Command()
```

<a id="yasbd._vendor.radicli.cli.Command.to_static_json"></a>

#### to\_static\_json

```python
def to_static_json() -> StaticCommand
```

Convert the command to a JSON-serializable dict.

<a id="yasbd._vendor.radicli.cli.Command.from_static_json"></a>

#### from\_static\_json

```python
@classmethod
def from_static_json(
    cls, data: StaticCommand, converters: ConvertersType = SimpleFrozenDict()
) -> "Command"
```

Initialize the static command from a JSON-serializable dict.

<a id="yasbd._vendor.radicli.cli.Command.from_function"></a>

#### from\_function

```python
@classmethod
def from_function(
    cls,
    name: str,
    args: dict[str, Arg],
    func: Callable,
    *,
    parent: Optional[str] = None,
    allow_extra: bool = False,
    extra_key: str = DEFAULT_EXTRA_KEY,
    converters: ConvertersType = SimpleFrozenDict()
) -> "Command"
```

Create a command from a function and its argument annotations.

<a id="yasbd._vendor.radicli.cli.Radicli"></a>

## Radicli Objects

```python
class Radicli()
```

<a id="yasbd._vendor.radicli.cli.Radicli.__init__"></a>

#### \_\_init\_\_

```python
def __init__(*,
             prog: Optional[str] = None,
             help: str = "",
             version: Optional[str] = None,
             converters: ConvertersType = SimpleFrozenDict(),
             errors: Optional[ErrorHandlersType] = None,
             extra_key: str = DEFAULT_EXTRA_KEY,
             fill_defaults: bool = True) -> None
```

Initialize the CLI and create the registry.

<a id="yasbd._vendor.radicli.cli.Radicli.command"></a>

#### command

```python
def command(_name: str, **args: Arg) -> Callable[[_CallableT], _CallableT]
```

The decorator used to wrap command functions.

<a id="yasbd._vendor.radicli.cli.Radicli.command_with_extra"></a>

#### command\_with\_extra

```python
def command_with_extra(_name: str,
                       **args: Arg) -> Callable[[_CallableT], _CallableT]
```

The decorator used to wrap command functions. Supports additional
arguments passed in as the keyword arg self.extra_key as a list.

<a id="yasbd._vendor.radicli.cli.Radicli.subcommand"></a>

#### subcommand

```python
def subcommand(_parent: str, _name: str,
               **args: Arg) -> Callable[[_CallableT], _CallableT]
```

The decorator used to wrap subcommand functions.

<a id="yasbd._vendor.radicli.cli.Radicli.subcommand_with_extra"></a>

#### subcommand\_with\_extra

```python
def subcommand_with_extra(_parent: str, _name: str,
                          **args: Arg) -> Callable[[_CallableT], _CallableT]
```

The decorator used to wrap subcommand functions. Supports additional
arguments passed in as the keyword arg self.extra_key as a list.

<a id="yasbd._vendor.radicli.cli.Radicli.placeholder"></a>

#### placeholder

```python
def placeholder(name: str, *, description: Optional[str] = None) -> None
```

Add empty parent command placeholder with help for subcommands.

<a id="yasbd._vendor.radicli.cli.Radicli.call"></a>

#### call

```python
def call(command: Command, args: Optional[list[str]] = None) -> None
```

Call a single command.

<a id="yasbd._vendor.radicli.cli.Radicli.run"></a>

#### run

```python
def run(args: Optional[list[str]] = None) -> None
```

Run the CLI. Should typically be used in the __main__.py nested under a
`if __name__ == "__main__":` block.

<a id="yasbd._vendor.radicli.cli.Radicli.get_parsers"></a>

#### get\_parsers

```python
def get_parsers(
    command: Command, subcommands: dict[str, Command] = SimpleFrozenDict()
) -> tuple[ArgumentParser, dict[str, tuple[ArgumentParser, Command]]]
```

Get parser for a given command.

<a id="yasbd._vendor.radicli.cli.Radicli.parse"></a>

#### parse

```python
def parse(args: list[str],
          command: Command,
          subcommands: dict[str, Command] = SimpleFrozenDict(),
          *,
          allow_partial: bool = False) -> dict[str, Any]
```

Parse a list of arguments. Can also be used for testing.

<a id="yasbd._vendor.radicli.cli.Radicli.format_info"></a>

#### format\_info

```python
def format_info() -> str
```

Nicely format the available command overview and add subcommands.

<a id="yasbd._vendor.radicli.cli.Radicli.to_static_json"></a>

#### to\_static\_json

```python
def to_static_json() -> StaticData
```

Convert the CLI to a JSON-serializable dict.

<a id="yasbd._vendor.radicli.cli.Radicli.to_static"></a>

#### to\_static

```python
def to_static(file_path: str | Path) -> Path
```

Generate a static representation of the CLI for StaticRadicli.

<a id="yasbd._vendor.radicli.cli.Radicli.document"></a>

#### document

```python
def document(
    title: Optional[str] = None,
    description: Optional[str] = None,
    comment: Optional[str] = DEFAULT_DOCS_COMNENT,
    path_root: Path = Path.cwd()
) -> str
```

Generate Markdown-formatted documentation for a CLI.

<a id="yasbd._vendor.radicli.document"></a>

# yasbd.\_vendor.radicli.document

<a id="yasbd._vendor.radicli.document.document_cli"></a>

#### document\_cli

```python
def document_cli(cli: "Radicli",
                 title: str | None = None,
                 description: str | None = None,
                 comment: str | None = DEFAULT_DOCS_COMNENT,
                 path_root: Path | None = None) -> str
```

Generate Markdown-formatted documentation for a CLI.

<a id="yasbd._vendor.radicli.parser"></a>

# yasbd.\_vendor.radicli.parser

<a id="yasbd._vendor.radicli.parser.HelpFormatter"></a>

## HelpFormatter Objects

```python
class HelpFormatter(argparse.HelpFormatter)
```

Custom help formatter that truncates text and adds defaults.

<a id="yasbd._vendor.radicli.static"></a>

# yasbd.\_vendor.radicli.static

<a id="yasbd._vendor.radicli.static.StaticRadicli"></a>

## StaticRadicli Objects

```python
class StaticRadicli(Radicli)
```

<a id="yasbd._vendor.radicli.static.StaticRadicli.run"></a>

#### run

```python
def run(args: list[str] | None = None) -> None
```

Run the static CLI. Should usually happen before importing and running
the live CLI so the static CLI can show help or raise errors and
exit, without requiring importing the live CLI.

<a id="yasbd._vendor.radicli.static.StaticRadicli.load"></a>

#### load

```python
@classmethod
def load(
    cls,
    file_path: str | Path,
    debug: bool = False,
    disable: bool = False,
    converters: ConvertersType = SimpleFrozenDict()
) -> "StaticRadicli"
```

Load the static CLI from a file path created with Radicli.to_static.

<a id="yasbd._vendor.radicli.util"></a>

# yasbd.\_vendor.radicli.util

<a id="yasbd._vendor.radicli.util.SimpleFrozenDict"></a>

## SimpleFrozenDict Objects

```python
class SimpleFrozenDict(dict)
```

Simplified implementation of a frozen dict, mainly used as default
function or method argument (for arguments that should default to empty
dictionary).

<a id="yasbd._vendor.radicli.util.Arg"></a>

## Arg Objects

```python
@dataclass
class Arg()
```

Field for defining the CLI argument in the decorator.

<a id="yasbd._vendor.radicli.util.ArgparseArg"></a>

## ArgparseArg Objects

```python
@dataclass
class ArgparseArg()
```

Internal argument dataclass defining values passed to argparse.

<a id="yasbd._vendor.radicli.util.ArgparseArg.to_argparse"></a>

#### to\_argparse

```python
def to_argparse() -> tuple[list[str], dict[str, Any]]
```

Helper method to generate args and kwargs for Parser.add_argument.

<a id="yasbd._vendor.radicli.util.ArgparseArg.to_static_json"></a>

#### to\_static\_json

```python
def to_static_json() -> StaticArg
```

Convert the argument to a JSON-serializable dict.

<a id="yasbd._vendor.radicli.util.ArgparseArg.from_static_json"></a>

#### from\_static\_json

```python
@classmethod
def from_static_json(
    cls, data: StaticArg, converters: ConvertersType = SimpleFrozenDict()
) -> "ArgparseArg"
```

Initialize the static argument from a JSON-serializable dict.

<a id="yasbd._vendor.radicli.util.get_arg"></a>

#### get\_arg

```python
def get_arg(param: str,
            orig_arg: Arg,
            param_type: Any,
            *,
            orig_type: ArgTypeType | str = None,
            default: Any | None = DEFAULT_PLACEHOLDER,
            get_converter: Callable[[type], ConverterType | None]
            | None = None,
            has_converter: bool = False,
            skip_resolve: bool = False) -> ArgparseArg
```

Generate an argument to add to argparse and interpret types if possible.

<a id="yasbd._vendor.radicli.util.find_base_type"></a>

#### find\_base\_type

```python
def find_base_type(
        args: Iterable[Any],
        default_type: Callable[[str], Any] = str) -> Callable[[str], Any]
```

Check a list of types for the next available basic type, e.g. str.

<a id="yasbd._vendor.radicli.util.stringify_type"></a>

#### stringify\_type

```python
def stringify_type(arg_type: Any) -> str | None
```

Get a pretty-printed string for a type.

<a id="yasbd._vendor.radicli.util.format_type"></a>

#### format\_type

```python
def format_type(arg_type: Any) -> str | None
```

Get a pretty-printed string for a type.

<a id="yasbd._vendor.radicli.util.expand_error_subclasses"></a>

#### expand\_error\_subclasses

```python
def expand_error_subclasses(
    errors: dict[type[Exception], ErrorHandlerType]
) -> dict[type[Exception], ErrorHandlerType]
```

Map subclasses of errors to their parent's handler.

<a id="yasbd.boundary_detector"></a>

# yasbd.boundary\_detector

<a id="yasbd.boundary_detector.HookContext"></a>

## HookContext Objects

```python
class HookContext(TypedDict)
```

Per-paragraph context passed to a post-processing hook.

Keys:
    text: The paragraph text being segmented.
    lang: ISO language code of the active rule set.
    boundaries: Paragraph-relative boundary offsets. Mutate this list
        in place to add or remove sentence boundaries; reassigning
        ``ctx["boundaries"]`` to a new list also works, though it is
        not recommended.
    paragraph_index: Zero-based index of the paragraph in the stream.

<a id="yasbd.boundary_detector.BoundaryDetector"></a>

## BoundaryDetector Objects

```python
class BoundaryDetector()
```

<a id="yasbd.boundary_detector.BoundaryDetector.__init__"></a>

#### \_\_init\_\_

```python
def __init__(lang: str | None = None,
             *,
             external_lang_packs: list[str] | None = None,
             preserve_quote_and_paren: bool = True,
             hook: Callable[[HookContext], None] | None = None,
             verbose: bool = False)
```

Initialize the boundary detector.

**Arguments**:

- `lang` - Two chars ISO language code (e.g., 'en', 'fr', ...).
  Use 'auto' for automatic language detection via py3langid.
  Explicit is faster and more reliable; use auto if you don't
  mind a slight decrease in both.
- `external_lang_packs` - Optional list of external language pack module
  names to load (e.g. ``["yasbd_legal"]``). Each pack is validated
  and stored in a private registry that only this detector uses.
- `preserve_quote_and_paren` - Do not split on terminators inside
  quoted or parenthesised text.
- `hook` - Optional per-paragraph post-processing callback. Receives
  a dict with ``text``, ``lang``, ``boundaries`` and
  ``paragraph_index`` keys; mutate ``boundaries`` in place to
  add or remove sentence boundaries. Reassigning
  ``ctx["boundaries"]`` to a new list also works, though
  in-place mutation is recommended.
- `verbose` - Enable verbose logging.

<a id="yasbd.boundary_detector.BoundaryDetector.lang"></a>

#### lang

```python
@property
def lang() -> str
```

ISO language code of the active rule set.

<a id="yasbd.boundary_detector.BoundaryDetector.external_languages"></a>

#### external\_languages

```python
@property
def external_languages() -> tuple[str, ...]
```

Language codes registered by this detector's external language packs.

<a id="yasbd.boundary_detector.BoundaryDetector.detect"></a>

#### detect

```python
def detect(source: str | TextIOBase | StreamCleanerStub,
           *,
           relative: bool = False) -> Generator[int, None, None]
```

Detect sentence boundaries in the source text.

**Arguments**:

- `source` - Plain text string, an open text stream (e.g., ``StringIO``),
  or a ``StreamCleaner`` instance.
- `relative` - If ``False`` (default), yields absolute character
  offsets from the beginning of the entire stream. If ``True``,
  offsets reset at each paragraph break, yielding indices relative
  to the start of the current paragraph.
  

**Notes**:

  When ``relative=True``, a ``ParagraphEOF`` sentinel is yielded
  between distinct paragraphs to signal the boundary of the local
  coordinate system. Import via: ``from yasbd import ParagraphEOF``.
  

**Yields**:

  Integer boundary offsets or ``ParagraphEOF`` sentinels.

<a id="yasbd.boundary_detector.BoundaryDetector.segment"></a>

#### segment

```python
def segment(source: str | TextIOBase | StreamCleanerStub,
            *,
            preserve_whitespace: bool = False) -> Generator[str, None, None]
```

Split text into sentences.

**Arguments**:

- `source` - Plain text string or ``TextIOBase`` stream
  (e.g., ``StringIO``, opened file).
- `preserve_whitespace` - If ``False`` (default), strip leading and
  trailing whitespace from each sentence.
  

**Yields**:

  Individual sentences as strings.

<a id="yasbd.cli"></a>

# yasbd.cli

<a id="yasbd.cli.segment"></a>

#### segment

```python
@cli.command(
    "segment",
    text=Arg(help="Text to split. Use --file to read from a file instead."),
    file=Arg("--file", "-f", help="Read input from a text file."),
    destination=Arg("--destination", "-d", help="Write output to a file."),
    lang=Arg("--lang", "-l", help="Language code (e.g., 'en', 'fr', 'de')."),
    from_pack=Arg("--from-pack",
                  help="Load external language pack (repeatable)."),
    preserve_whitespace=Arg("--preserve-whitespace",
                            "-w",
                            help="Preserve original whitespace in output."),
    verbose=Arg("--verbose", "-v", help="Enable verbose logging."),
)
def segment(text: Optional[str] = None,
            file: Optional[str] = None,
            destination: Optional[str] = None,
            lang: Optional[str] = None,
            from_pack: Optional[list[str]] = None,
            preserve_whitespace: bool = False,
            verbose: bool = False)
```

Split text into sentences.

Reads from a positional string, --file, or stdin pipe.
Writes enumerated sentences to stdout or JSONL to --destination.

<a id="yasbd.cli.detect"></a>

#### detect

```python
@cli.command(
    "detect",
    text=Arg(
        help=
        "Text to detect boundaries in. Use --file to read from a file instead."
    ),
    file=Arg("--file", "-f", help="Read input from a text file."),
    destination=Arg("--destination",
                    "-d",
                    help="Write boundary offsets to a file."),
    lang=Arg("--lang", "-l", help="Language code (e.g., 'en', 'fr', 'de')."),
    from_pack=Arg("--from-pack",
                  help="Load external language pack (repeatable)."),
    relative=Arg("--relative", "-r", help="Yield paragraph-relative offsets."),
    verbose=Arg("--verbose", "-v", help="Enable verbose logging."),
)
def detect(text: Optional[str] = None,
           file: Optional[str] = None,
           destination: Optional[str] = None,
           lang: Optional[str] = None,
           from_pack: Optional[list[str]] = None,
           relative: bool = False,
           verbose: bool = False)
```

Detect sentence boundary offsets (character positions).

Reads from a positional string, --file, or stdin pipe.
Writes boundary offsets to stdout or JSONL to --destination.
Use --relative for per-paragraph offsets (ParagraphEOF marks gaps).

<a id="yasbd.cli.clean"></a>

#### clean

```python
@cli.command(
    "clean",
    text=Arg(help="Text to clean. Use --file to read from a file instead."),
    file=Arg("--file", "-f", help="Read input from a text file."),
    destination=Arg("--destination",
                    "-d",
                    help="Write cleaned text to a file."),
    steps_to_skip=Arg("--steps-to-skip",
                      "--skip",
                      help="Comma-separated cleaning steps to skip."),
    extra_step=Arg(
        "--extra-step",
        "-e",
        help=
        "External shell command to run as an extra cleaning step (repeatable).",
    ),
    verbose=Arg("--verbose", "-v", help="Enable verbose logging."),
)
def clean(text: Optional[str] = None,
          file: Optional[str] = None,
          destination: Optional[str] = None,
          steps_to_skip: Optional[str] = None,
          extra_step: Optional[list[str]] = None,
          verbose: bool = False)
```

Clean and normalize noisy text paragraphs.

Applies mojibake fixes, OCR cleanup, HTML tag stripping,
slash normalization, and whitespace normalization.
Use --skip to omit specific steps (comma-separated).
Use --extra-step to run external shell commands as extra cleaning steps.

<a id="yasbd.cli.langs"></a>

#### langs

```python
@cli.command("langs")
def langs()
```

List supported language codes.

<a id="yasbd.cli.main"></a>

#### main

```python
def main()
```

CLI entry point. Handles --version, --help, and dispatches to radicli.

<a id="yasbd.exceptions"></a>

# yasbd.exceptions

<a id="yasbd.exceptions.YasbdError"></a>

## YasbdError Objects

```python
class YasbdError(Exception)
```

Base exception for all yasbd errors.

<a id="yasbd.exceptions.UnsupportedLanguageError"></a>

## UnsupportedLanguageError Objects

```python
class UnsupportedLanguageError(YasbdError, ValueError)
```

Raised when an unsupported language code is provided.

<a id="yasbd.exceptions.InvalidInputError"></a>

## InvalidInputError Objects

```python
class InvalidInputError(YasbdError, TypeError)
```

Raised when invalid input(s) are encountered.

<a id="yasbd.exceptions.LangPackError"></a>

## LangPackError Objects

```python
class LangPackError(YasbdError)
```

Raised when a language pack module fails validation or handshake.

<a id="yasbd.exceptions.CleanStepError"></a>

## CleanStepError Objects

```python
class CleanStepError(YasbdError, TypeError)
```

Raised when a StreamCleaner extra step fails (non-callable or non-str return).

<a id="yasbd.exceptions.HookError"></a>

## HookError Objects

```python
class HookError(YasbdError, RuntimeError)
```

Raised when a post-processing hook fails or leaves invalid boundaries.

<a id="yasbd.rules"></a>

# yasbd.rules

<a id="yasbd.rules.load_external_lang_packs"></a>

#### load\_external\_lang\_packs

```python
def load_external_lang_packs(names: list[str],
                             *,
                             verbose: bool = False) -> dict
```

Import and validate external language pack modules.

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

**Arguments**:

- `names` - Module names resolvable from the Python path
  (e.g. ``["yasbd_indic", "yasbd_legal"]``).
- `verbose` - Enable verbose logging.
  

**Returns**:

  Dict of ``{lang_code: (pack_name, Rules_class)}`` entries.
  

**Raises**:

- `LangPackError` - If a language pack module cannot be imported, has no
  ``PROFILES`` list, or contains an invalid profile.

<a id="yasbd.rules.SUPPORTED_LANGUAGES"></a>

#### SUPPORTED\_LANGUAGES

Immutable tuple of ``auto`` followed by the sorted built-in language codes.

<a id="yasbd.rules.get_supported_langs"></a>

#### get\_supported\_langs

```python
def get_supported_langs() -> list[str]
```

Return a new list of supported language codes for compatibility.

Use ``yasbd.SUPPORTED_LANGUAGES`` for read-only access or
``list(yasbd.SUPPORTED_LANGUAGES)`` for a mutable copy. External language
packs are registered separately for each detector.

**Returns**:

  A fresh list with ``auto`` first, then the sorted built-in language codes.
  

**Warns**:

- `DeprecationWarning` - On the first call. This function will be removed
  in a future major release.

<a id="yasbd.rules.load_rule"></a>

#### load\_rule

```python
def load_rule(lang: str,
              *,
              ext_registry: dict,
              verbose: bool = False) -> Rules
```

Import and instantiate the rule module for *lang*.

Checks *ext_registry* first; falls back to the built-in rules directory.

**Arguments**:

- `lang` - Language code (e.g. ``"en"``, ``"fr"``).
- `ext_registry` - Dict of ``{lang_code: (pack_name, Rules_class)}``
  entries to check before built-in rules.
- `verbose` - Enable verbose logging.
  

**Returns**:

  The instantiated rule object.
  

**Raises**:

- `UnsupportedLanguageError` - If no rule module exists for *lang*.

<a id="yasbd.rules.af"></a>

# yasbd.rules.af

<a id="yasbd.rules.am"></a>

# yasbd.rules.am

<a id="yasbd.rules.ar"></a>

# yasbd.rules.ar

<a id="yasbd.rules.base"></a>

# yasbd.rules.base

<a id="yasbd.rules.base.CJK"></a>

## CJK Objects

```python
class CJK()
```

Mixin for CJK languages sharing full-width geopolitical abbreviation patterns.

<a id="yasbd.rules.base.Rules"></a>

## Rules Objects

```python
class Rules()
```

<a id="yasbd.rules.base.Rules.__init__"></a>

#### \_\_init\_\_

```python
def __init__()
```

Initialize rule instance with lazy-compiled regex patterns.

Patterns are compiled once per class and cached via ``_REGEX_CACHED``.
Subclasses can override data constants (abbreviation sets, terminators, etc.)
and the classmethod ``_compile_regex_dynamically`` will pick them up.

<a id="yasbd.rules.base.Rules.post_process_boundaries"></a>

#### post\_process\_boundaries

```python
def post_process_boundaries(sentence_boundaries: set[int], text: str) -> None
```

Hook for language-specific boundary filtering.

Override in subclasses to remove false-positive boundaries that
the regex passes cannot catch. Mutate ``sentence_boundaries`` in
place; do not touch any other engine state.

<a id="yasbd.rules.base.Rules.apply"></a>

#### apply

```python
def apply(text: str, preserve_quote_and_paren: bool) -> list[int]
```

Detect sentence boundaries in *text*.

Two-pass algorithm:
1. Collect boundary candidates from punctuation positions.
2. Remove false alarms (mid-sentence abbreviations, ellipsis,
quote/paren spans, list markers).

**Arguments**:

- `text` - A string to find sentence boundaries in.
- `preserve_quote_and_paren` - If ``True``, suppress boundaries
  inside quote and parenthesis spans.
  

**Returns**:

  Sorted list of character offsets at which sentences end.

<a id="yasbd.rules.bg"></a>

# yasbd.rules.bg

<a id="yasbd.rules.bn"></a>

# yasbd.rules.bn

<a id="yasbd.rules.cs"></a>

# yasbd.rules.cs

<a id="yasbd.rules.da"></a>

# yasbd.rules.da

<a id="yasbd.rules.de"></a>

# yasbd.rules.de

<a id="yasbd.rules.el"></a>

# yasbd.rules.el

<a id="yasbd.rules.en"></a>

# yasbd.rules.en

<a id="yasbd.rules.es"></a>

# yasbd.rules.es

<a id="yasbd.rules.fa"></a>

# yasbd.rules.fa

<a id="yasbd.rules.fr"></a>

# yasbd.rules.fr

<a id="yasbd.rules.hi"></a>

# yasbd.rules.hi

<a id="yasbd.rules.ht"></a>

# yasbd.rules.ht

<a id="yasbd.rules.hy"></a>

# yasbd.rules.hy

<a id="yasbd.rules.id"></a>

# yasbd.rules.id

<a id="yasbd.rules.it"></a>

# yasbd.rules.it

<a id="yasbd.rules.ja"></a>

# yasbd.rules.ja

<a id="yasbd.rules.kk"></a>

# yasbd.rules.kk

<a id="yasbd.rules.ko"></a>

# yasbd.rules.ko

<a id="yasbd.rules.lt"></a>

# yasbd.rules.lt

<a id="yasbd.rules.ml"></a>

# yasbd.rules.ml

<a id="yasbd.rules.mr"></a>

# yasbd.rules.mr

<a id="yasbd.rules.my"></a>

# yasbd.rules.my

<a id="yasbd.rules.nl"></a>

# yasbd.rules.nl

<a id="yasbd.rules.pl"></a>

# yasbd.rules.pl

<a id="yasbd.rules.pt"></a>

# yasbd.rules.pt

<a id="yasbd.rules.ro"></a>

# yasbd.rules.ro

<a id="yasbd.rules.ru"></a>

# yasbd.rules.ru

<a id="yasbd.rules.sk"></a>

# yasbd.rules.sk

<a id="yasbd.rules.sv"></a>

# yasbd.rules.sv

<a id="yasbd.rules.sw"></a>

# yasbd.rules.sw

<a id="yasbd.rules.th"></a>

# yasbd.rules.th

<a id="yasbd.rules.tr"></a>

# yasbd.rules.tr

<a id="yasbd.rules.uk"></a>

# yasbd.rules.uk

<a id="yasbd.rules.ur"></a>

# yasbd.rules.ur

<a id="yasbd.rules.vi"></a>

# yasbd.rules.vi

<a id="yasbd.rules.zh"></a>

# yasbd.rules.zh

<a id="yasbd.utils"></a>

# yasbd.utils

<a id="yasbd.utils.cleaner"></a>

# yasbd.utils.cleaner

<a id="yasbd.utils.cleaner.StreamCleaner"></a>

## StreamCleaner Objects

```python
class StreamCleaner(StreamCleanerStub)
```

Normalize line endings, clean noisy text by applying mojibake/HTML fixes,
and various regex cleanup rules across paragraphs.

**Examples**:

  >>> list(StreamCleaner("x < 5 and y > 3"))
  ['x < 5 and y > 3']
  >>> list(StreamCleaner("Hello <b>world</b>. How are you?"))
  ['Hello <b>world</b>. How are you?']
  >>> list(StreamCleaner("<script>alert('xss')</script>clean text"))
  ['clean text']
  >>> list(StreamCleaner("<b>Hello</b> world", steps_to_skip=["unwrap_htmls"]))
  ['<b>Hello</b> world']
  >>> list(StreamCleaner("W\nO\nR\nD"))
  ['W O R D']
  >>> list(StreamCleaner("I am a good\nman"))
  ['I am a good man']
  >>> list(StreamCleaner("An hyphe-\nnated sentence"))
  ['An hyphenated sentence']
  >>> list(StreamCleaner("state-of-the-\nart"))
  ['state-of-the-art']
  >>> list(StreamCleaner(""))
  []
  >>> StreamCleaner("Hello world", steps_to_skip=["nothing"])
  Traceback (most recent call last):
  ...
- `yasbd.exceptions.InvalidInputError` - 🧩 Oops! Unknown step(s): 'nothing'...
  >>> list(StreamCleaner("Hello™ world", extra_steps=[lambda t: t.replace("™", "")]))
  ['Hello world']
  >>> list(StreamCleaner("hello", extra_steps=[lambda t: 1/0]))
  Traceback (most recent call last):
  ...
- `yasbd.exceptions.CleanStepError` - extra step '<lambda>' raised an error.
- `Details` - division by zero

<a id="yasbd.utils.cleaner.StreamCleaner.__init__"></a>

#### \_\_init\_\_

```python
def __init__(source: str | TextIOBase,
             steps_to_skip: Collection[str] | None = None,
             extra_steps: Collection[Callable[[str], str]] | None = None,
             *,
             verbose: bool = False) -> None
```

Implements the iterator protocol. Yields cleaned paragraph strings.

**Arguments**:

- `source` - Plain text string or open text stream (e.g., ``StringIO``).
- `steps_to_skip` - A collection of steps to ignore. All steps will run if not provided.
  choices are:
  - normalize_newlines
  - fix_mojibake
  - fix_ocr_text
  - unwrap_htmls
  - normalize_spaces
- `extra_steps` - Optional user-defined cleaning functions, run after built-in steps.
  Each function must accept and return ``str``.
- `verbose` - Enable verbose logging.

<a id="yasbd.utils.input_validator"></a>

# yasbd.utils.input\_validator

<a id="yasbd.utils.input_validator.validate_inputs"></a>

#### validate\_inputs

```python
def validate_inputs(items: list[tuple[object, tuple[type, ...]]]) -> None
```

Shallow runtime type check over ``(value, allowed types)`` pairs.

Each pair is checked with :func:`isinstance`; all mismatches are
collected and raised together as one :class:`InvalidInputError`.
Unlike beartype, this never inspects generics or nested structure —
only the top-level type.

**Example**:

  >>> validate_inputs([("text", (str,)), ([1, 2], (list, tuple))])
  >>> validate_inputs([(42, (str,))])
  Traceback (most recent call last):
  ...
- `yasbd.exceptions.InvalidInputError` - ...

<a id="yasbd.utils.lang_code_normalizer"></a>

# yasbd.utils.lang\_code\_normalizer

<a id="yasbd.utils.lang_code_normalizer.normalize_lang"></a>

#### normalize\_lang

```python
def normalize_lang(lang_code: str) -> str
```

Normalize a language tag to an ISO-639-1 language code.

The helper is explicit and opt-in. It does not alter the core
``BoundaryDetector`` language handling.

**Examples**:

  
  >>> normalize_lang("EN")
  'en'
  >>> normalize_lang("en-US")
  'en'
  >>> normalize_lang("en-Latn")
  'en'
  >>> normalize_lang("pt-BR")
  'pt'
  >>> normalize_lang("")
  ''
  >>> normalize_lang("   ")
  ''
  >>> normalize_lang("not-a-language-code")  # doctest: +ELLIPSIS
  Traceback (most recent call last):
  ...
- `yasbd.exceptions.InvalidInputError` - ...
  >>> normalize_lang("akk")  # doctest: +ELLIPSIS
  Traceback (most recent call last):
  ...
- `yasbd.exceptions.InvalidInputError` - ...
  

**Arguments**:

- `lang_code` - A language code or tag, such as ``"EN"``, ``"en-US"``,
  or ``"en-Latn"``.
  

**Returns**:

  A two-letter ISO-639-1 language code, or an empty string if empty input.
  

**Raises**:

- `ImportError` - If the optional ``langcodes`` dependency is missing.
- `InvalidInputError` - If the tag cannot be parsed or does not resolve to a
  two-letter ISO-639-1 language code.

<a id="yasbd.utils.language_classifier"></a>

# yasbd.utils.language\_classifier

<a id="yasbd.utils.language_classifier.classify_language"></a>

#### classify\_language

```python
@lru_cache(maxsize=12)
def classify_language(text: str) -> tuple[str, float]
```

Classify text with a preference for expected languages.

This function avoids the explicit ``py3langid.LanguageIdentifier`` initialization
and its associated cold-start cost by relying on this convenience API.

The algorithm works as follows:
1. Obtain the ranked language predictions.
2. Look for preferred languages within the top ``TOP_K`` results.
3. Only consider preferred languages whose score is within
``MAX_GAP`` of the top prediction.
4. If no suitable preferred language is found, fall back to all
ranked candidates.
5. Compute a normalized confidence score using a softmax over the
selected candidates.

**Arguments**:

- `text` - The text to classify.
  

**Returns**:

  A tuple containing:
  - The predicted ISO 639-1 language code.
  - A confidence score between 0.0 and 1.0.
  

**Examples**:

  >>> language, confidence = classify_language("kiyès ?")
  >>> language
  'ht'
  >>> 0.0 <= confidence <= 1.0
  True
  

**Raises**:

- `ImportError` - If ``py3langid`` is not installed.
- `ValueError` - If the detector returns no language scores.

<a id="yasbd.utils.logger"></a>

# yasbd.utils.logger

<a id="yasbd.utils.logger.log_info"></a>

#### log\_info

```python
def log_info(verbose: bool, message: str, *args, **kwargs) -> None
```

Log an info message if verbose is enabled.

This is a convenience function that only logs when verbose mode is enabled,
avoiding unnecessary log output in production.

**Arguments**:

- `verbose` - If True, logs the message; if False, does nothing.
- `*args` - Positional arguments passed to logger.info().
- `**kwargs` - Keyword arguments passed to logger.info().
  

**Example**:

  >>> log_info(True, "hello {}", "world")  # doctest: +ELLIPSIS
  ...-... - hello world
  
  >>> log_info(False, "This will not be logged")

<a id="yasbd.utils.paragraph_stream"></a>

# yasbd.utils.paragraph\_stream

<a id="yasbd.utils.paragraph_stream.ParagraphStream"></a>

## ParagraphStream Objects

```python
class ParagraphStream()
```

An iterator that groups lines of text into paragraph blocks.

This class implements Python's Iterator Protocol (__iter__ and __next__),
retaining state across calls and yielding reconstructed paragraph blocks.

**Examples**:

  >>> streamer = ParagraphStream('Hello\n\nWorld', skip_empty_lines=False)
  >>> list(streamer)
  ['Hello\n\n', 'World']
  
  >>> streamer = ParagraphStream('Hello\n\nWorld', skip_empty_lines=True)
  >>> list(streamer)
  ['Hello\n', 'World']

<a id="yasbd.utils.paragraph_stream.ParagraphStream.__init__"></a>

#### \_\_init\_\_

```python
def __init__(source: str | TextIOBase | StreamCleanerStub,
             *,
             skip_empty_lines: bool = False) -> None
```

Initialize ParagraphStream.

**Arguments**:

- `source` - Input text as a string, ``TextIOBase`` stream, or ``StreamCleaner``.
- `skip_empty_lines` - If True, blank separator lines are omitted from paragraph blocks.

<a id="yasbd.utils.paragraph_stream.ParagraphStream.__next__"></a>

#### \_\_next\_\_

```python
def __next__() -> str
```

Advance the stream and return the next paragraph.

Yields paragraphs reconstructed as strings, preserving original line endings.

**Returns**:

  The next complete paragraph string.
  

**Raises**:

- `StopIteration` - When there are no more paragraphs to return.

<a id="yasbd.utils.paragraph_stream.ParagraphStream.close"></a>

#### close

```python
def close() -> None
```

Close the underlying source stream if applicable.

<a id="yasbd.utils.pysbd_adapter"></a>

# yasbd.utils.pysbd\_adapter

<a id="yasbd.utils.pysbd_adapter.TextSpan"></a>

## TextSpan Objects

```python
class TextSpan()
```

A sentence with its character-offset span in the original text.

**Arguments**:

- `sent` - Sentence text.
- `start` - Start character offset of a sentence in original text.
- `end` - End character offset of a sentence in original text.

<a id="yasbd.utils.pysbd_adapter.Segmenter"></a>

## Segmenter Objects

```python
class Segmenter()
```

<a id="yasbd.utils.pysbd_adapter.Segmenter.__init__"></a>

#### \_\_init\_\_

```python
def __init__(language: str = "en",
             clean: bool = False,
             doc_type: str | None = None,
             char_span: bool = False)
```

Initializes the Segmenter.

**Arguments**:

- `language` - Two-character ISO 639-1 language code. Defaults to "en".
- `clean` - Whether to clean the original text. Defaults to False.
- `doc_type` - Normal text or OCRed text (e.g. "pdf"). Defaults to None.
- `char_span` - Whether to return character offset spans. Defaults to False.

<a id="yasbd.utils.pysbd_adapter.Segmenter.sentences_with_char_spans"></a>

#### sentences\_with\_char\_spans

```python
def sentences_with_char_spans(sentences: list[str]) -> list[TextSpan]
```

Map sentences to their char offsets using cumulative lengths.

Pysbd compatibility method

<a id="yasbd.utils.pysbd_adapter.Segmenter.segment"></a>

#### segment

```python
def segment(text: str) -> list[str | TextSpan]
```

Segments *text* into sentences.

**Arguments**:

- `text` - Raw text to be segmented into sentences.
  

**Returns**:

  A list of sentences (strings) by default, or a list of TextSpan
  objects if ``char_span`` was set to ``True``.

<a id="yasbd.utils.spacy_component"></a>

# yasbd.utils.spacy\_component

<a id="yasbd.utils.spacy_component.YasbdComponent"></a>

## YasbdComponent Objects

```python
class YasbdComponent()
```

A pipeline component for spaCy.

<a id="yasbd.utils.spacy_component.YasbdComponent.__call__"></a>

#### \_\_call\_\_

```python
def __call__(doc: Doc) -> Doc
```

Assign sentence sent_ends using yasbd.

<a id="yasbd.utils.spacy_component.create_yasbd"></a>

#### create\_yasbd

```python
@Language.factory(
    "yasbd",
    default_config={
        "lang": None,
        "preserve_quote_and_paren": True,
        "verbose": False,
    },
)
def create_yasbd(nlp: Language, name: str, lang: str | None,
                 preserve_quote_and_paren: bool, verbose: bool)
```

Create a spaCy component powered by yasbd.

<a id="yasbd.utils.trie"></a>

# yasbd.utils.trie

<a id="yasbd.utils.trie.build_optimized_pattern"></a>

#### build\_optimized\_pattern

```python
def build_optimized_pattern(
        options: set[str] | list[str] | tuple[str, ...]) -> str
```

Build an optimised and escaped regex alternation pattern.

Returns a never-match pattern if no valid options exist.
Ref: https://stackoverflow.com/questions/1723182/a-regex-that-will-never-be-matched-by-anything?

