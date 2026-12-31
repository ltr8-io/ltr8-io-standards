# The project model

What ltr8-iregex and ltr8-unicode-identifier have in common. A rule stated here is stated, in
nearly the same words, in both hubs' `CLAUDE.md`. Where the two differ, `inconsistencies.md` says
how.

## The shape

A project is one library in several languages that must behave alike. It is made of:

- **A hub**, a repository of its own that no port owns. It holds the project's issues, its
  conformance suite, its versions and the account across the ports. It holds no implementation.
- **A port a language**, each its own repository with its own build, tests, history, `CLAUDE.md`
  and release steps. A port's repository takes no issues.
- **Its pages on the website**, https://ltr8.io, which another agent builds from the hub and the
  ports' READMEs.

## On the development machine

Since 2026-12-18 the clones are sorted by kind, under one directory:

| Directory | What it holds |
|---|---|
| `hubs/` | Each project's hub, `hubs/<hub>` |
| `java/`, `typescript/`, `python/`, `go/`, `rust/` | Each language's ports, `<language>/<hub>-<language>` |
| `ltr8-io-standards/` | This repository |
| `ltr8-io/` | The website |
| `github/` | The organisation's `.github` repository |

Until then all repositories of a project were sibling directories, and what the hubs and the ports
hold was written for that. None of it has been changed. What it comes to:

- **A port reads its hub from GitHub**, at the commit it pins, and its tests pass with no hub on
  the machine. A fetch script that takes the commit from a sibling `../<hub>` where one holds it
  finds none, and fetches from GitHub: the Java ports' but ltr8-unicode-identifier's and
  ltr8-http-structuredfields', every Python port's, and the TypeScript, Go and Rust of
  ltr8-iregex. The Java of ltr8-http-structuredfields, made after the move, takes the commit from
  `../../hubs/<hub>` where that holds it.
- **So a port reads a hub's commit once it is pushed.** Before that, `LTR8_HUB_<NAME>` names the
  hub's checkout to the reader of a Python, Go or Rust port, but ltr8-iregex's, and of a TypeScript
  port, but ltr8-iregex's and ltr8-unicode-identifier's. The Rust of ltr8-unicode-units reads
  `LTR8_HUB_UNITS` instead (`tests/hub/main.rs`, `scripts/test-planted.sh`), and the Rust of
  ltr8-iregex reads `LTR8_IREGEX_SUITE`, which names a hub's `conformance/cases`
  (`tests/conformance/suite.rs`). In the Go of ltr8-unicode-identifier, `normalization_test.go`
  reads `NormalizationTest.txt` at `../../unicode/<version>/` from the directory
  `LTR8_HUB_UNICODE_IDENTIFIER` names. `scripts/fetch-references.sh` puts it there beside the hub
  it fetches, and the hub does not hold it, so those tests fail where the variable names a clone of
  the hub. No Java port's reader takes a variable.
- **A hub's script that runs the ports looks beside the hub**, and finds none: ltr8-iregex's
  harness, and ltr8-unicode-identifier's drivers and `scripts/check-ucd.sh`. A variable names each
  port's place (`hub-setup.md`, Conformance: two designs).
- **The website's `scripts/sync-readme.mjs` looks beside the website**, or in the one directory
  `LTR8_REPOS` names, which is one language's.
- **The hubs' and the ports' instructions name the sibling directories.** Every hub's `CLAUDE.md`
  but ltr8-http-structuredfields' names its ports `../<hub>-<language>`, and every port's
  `CLAUDE.md` but that project's Java names its hub `../<hub>`. ltr8-http-structuredfields' hub
  and its Java, made after the move, name each other `../../<language>/<hub>-<language>` and
  `../../hubs/<hub>`, and the hub's `/port-work` skill names no sibling.
  ltr8-iregex's `/port-work` skill names `../ltr8-iregex/CLAUDE.md`, and its `/conformance` skill
  `../ltr8-iregex-<language>`. The `/port-work` skill of eight hubs, all but ltr8-iregex's,
  ltr8-unicode-identifier's and ltr8-http-structuredfields', calls the hub "the sibling directory
  `<hub>`", and ltr8-unicode-units' `/conformance` skill names "the sibling checkout of this hub".
  Eight Java READMEs, all but ltr8-datetime's, ltr8-unicode-identifier's and
  ltr8-http-structuredfields', say the suite is copied "from a clone of the hub
  beside this repository, `../<hub>`", and the website publishes them. A brief gives a worker or
  an assessor the absolute directory of the port and of the hub.
- **The ports of one language are still siblings of each other**, and nothing on disk depends on
  it: no `go.mod` has a `replace`, no `Cargo.toml` a `path` dependency on another port, no
  `package.json` a `file:` dependency, and no Gradle build an `includeBuild`.
- **`LTR8_HUBS` names the directory of hubs, and has two readers.** `conformance/tools/sync.py`
  here reads it, and `../hubs` where it is not set. The tests of eight TypeScript ports, all but
  ltr8-iregex's and ltr8-unicode-identifier's, read `$LTR8_HUBS/<hub>` where it is set, in place
  of the pinned `.references/hubs/<hub>` (`test/hub/suite.ts`). They then read the clone's working
  tree at whatever commit it is, and their counts, asserted at the pinned commit, can fail. So it
  is set for the one command that needs it, and not exported.

## Names

`<project>` is the family name without `ltr8-`: `iregex`, `unicode-identifier`.

| Thing | Pattern | iregex | unicode-identifier |
|---|---|---|---|
| Hub repository | `ltr8-io/ltr8-<project>` | `ltr8-io/ltr8-iregex` | `ltr8-io/ltr8-unicode-identifier` |
| Port repository | `ltr8-io/ltr8-<project>-<language>` | `ltr8-iregex-java` | `ltr8-unicode-identifier-java` |
| Language suffix | `java`, `typescript`, `python` | all three | `java`, `typescript` |
| Maven coordinates | `io.ltr8:ltr8-<project>` | `io.ltr8:ltr8-iregex` | `io.ltr8:ltr8-unicode-identifier` |
| Java module and package | `io.ltr8.<project>`, a hyphen becoming a dot | `io.ltr8.iregex` | `io.ltr8.unicode.identifier` |
| Gradle `rootProject.name` | `ltr8-<project>` | `ltr8-iregex` | `ltr8-unicode-identifier` |
| npm package | `@ltr8/<project>` | `@ltr8/iregex` | `@ltr8/unicode-identifier` |
| PyPI project | `ltr8-<project>` | `ltr8-iregex` | none yet |
| Python import | `ltr8.<project>`, `ltr8` a namespace package | `ltr8.iregex` | none yet |
| Website | `ltr8.io/<project>`, `ltr8.io/<project>/<language>` | `/iregex/java` | `/unicode-identifier/java` |
| Licence | Apache-2.0 | | |
| Copyright line | `Copyright (c) 2026, Litterat Pty Ltd.` | | |

## What every library is

Both projects hold these, each in its own words:

- **It depends on nothing outside the ltr8 family.** Both depend on nothing but their platform,
  with no runtime dependency in any port. The owner's rule is wider: a library may depend at
  runtime on another ltr8 library, as ltr8-internet needs ltr8-unicode-identifier for IDNA2008,
  and on nothing else. The exceptions are in this repository's `CLAUDE.md`.
- **It answers as its host does.** Unicode data comes from the runtime (the JDK, the JavaScript
  engine, the Python interpreter), so choosing a runtime chooses the Unicode version. A table is
  carried only for what the host does not answer.
- **It refuses rather than guesses**, and never delegates to a laxer platform facility (the
  iregex ports never call the host's regular expressions to match).
- **A parser refuses with a typed syntax exception**, which carries a stable reason code and an
  index, and nothing returns null. It is ltr8-uuid's convention (its hub's `docs/answers.md`),
  which the owner has adopted for every library. A check that answers a boolean, with no
  exception and no message to discard, may be needed beside it: ltr8-io/ltr8-uuid#3 proposes one
  for a caller that only asks whether text is valid.
- **The value is the host's built-in type, where there is one**, preferably an immutable one, and
  the port defines no new type beside it: the Java port of ltr8-uuid answers with
  `java.util.UUID` and adds a class of static members, `Uuids`. Where the host has none, as
  JavaScript has no UUID type, or its type cannot hold the standard's value exactly, as
  `java.net.URI` implements RFC 2396 and not RFC 3986, the port defines its own. Where the host's
  type holds the value but not all that the library makes of it, as the JDK's `OffsetDateTime`
  holds no mark that a time's local offset is not known, the port may answer with the host's type
  and lose the rest, so long as the hub's `docs/differences.md` states what is lost and how a
  caller keeps it. The family chooses how the standard is read; the host chooses whether its type
  can hold all of it (the owner, 2026-12-16). The ports agree in their answers, not in their types.
- **It knows nothing of TSON.** Each was written inside a TSON implementation and moved out with
  its history; an imported commit carries an `Imported-from:` trailer. That holds for sources,
  tests and API documentation. A port's README links back to TSON in its Origin section, which
  the owner wants in every library.
- **Oldest supported runtime**: Java 21, Node 24 (and current browsers), Python 3.11.

## Where a refusal points

A refusal's index is where the text goes wrong, counted from the start of the caller's own text,
or of a write of a value from the start of the text the write would have made, and the ports give
the same index for the same text. It is one of two places:

- **Where the grammar gives an exact position, that position**: the first character the grammar
  does not admit, or the end of the text where more was wanted. ltr8-number refuses `1.x` at 2,
  the `x`, and `1.` at 2, its end. A bound on a run the grammar reads is refused at the first
  character past it (Options).
- **Where the fault is of a whole part of the text, and of no one character, the part's start.**
  ltr8-datetime refuses `1900-02-29` for `DAY` at 8, the day's first digit, since 1900 has no 29
  February. ltr8-number refuses a value an `int64` cannot hold for its limit `RANGE` at the
  number's first character, and ltr8-unicode-identifier refuses more than 30 marks in a row at the
  run's first mark.

The second is the owner's preference, of 2026-12-22: "do parsers reject at start or end for things
that are rejected. I think the preference should be at the start where the exact position is not
specific." The owner said it of a denominator of zeros under `allow_leading_zeros`, which
ltr8-io/ltr8-number#71 proposes: `1/00` is refused at 2, the denominator's first zero, and not at
4, where the run of zeros ends. That is where `1/0` is refused today with no switch set. The
quotation is the owner's; the rule above is this session's statement of it in general terms.

What counts as a whole part in a library is its hub's to say, in its `docs/surface.md` and its
cases: a field, a label, a component, a run, or the whole text.

A refusal that names no position stays without one, and the preference gives it none: a
constraint, which names its option and no index; a limit with no index, as ltr8-number's
`exponent`; and a reason its hub states with no index, as ltr8-bytes' `LENGTH` and
ltr8-internet's `NAME_TOO_LONG`. Each carries no index, as No place, below, says.

**From where an index counts.** One rule holds in every library and every port, in the sentence
ltr8-io/ltr8-io-standards#112 gives it: "The index counts from the start of the text, not from
`from`, and a negative index means the reason names no place." The owner, of that sentence, on
2026-12-30: "that seems right." And of the plan in that issue, which is the manager's, the same
day: "go ahead." The quotations are the owner's; the rule below is the manager's statement of it,
and the case format states it for the suites (`case-format.md`, Indexes and lengths).

- **A read.** The index is into the caller's own text, counted from its start, whatever range of
  it was read (A format, The reads).
- **No place.** A reason that names no place carries no index: -1 where the port's index is an
  integer that cannot be absent, as in the Java and the Go, and an absent index otherwise,
  `undefined` in the TypeScript and `None` in the Python and the Rust. A caller passes it through
  unchanged and reads no character by it.
- **A write of a text** is refused as the read of that text, with the read's index.
- **A write of a value**, where it is refused for a reason a read gives, is refused as the read of
  the text the write would have made: the same reason and the same index, into that text, which a
  caller's write refusal is handed. No case compares a write's index, so each port's own tests
  hold it.
- **A writer's reason**, for a value the form cannot spell, is stated by a case with no index. A
  port's refusal for one carries an index only where its hub's README says what it names, into the
  value the write was given, and no index otherwise: ltr8-http's `QUOTED_CHARACTER` names the
  value's first character that no quoted string can hold (`case-format.md`, Indexes and
  lengths).
- **A caller's refusal handed a range.** The index a caller's refusal is handed counts from the
  start of the text it is handed with. Where a write of a range hands it the range's text, as
  ltr8-http's of a media type does, the index is into that text; the library's own refusal, which
  carries the caller's whole sequence, counts from that sequence's start.

## Options

A parser's options are named, and refuse, by one rule in every library. The owner accepted it on
2026-12-22, from this session's recommendation: "I accept the allow_ vs refuse_ naming. I also
agree they become syntax refusals." The quotation is the owner's. The rest of this section is the
recommendation's, in this session's words, and so is the reading that "they" are the options that
change what the grammar reads, the five renamed since among them. The rule of a bound on a run the
grammar reads is by a further ruling of the same day (The kind of refusal).

- **A boolean option is off when unset, and off is the standard's reading**, as the library reads
  the standard.
- **`allow_x` admits something the standard refuses, and `refuse_x` refuses something the standard
  admits.**
- **A choice between readings is a named value, not a boolean.** The default is one of its values.
- **A bound or a set keeps the name of what it holds**: `min_length`, `max_length`, `min_port`,
  `schemes`, `types`. So does a bound on a run the grammar reads, as `max_integer_digits`,
  proposed in ltr8-io/ltr8-number#72.
- **A host spells the name in its own case.** ltr8-number's `allow_leading_point` is
  `allowLeadingPoint` in the Java and the TypeScript, `AllowLeadingPoint` in the Go, and
  `allow_leading_point` in the Python and the Rust.

| Kind | Where unset | Example | Its refusal |
|---|---|---|---|
| `allow_x` | off: the standard's grammar | ltr8-number's `allow_leading_point`, which admits `.5` | syntax, where it is off |
| `refuse_x` | off: the standard's reading | ltr8-number's `refuse_overflow`, which refuses a float that rounds to an infinity | a constraint named for it, since it judges the value read |
| A reading | its default value | ltr8-datetime's `z_reading`, `rfc9557` by default or `rfc3339`; the encoding of ltr8-bytes, a `BytesEncoding` | none of its own: `z_reading` refuses no text |
| A bound on a run the grammar reads | none | ltr8-number's `max_integer_digits`, `max_decimal_integer_digits` and `max_fraction_digits`, proposed in ltr8-io/ltr8-number#72 | syntax, with a reason and an index at the first character past the bound |
| A bound on what was read | none, or a default | `max_length`; ltr8-internet's `min_port` and `max_port`; ltr8-number's `min` and `max` | a constraint named for it |
| A set | everything admitted | ltr8-internet's `schemes`; ltr8-http's `types` and `suffixes` | a constraint named for it |

**Why off is the standard.** A caller's configuration then shows only where it departs from the
standard, and an option left out is never a departure. A host's plain boolean serves, since its
zero value is off. A switch that is on where unset does not: the Go declares it a `*bool`, nil
where unset, as ltr8-internet's `AllowRelative` is ("True where unset"), and the Rust holds it as
an `Option<bool>` in the parser and its builder.

**The kind of refusal.** An option that changes which characters the grammar reads gives a syntax
refusal, with a reason and an index, in either direction: `allow_x` where it is off, and `refuse_x`
where it is on. Under such an option the text is not of the format the caller asked for. An option
that judges the value once it is read gives a constraint named for the option, as `refuse_overflow`
does. A set gives a constraint. A limit is what no option moves (`limits.md`).

A bound is of either kind, by what it bounds. A bound on a run the grammar reads, a count of the
characters or digits of a part of the text, decides how far the grammar reads. It gives a syntax
refusal, with a reason and an index at the first character past the bound, as an option that
changes what the grammar reads does. A bound that judges what was read gives a constraint named for
it: the whole text's length, `min_length` and `max_length` (`length-limits.md`), and a bound on the
value, as ltr8-number's `min` and `max` and ltr8-internet's `min_port` are.

The owner ruled on such a bound on 2026-12-22, answering points 2 and 3 of ltr8-io/ltr8-number#72.
Point 2 asked whether such a bound is refused as syntax, with a reason and an index, or as a
constraint; point 3, whether its reason is ltr8-number's `CHARACTER` or a new one. The owner: "2.
agree syntax. 3. agree character." The paragraph above is this session's wording of point 2. Point
3 is ltr8-number's own ruling, for its own bounds: the three proposed in that issue refuse with its
`CHARACTER`, and no new reason. Another library names the reason for such a bound as its hub
settles. Point 9 of the same issue, also agreed, is the other side: the writer proposed there
refuses a value past its `max_integer_digits` as a constraint of that name, with its figure and no
index, since a write has no text to index. The formats as built refuse it otherwise: with the
read's reason, `CHARACTER` (`case-format.md`, What ltr8-number's move settles), and, by the rule of
a refusal's index (Where a refusal points), the read's index into the text the write would have
made.

**The five names that broke it.** Five options of ltr8-internet and ltr8-http were released at
1.0.0 on where unset, under `allow_`, and refused as a constraint of their own name. Each is
corrected on the `main` of every port of its library, and in no release: renamed `refuse_`, off
where unset, and refusing with a syntax reason and an index (ltr8-io/ltr8-internet#80 and
ltr8-io/ltr8-http#56, each labelled `awaiting release`), to be released in 1.1.0 of each library
(Versions). The reasons and indexes are their hubs' `conformance/cases/README.md`.

| Library | Released name | Corrected name, on every port's `main` | Where it is `true`, it refuses | With |
|---|---|---|---|---|
| ltr8-internet | `allow_idn`, of a host name and of a host and port | `refuse_idn` | a name holding an A-label or a U-label | `INTERNATIONALIZED_LABEL` of a host name, and `HOST` of a host and port, at the label's start |
| ltr8-internet | `allow_relative`, of a URI and an IRI reference | `refuse_relative` | a reference with no scheme | `MISSING_SCHEME`, at 0 |
| ltr8-internet | `allow_fragment`, of a URI and an IRI reference | `refuse_fragment` | a reference with a fragment, an empty one among them | `FRAGMENT`, at the first `#` |
| ltr8-internet | `allow_no_port`, of a host and port | `refuse_no_port` | a text with no `:` after the host, or nothing after the `:` | `MISSING_PORT`, at the text's length |
| ltr8-http | `allow_parameters`, of a media type | `refuse_parameters` | a media type with a parameter | `PARAMETER`, at the parameter's first character |

The other booleans released already hold the rule: ltr8-number's five switches of its grammar and
`allow_integral_decimals`, its `refuse_overflow`, and ltr8-internet's `allow_dot_atom_domain` and
`allow_internationalized`.

**A new option** is named and refuses by this rule. Its hub's suite has cases with the option set
and with it unset, and the hub's README states its default. A caller sees it, so it is a minor
version, released in every port together (Versions).

## A format

A library's central object is a format: one object for one type, made from the type's options,
that reads a text to a value and writes a value as text under the same options. It takes the
place of the parser. The owner set the aim in December 2026: "The aim is to provide the read path
and write path on the same class created from a builder pattern." The owner's words on the design,
those quoted here among them, are recorded with what was asked in ltr8-io/ltr8-number-java#31.
The rules below are the family's, for every port. The Java's names are given as its
spelling of them, and are not the rule (Naming).

**What is so on 2026-12-30.** Every port of ltr8-uuid, ltr8-bytes, ltr8-jsonpointer, ltr8-http,
ltr8-internet, ltr8-unicode-identifier, ltr8-datetime and ltr8-number has formats on its `main`, not
released: the Java's since 2026-12-27, and the TypeScript's, the Python's, the Go's and the Rust's
since 2026-12-28 and 2026-12-29 (`CLAUDE.md`). Each hub's `docs/surface.md` gives each port's names.
The suites' rule for a write under options is ruled in ltr8-io/ltr8-io-standards#102 and is version
3 of the case format, to which every hub's suite is written. The suite's reader of each of the eight
Java ports reads it. So the section states what a port is to build, and its examples are the Java's.

### The format and its builder

- **One format a type, immutable**, made by a builder from the options. It holds no state of a
  read, keeps nothing of what it read, and is as safe to share between threads as the refusals it
  was built with. It is not generic in what a read answers.
- **The format of no option** is a constant, `STANDARD` in the Java: by the rule of Options, the
  standard's reading, and the library's own refusals. ltr8-jsonpointer has a second, `FRAGMENT`,
  the format of its fragment form, and ltr8-uuid two, `COMPACT` and `BRACED` (A form, below).
- **The builder takes the options and the two refusals** (Refusals), and nothing else. A value
  function is never on it: it is given at the read. The owner: "So providing a Value lambda at the
  read makes sense."
- **A bad option is refused when the format is built**, and never at a read: a figure out of its
  range, an empty set, two options that together admit nothing. The Java throws an
  `IllegalArgumentException` from `build()`.
- **An accessor answers each option as it holds in the format.** Where the option has a default,
  it answers the value in force: a boolean, a named value, and a length bound, `maxLength` the
  bound in force and `minLength` 0 where none was given. Where an unset option restricts nothing,
  a set or a bound on the value, it answers an absent value, and never an empty set or a zero
  standing for unset. So a format built again from its accessors, with the same refusals, reads
  and writes as the first does. There is no accessor of a refusal.
- **A figure is a 64-bit integer**: a length, a count of digits, every bound a refusal is handed.
  An index is the host's index type.

The options keep the names and the kinds of Options: `allow_x` and `refuse_x`, off when unset, a
named value for a choice between readings, and a bound or a set named for what it holds. An option
that changes what the grammar reads gives a syntax refusal, one that judges the value read a
constraint named for it. A write's spelling is not an option, but where a write of a value needs a
choice to be made: then the choice is an option with a default, so that the plain write of a value
needs no argument beside it (ltr8-datetime's `zero_offset`, whether a time at an offset of zero is
written as a known or an unknown offset).

**A form** is a named value that picks which text of one value a format reads and writes:
ltr8-jsonpointer's `form`, `TEXT` or `FRAGMENT`, RFC 6901's string and its URI fragment, and
ltr8-uuid's, `HYPHENATED`, `COMPACT` or `BRACED` (ltr8-io/ltr8-uuid#62). Unset, it is the standard's
first text: RFC 6901's string, and RFC 9562's 36 characters. A format reads its own form alone and
writes it alone, so a text written is of the form read. A text that is not of the form is refused as
syntax, with a reason and an index, as any text the grammar does not read; ltr8-uuid widened its
`SEPARATOR` to the braces and added no reason. Where a port has a constant of the format of no
option, each other form has one beside it. The suite states each form as a format of its own. This
paragraph is the manager's reading of what the two libraries do.

### The reads

A format reads a whole text, a range `[from, to)` of one, and, where the format reads octets, a
range of an array of octets read as ASCII or UTF-8. Of each:

| Read | Answers | Java |
|---|---|---|
| To a host type, one read for each type the library answers | the host's value, a primitive unboxed | `readUuid`, `readLocalDate`, `readLong` |
| Through a value function given at the read, where the value has parts | what the function makes of the parts | `readValue(text, value)`, with a `UuidValue<T>` and its like |
| Of the text as given | the text, judged by every option as the read to the host type judges it | `readString` |
| Quiet, beside each read | the read's answer, or absent where it would refuse | `tryReadUuid`, `tryReadValue`, `tryReadString`: an `Optional`, `OptionalInt`, `OptionalLong` or `OptionalDouble` |
| The check | true exactly where the read would answer | `isValid` |

The owner: "every \*Format should have a way to read a String." And of the quiet read and the
check: "the last things to likely keep is tryParse and isValid."

- **The reads of one format agree on a text**: `readString`, the read through a value function,
  each quiet read and the check read a text exactly where the read to the format's own type does,
  and refuse it for the same reason at the same index. A read to a narrower host type also refuses
  a value that type cannot hold, as a limit (ltr8-number's `readByte` of `300`).
- **A value function is called once, after the whole text is judged**, and never for a text
  refused; ltr8-jsonpointer's is a fold, called once a token (Where the libraries differ). Nothing
  returns null: a function that answers null is a fault of the caller's, raised as the host raises
  a null, and never taken for a refusal. Every read through one, a quiet read among them, throws
  straight after the function answers: in the Java a `NullPointerException` whose message is "the
  value function answered null", and in the TypeScript and the Python a `TypeError`. The Go and the
  Rust tell a value from a refusal by their own types. So an empty quiet read always means a
  refusal. A fold is held on its last value. The manager wrote the rule on 2026-12-27 and
  recommended it again on 2026-12-31, to which the owner answered "yes.. go ahed."
- **The quiet read and the check call no refusal and make no exception** for a text refused.
- **Every index is into the text as it was given**, counted from its start and not from `from`,
  in a ranged read as in a whole one. Over octets an index counts octets.

In the Java the formats that read octets are ltr8-uuid's, ltr8-bytes', ltr8-jsonpointer's,
ltr8-datetime's, and ltr8-internet's but `UriTemplateFormat`; the others read text alone.

### The writes

A format writes into the caller's text buffer, and, where the library writes octets, into the
caller's array of octets from an offset, answering the offset after what it wrote.

| Write | Of | Java |
|---|---|---|
| A value | each host type the format reads | `write(StringBuilder sink, UUID uuid)` |
| Its parts | the parts a value function is handed, so that a caller's own type goes both ways | `write(sink, long most, long least)` |
| A text | a string, appended as given where `readString` reads it | `write(sink, String text)` |
| Into octets | a value or its parts | `int write(byte[] destination, int offset, …)` |
| The check | the value, its parts or a text: true exactly where the write would succeed | `isWritable` |

**The write rule.** A write appends a text that the same format's read gives back as the same
value, and refuses where that read would refuse the text it would write, with the same reason,
index, constraint and figures. Nothing is rounded or changed. A refused write writes nothing: the
buffer is as it was. A write is held to the format's length bounds, as a read is. A value the
format's read answers is a value its write writes, for every option but one: a bound that judges
the text's spelling, a length or a run of digits (ltr8-io/ltr8-io-standards#102). The bound judges
the text read, and a write spells the value one way, which may be shorter than `min_length` or
longer than `max_length` though the text read was within them, or hold a longer run of digits
(ltr8-datetime: `P1D` reads under a `max_length` of 3, and its write, `PT24H`, is refused;
ltr8-number: `1e19` reads under a `max_integer_digits` of 6, and its write, which spells more
integer digits than 6, is refused). A write of the text as given has no exception: `readString`
and the write of a text go both ways under every option. The owner: "the readString
write(String) round tripping as-is is correct."

Each port's README states the one spelling a write of a value chooses where the read admits
several, and what "the same value" is for each type. A value the form cannot spell, a year 10000
where the form has four digits, is refused through `unwritable` (Refusals) and is not writable:
no write raises anything else for it but where the host raises for an argument that is no value
at all.

**What a number format writes** is ltr8-number's, and its hub's `conformance/cases/README.md`,
Writing, holds the detail. Asked on 2026-12-28 "Do you agree that a format writes a float in the
ECMAScript layout with negative zero kept as `-0` and a 32-bit float in its own shortest digits,
and a decimal with its scale kept and a lowercase `e`, including `0e+3` for zero?", the owner
answered "yes.. agree with both recommendations."; the question's last words, `0e+3` for zero,
rested on a wrong premise and the manager withdrew them, since the hub's read gives a zero no
power of ten above 0. Of a rational: "For languages without Rational I don't think we should be
requiring calculation." No port is required to reduce one, and a port writes the terms it holds.
Of `refuse_exponent`: "this is correct. if what is written can't be written to a value that can be
read the write should be rejected." and then "if the source is a BigDecimal and is stored as
1x10^3 and it is being written to a decimal format with refuse_exponent true, why refuse it?  1000
is a valid number that another program reading with the same schema could read. So why reject
it?" So the number is written plain, and a write is refused only where no text the format reads
holds the number. And: "I would accept that implementation is too difficult as the answer too."
By the manager's reading, a port whose host makes one of these hard may refuse there, and its
hub's `docs/differences.md` records it. A float's bounds are rounded once to the read's width and
judge the float the text rounds to, in every language, by the owner on ltr8-io/ltr8-number#93:
"yes.. the Java reading is the right approach for every language." (ltr8-number's
`docs/surface.md`, A float's bound).

**The check of a write** calls no refusal and makes no exception. Of a text it answers as the
check of a read does, since a text is written where it is read.

### Refusals

A format is built with a read refusal and a write refusal, two interfaces, each given to the
builder (`readRefusal`, `writeRefusal` in the Java), and each nested in its format in the Java:
`UuidFormat.ReadRefusal` and `UuidFormat.WriteRefusal`. The owner: "agree.. refusal returns no
value, keep readRefusal and writeRefusal".

- **A refusal answers the error to raise, and never a value.** The format raises what it answers.
  It is called only where a read or a write refuses: never by a quiet read or a check.
- **By default it answers the library's own refusal**, of its sealed base, or for `unwritable` the
  library's error for a value it cannot write. It holds nothing of the input: no text, no value and
  nothing made from either (`throwing()` in the Java). The default ignores what it is handed.
- **No method has a default**, so that a caller's refusal answers each kind itself.
- **Every method is handed the format that refused**, after what was read or written and before
  why, so that a caller's refusal reads the options back from it.
- **A read's refusal is handed the very text the read was given**, the same reference, and the
  range. A read of octets hands a text view of the caller's array whose every character is the
  octet of its value, made only for the refusal.
- **A write's refusal is handed text, never the value.** A write of a text hands the caller's own
  text. A write of a value or of its parts hands the text the write would have appended had it
  not been refused: the format's spelling, its spelling options applied and its bounds ignored,
  spelt only when the refusal is to be called. A write of a value refused for a reason a read
  gives hands that text with the index the read of it gives (Where a refusal points). Where a
  write by parts takes a range of a larger text, as ltr8-http's of a media type, the library's own
  refusal carries the caller's whole sequence and counts its index from that sequence's start, as
  a read of the range does, and a caller's refusal is handed the range's text, its index from that
  text's start. That is the rule and no exception to it: each index counts from the start of the
  text it comes with (Where a refusal points). A caller's refusal that words a write's refusal as a
  read of the text it is handed then points into that text. ltr8-http's Java does so (its hub's
  `docs/surface.md`); that every library does is the manager's reading, and not the owner's
  ruling.
- **A write's `length` is handed no text**, of a value or of a text alike: the format, which bound,
  the count and the bound. A read's `length` keeps its text and range, which copy nothing.
- **A broken bound is handed with the format.** The owner, 2026-12-27: "the format and the bound
  that was broken is still requried." A bound on the value is handed in its own type, through
  `bound`.
- **A length refusal carries the count.** Every library's own refusal for a length, of a read and
  of a write, holds the count beside the bound: the text's length, in the unit the format counts.
  On every other constraint the count is absent, in the host's idiom: -1 in the Java and the Go,
  `undefined` in the TypeScript, `None` in the Python, an `Option` in the Rust. A limit carries its
  own figure (`limits.md`). The owner agreed to the manager's recommendation on 2026-12-27:
  "yes.. agree." Of a length of two units, a `max_length` whose text is within the bound and
  whose value written out broke it, the refusal holds no count, and carries the absent figure of
  its language. The owner: "agree with no count when the value written out broke it"
  (`case-format.md`, What ltr8-number's move settles).
- **A constraint's `bound()` is the figure of the option that was broken**, wherever that figure is
  a whole number: a length, a count of fraction or integer digits, a port, a prefix's length, a
  template's level, a count of seconds, a size's bits. It is -1, or the port's none, for a set and
  for a bound held in the value's own type, as a date or a decimal. A port whose refusal can hold
  that bound in the value's own type may carry it there, as the Rust of ltr8-datetime does
  (`DateTimeBound`, `SpanBound`), since it is the format's option and nothing of the text: the
  manager's reading. The hook of the same constraint is handed the same figure. The library's own
  refusal carries every figure its hook is handed that is the format's, and of the text an index and
  a length's count alone: never a figure read from the text, as a port, a prefix or a level read,
  which only the hook is handed (`limits.md`, What a port answers).
- **Every `limit` hook is handed the limit, its figure and an index**, of a read and of a write: -1
  or absent where the limit names no place, as ltr8-number's `EXPONENT` names none.
- The two rules above are the manager's recommendations, to which the owner answered on 2026-12-31
  "yes.. go ahed."

| Method | Reached by | Handed, after the text and the format |
|---|---|---|
| `syntax` | a text the grammar does not read, an option that changes the grammar, a bound on a run of the grammar | the reason and the index |
| `length` | `min_length`, `max_length`, an exact length | which bound, the count and the bound; on a write, no text |
| `bound` | a bound on the value: `min`, `max` and their exclusive forms, a port, a level, a prefix | which bound, the value read where the library hands it, and the bound in its own type |
| `constraint` | an option that judges the value and has no figure: a set, a `refuse_x` | the constraint, and in some libraries positions in the text (below) |
| `limit` | a limit (`limits.md`) | the limit, its figure and an index, -1 or absent where the limit names no place, of a read and of a write |
| `unwritable` | a write of a value the form cannot spell; never a read | the format and a reason, and nothing of the value or a text |

`unwritable`'s reason is of an enum of its own, owned by the library's error for a value it cannot
write, and not of the syntax reasons: it says what is wrong with the value, and one fault has one
reason in every format that can meet it.

ltr8-unicode-identifier's `syntax` is handed a `rule` where every other library's is handed a
reason, in all five ports: `Violation.Rule` in the Java, `ViolationRule` in the TypeScript, and
`Rule` in the Python, the Go and the Rust. It is the library's word for a rule of Unicode's UAX 31
and UTS 39, and the type is released, so it stays.

**No method is fixed for the family beyond the table.** Each library decides which of these its
reads and writes reach, and keeps a method only for an input that can reach it. The owner,
2026-12-27: "It can't be a blanket rule though so each library needs to decide the purpose and the
use of having each overloaded refusal method." A library may add one of its own, as ltr8-datetime's
`fractionDigits` and `maxDigits` and ltr8-internet's `hostBits` of a network.

The enums of reasons, constraints, limits and what is unwritable are closed for a patch and open
in a minor version agreed for all five languages at the hub (Versions).

### Binding by a caller

A schema-backed serializer binds a field's type to one read and one write of a configured format.
The surface promises it, of each host type of each format, exactly one read of the shape
`(text) → T`, one of `(text, from, to) → T` and one write of
`(buffer, T) → nothing`, so that a caller finds them by the field's type. A caller's own type
binds through the read by a value function, inserted when the binding is made, and the write by
parts. Each Java port's tie test, `tie/TsonTieTest`, binds so, by shape and with no table of
names.

Some methods of one format share a shape, and that is no fault of the surface: the check of a read
and the check of a write of a text, `isValid(text)` and `isWritable(text)`; the quiet reads to one
optional type, ltr8-number's `tryReadByte`, `tryReadShort` and `tryReadInt`, and its
`tryReadFloat` and `tryReadDouble`, and in the Java each `tryRead…` that answers an `Optional`,
beside `tryReadString`, once the type is erased; and ltr8-unicode-identifier's two reads that
answer a string, `readIdentifier` and `readString`. A caller that binds by signature alone binds
over a wrapper of its own that names the methods it means, or binds those by name. No surface is
changed for it.

### Naming

| What | Java |
|---|---|
| The format of a type | `<Type>Format`: `UuidFormat`, `DateFormat`, `MediaTypeFormat` |
| The format of no option, the builder | `STANDARD`; `<Type>Format.builder() … build()` |
| A read to a host type, its quiet form | `read<Type>`, `tryRead<Type>`, the type's simple name: `readUuid`, `readLocalDate`, `readLong` |
| The read by a value function | `readValue`, with a `<Type>Value<T>` |
| The read of the text as given | `readString` |
| The checks | `isValid`, `isWritable` |
| A write | `write` |
| The refusals | `readRefusal` and `writeRefusal` on the builder; `<Type>Format.ReadRefusal`, `<Type>Format.WriteRefusal` |
| A whole text, a range, octets | `(CharSequence text)`, `(CharSequence text, int from, int to)`, `(byte[] text, int from, int to)` |

The verbs `read`, `tryRead`, `isValid` and `write` are in use and not ruled by the owner; every
port released `parse` as a read's verb at 1.0.0. Of the name, the owner: "I'm sure our
DecimalFormat and java.text.DecimalFormat do basically the same thing, and they won't be used
together (same with DateFormat), so I think the name is right."

The names in the TypeScript, Python, Go and Rust are by four recommendations of the manager, which
the owner accepted on 2026-12-27: "\"all four recommendations\" sound good to me. :)"

- The Go keeps `Parse` and `Append` as the verbs of a read and a write.
- The Python names the read and the write of the format's own type bare `read` and `write`.
- The Rust has no refusal of the caller's: a caller maps the library's error with `map_err`.
- A format is named after the hub's name for what it reads, the same in every language, and not
  after the host's value type.

ltr8-internet's `IriFormat` keeps its name in every language, though its hub names two formats,
`uri-reference` and `iri-reference`, which one format reads by its `grammar` option. The owner:
"yes.. agree. Use IriFormat." The rest of a port's names are its hub's to settle, in its
language's idiom, and a host spells an option's name in its own case (Options).

### Where the libraries differ

These stand in the Java as differences, each for its hub to keep or settle.

| Library | What differs |
|---|---|
| ltr8-uuid | Its builder also reports every bad option to a caller's function, `validate`, beside the refusal at `build()`. |
| ltr8-bytes | It reads into the caller's array of octets, answering the offset after them, and counts a text's octets without reading them. It has an exact `length` beside `min_length` and `max_length`, which changes neither. |
| ltr8-jsonpointer | Its value function is a fold, called once for each reference token in order after the text is judged, from a start value given at the read or made by the function. Its write by parts takes a list of tokens. A token with a lone surrogate is `unwritable`. |
| ltr8-http | `AcceptFormat` reads two types of two grammars, a field and one media range, each with a check of its own (`isValid`, `isValidMediaRange`), and has no value function. A media type's `constraint` is handed the positions of its slash and its subtype's end; its write by parts takes a text with those positions, and a caller's refusal of a range of a larger text is handed the range's text, its index from the range's start, as Where a refusal points has it. `refuse_parameters`, which corrects the released `allow_parameters` (Options), is the format's on `main`, in no release. |
| ltr8-internet | A port and a template's level are 32-bit figures, on the builder, the accessor and `bound`. An EUI reads to octets and to a 64-bit integer. An IRI's `constraint` is handed the end of its scheme. `refuse_idn`, `refuse_relative`, `refuse_fragment` and `refuse_no_port`, which correct the released names that broke Options, are the formats' on `main`, in no release. `isWritable` of a null answers false where the other libraries raise. A template has no octet read. |
| ltr8-unicode-identifier | Two reads answer a string: the identifier, in the profile's form, and the text as given. It writes a text alone. `min_length` and `max_length` count the identifier and not the text, so the length bound never refuses a write of what was read. A syntax refusal is handed what the form made of the text, where it differs, with the index in it. Its one exception to the write rule is a run of marks that a form lengthens past the 30 a text may hold: the identifier read is refused when written. |
| ltr8-datetime | Narrower reads, a duration to its nanoseconds and a period to its months. `zero_offset` chooses the plain write's spelling of an offset of zero, and a write of a value with an offset may name it. Two exceptions to the write rule come from the JDK's types: a date-time at an offset past 18 hours, read as the instant at UTC, and a read to an `Instant`, which keeps no offset; where the year at UTC is outside 0000 to 9999, the write is refused for the year. A period a caller makes reads back as its normalized value, the same months and not always an equal period. |
| ltr8-number | A read to a narrower integer refuses a value past its type's range as a limit, and the check answers for the widest read. Under `allow_integral_decimals` with a `max_length`, the narrower reads hold the length to the text and the widest to the value's digits, so they part on `777E12` under 9, by the hub's rule, kept by the owner on 2026-12-27. A read's `limit` is handed an index; a decimal's and a complex's write `limit` is handed one too, the port's none, since `EXPONENT` names no place: -1 where the port's index is an integer that cannot be absent, and absent otherwise (Refusals; Where a refusal points). A bound on a run of digits, `1e19` under `max_integer_digits` 6, is the family's exception with the length bound (The writes, ltr8-io/ltr8-io-standards#102). One exception to the write rule is open: a finite text read as an infinity, `1e999` with `refuse_overflow` off. Another, a real number alone read as complex, `42` written `42+0i`, was kept by the owner on 2026-12-27. The integer, decimal and float formats have no value function. |

## What the hub holds, and what a port holds

| The hub | A port |
|---|---|
| The issues, for every port, with labels and milestones | None: issues are switched off |
| `conformance/`: the suite that defines "the ports agree" | Its own tests |
| The project version, and the table of what each port has released | Its release steps and its registry |
| `README.md`: the account across the ports | `README.md`: the account a consumer reads |
| `CONTRIBUTING.md`: the rule for third parties, in full | A `CONTRIBUTING.md` that points to the hub's |
| `CLAUDE.md`: how the project is managed | `CLAUDE.md`: its build, conventions, invariants and release |
| Shared data, where there is any (`ucd/`) | Tables generated from that data, at a pinned commit |

A session in a hub loads the hub's `CLAUDE.md`, not a port's. A port's own `CLAUDE.md` governs
work in the port, and the hub's does not restate it.

## Issues

- Issues live in the hub only. A report about any port, or the project, is filed at
  `https://github.com/ltr8-io/ltr8-<project>/issues`.
- A hub issue is labelled with the ports it affects, sits in the milestone of the minor or major
  version that will ship it, or in none where a patch of one port fixes it, and links the pull
  request that fixes it in each port.
- Labels: `port: <language>` for each port, `all ports`, `conformance`, `hub`, `new port`,
  `awaiting release`. `all ports` stands in place of the per-port labels and includes a port added
  meanwhile.
- A port's commits and pull requests name the hub issue as `Refs ltr8-io/ltr8-<project>#N`,
  never with a closing keyword. `Closes` or `Fixes` would close it at the merge.
- An issue of documentation or configuration closes as soon as its change is done: on `main` in
  every repository it names, whatever its labels. Only an issue of code waits for a release.
- An issue of code that names ports closes when its fix is released in every port it names. An
  issue that names no port (`hub`, `conformance`) closes when the change is on the hub's `main`.
  A `new port` issue closes when the port has released the project version.
- The outstanding work is the open issues. No repository keeps a backlog file.

## Versions

- The ports agree on `MAJOR.MINOR`, and the patch is each port's own, by the owner's ruling of
  2026-12-16. Every port at `1.0.x` has the same surface and gives the answers of the conformance
  suite at `1.0`, and a conformance run passed between the commits released. The project version
  is that `MAJOR.MINOR`.
- A minor version changes what a caller sees: a feature, a member of a closed set, or an answer the
  suite asks for. It is released in every port together, and a port with nothing to change still
  releases the number. A major version is released the same way.
- A patch is one port's: a fix to a defect against the suite, to the cost, or to the build, or what
  its language alone needs for its packaging and that breaks no dependent, such as a Cargo feature
  that is on by default. It changes nothing of the surface and no answer the suite asks for. It is
  released in that port alone, and moves no other port's number.
- A Go port is tagged with a minor or major version only when every port of the project is ready to
  release it, and with a patch when it is ready itself. In Go the tag is the release, and it cannot
  be taken back.
- The conformance suite at project version `MAJOR.MINOR` is the hub at the tag `vMAJOR.MINOR.0`.
  The hub's own patch stays 0: a fix to the suite that changes no answer needs no release, and one
  that changes an answer is a minor version.
- A prerelease is a port's own and claims no alignment. Its spelling is its ecosystem's:
  `1.0.1-SNAPSHOT` in Maven, `1.0.1-rc.0` on npm, `1.0.1rc1` and `1.0.1.dev0` on PyPI.
- A minor version may add a member to a closed set: an encoding, a reason, a constraint or a
  limit, by the owner's ruling of 2026-12-15. The addition is agreed for all five languages at the
  hub and released in every port together, and a patch never adds, removes or renames a member (the
  owner, 2026-12-27: "closed for patch releases and open otherwise"). Every port says so where it
  lists the set, so that a caller who matches every member keeps a default arm. Rust marks such an
  enum `#[non_exhaustive]`.
- A kind of refusal, a new permitted subtype of a sealed base, and a method of a refusal interface,
  a hook, are like a member of a closed set: open in a minor version agreed across the ports, and
  closed in a patch. A new kind breaks a caller's exhaustive switch over the base, and a new hook
  every caller's refusal, since no hook has a default (A format, Refusals). The manager's
  recommendation, to which the owner answered on 2026-12-31 "yes.. go ahed."
- The next release of each of the eight libraries reworked into formats (A format) is a minor
  version, though it removes released names and changes what 1.0 answers. The owner decided it on
  2026-12-27: "version numbers on these libraries will increment a minor release to 1.1.0."
  ltr8-unicode-identifier has released 1.1.0 already, and its next is 1.2.0, on the owner's word
  of the same day: "yes.. unicode-identifier will go to 1.2.0". No manifest, changelog or README on
  any `main` sets either number. The draft pull requests of 2026-12-31 set it on branches of their
  own, unmerged, and a release waits for the owner's word (`CLAUDE.md`).
- A new port joins at the current project version, at a patch of its own, once it passes the
  suite: `.0`, or the next its registry admits where that number is taken. ltr8-unicode-identifier's
  TypeScript joined `1.0` as 1.0.1, which npm holds.
- The hub's `README.md` table is the record of what each port has released.

## A change, from issue to release

1. The hub issue: the defect or the goal, with its reproduction, labelled, in its milestone.
2. Where the defect is one of behaviour, the case that shows it, added to the conformance suite
   and to each port's own tests.
3. A pull request in each port affected, made by that port's own `CLAUDE.md` and build. Each names
   the hub issue, and the hub issue links each.
4. All ports green, and the conformance run passing. Each pull request merges on the owner's word
   for that pull request, as a merge commit (`gh pr merge <n> --merge`).
5. The release: of a minor or major version in every port, and of a patch in the port it fixes,
   each by its own Releasing section, on the owner's word for that version of that port.
6. The hub's README names the version each port has released. The hub is tagged `vMAJOR.MINOR.0`
   when every port has released a minor or major version; a patch moves no hub tag. At 1.0.0 it was
   done the other way: the seven hubs of the release of 2026-12-17 were tagged `v1.0.0` on
   2026-12-16, in UTC, each port then pinned its suite to the tagged commit, and the ports were
   released on 2026-12-17. The order at the next minor release is the owner's to say.

A change of prose alone in a port (its README, its `CLAUDE.md`, a comment) needs no hub issue,
does not move the project version, and commits to `main` when the owner says to commit. A change
to the hub's own documents commits to the hub's `main` on the owner's word. A change to a hub's
table that a port's reader reads, as ltr8-datetime's table of limits, is a change of a document,
and each port's suite is still run against it before it is merged.

## The owner's stops

These hold in every repository of both projects, as each `CLAUDE.md` is written. The owner has
since decided otherwise (ltr8-io/ltr8-iregex#7, ltr8-io/ltr8-unicode-identifier#15):

- All work goes through a pull request, and `main` is protected so that it takes nothing else.
- A pull request of code is assessed by an agent that did not write it, and that sees the project
  and the pull request alone. A pull request of documentation alone needs no assessment.
- The manager merges every pull request, when its assessment is clean.
- Only a release waits for the owner's word. A commit to a branch waits for nothing.
- Merged branches are cleaned up after the issue is closed: the manager deletes the branches
  merged for it, on GitHub and in the local clones, in the hub and in each port. An issue of
  code that names ports closes at the release, so a port's branch outlives its merge until then.

That replaces, in the list below, the word before each commit, the merge on the owner's word, the
stop at the open pull request and the direct commit of prose. What the list says of publishing,
credentials and third parties stands.

- A commit, a merge, a tag, a publish and a change of a repository's settings each wait for the
  owner's word, each time. Approval of one is not approval of the next, and the word for one port
  is not the word for another.
- Two stops are built into every flow: before each commit, and at the open pull request. Green CI
  is the moment to report and stop, never the signal to merge.
- Publishing to a registry is the owner's own act: a held Central deployment published, an npm
  stage approved, a PyPI deployment approved. What an agent does ends at a version the registry
  holds and shows to nobody.
- A published version is permanent, on every registry.
- No credential is stored in a repository. No repository has an Actions secret.
- Pull requests from third parties are not accepted, in the hub or in any port. GitHub's setting
  that restricts pull-request creation to collaborators enforces it.

## How a manager works

- The manager reads, designs, and writes one brief for each piece of work, then gives the
  implementation to a worker agent. The brief is all the worker knows: where to work, what to
  read first (the port's `CLAUDE.md`, in full), the goal, what is ruled out, the scope, the
  checks, the stop, and what to report.
- One worker a port at a time. Several ports at once is one worker each.
- What comes back is a claim. The manager reads the diff line by line and verifies the result by
  running it before reporting to the owner.
- A fix's test is shown to fail without the fix.
- An independent check follows a port or a change of behaviour: a conformance run against another
  port, and in iregex a mutation check of the tests.
- What is true is verified by running it before it is written down: a version from the registry
  or the build file, a link by following it, a figure from a run.

## Conventions

- **A comment says why, never what.** Present tense, current contract: no dates, no "used to",
  no "no longer". An edit deletes the comments it makes untrue. The public surface is the one
  place a comment says what.
- Plain voice: short declarative sentences, no marketing, no emoji.
- Prose wraps at 100 columns; tables and URLs may run longer. The Java ports wrap at 125.
- No literal control character in any file, nor a BOM, NEL, LS or PS, nor a lone surrogate: an
  escape where one must be shown. Data files that are another body's are the one exception.
- Every repository carries the copyright line in its `NOTICE` and in its README's Licence section,
  where the company's name links to https://litterat.io. Every README says the documentation is
  published at https://ltr8.io.
- Nothing names a person, a credential, or a machine's own paths. The relative paths to other
  repositories that the hubs and the ports hold are the one exception, and are of the layout
  before 2026-12-18 (On the development machine).
- A behaviour is pinned by a test that asserts results exactly. Each invariant in a port's
  `CLAUDE.md` names the test that holds it.
- A commit's subject is a sentence saying what is now so: "The port points to the hub", "Every
  port has released 1.0.0". Its body says what changed, why, and what was run to verify it, with
  counts. It ends with the issue reference, then the co-author line.
- Branches are named for the change in words: `point-to-the-hub`, `release-1.0.0`,
  `after-1.0.0`. A pull request merges as a merge commit, which keeps the branch in history, and
  the branch itself is deleted once its issue is closed.

## The website

`../ltr8-io` is the ltr8.io site: Astro, static, on Cloudflare. Its `AGENTS.md` is its rules. What
a project's setup must give it:

- **A registry entry** in `src/data/registry.ts`: the project's slug, name, title, hub URL,
  licence, its standards (id, title, URL), and an implementation a port with its language,
  status (`released`, `prerelease`, `development`, `planned`), version, release day, package,
  module, runtime and a first-look sample. A project is `published` or `upcoming`.
- **An overview**, `src/content/projects/<project>/en/overview.md`, written by hand in the site.
- **Each port's README**, copied in by `node scripts/sync-readme.mjs <project> <language> [ref]`,
  which reads through git at `../ltr8-<project>-<language>`, or in the directory `LTR8_REPOS`
  names. The synced file is never edited: the README is fixed and synced again. So a port's README
  is its published documentation.
- **Slugs that do not collide.** Projects, languages and locales share the first URL segment, and
  the build refuses a clash. A new project's slug must not be a language's or a locale's.
- **A page's address without a trailing slash**: `https://ltr8.io/<project>` and
  `https://ltr8.io/<project>/<language>`. The site serves that path and redirects the one with a
  slash to it, so a manifest's home page, a README and every other document give it bare. An
  address already released with the slash still answers, through the redirect.

The hub's README is the site's authority on what every port does and where the ports stand. The
site says the ports are compared, never that one follows another. A hub manager does not edit the
website: what the site should say is written in the hub, and the site's agent picks it up from the
hub's `main`.
