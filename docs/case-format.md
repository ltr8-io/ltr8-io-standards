# The case format

The suite of stated cases that the hubs of ltr8-bytes, ltr8-datetime, ltr8-http, ltr8-internet,
ltr8-jsonpointer, ltr8-number, ltr8-unicode-identifier, ltr8-unicode-units and ltr8-uuid hold in
`conformance/cases/`, and the tools that keep it. The hub of ltr8-http-structured-fields holds the
contract and the shared code, and no case yet. ltr8-iregex's suite
(`../hubs/ltr8-iregex/conformance/cases/README.md`) is the model; its design is the one this format
generalises from one question, a pattern's verdict, to many formats, each read, written or both.

A case states a text or a value, the question asked of it, and the answer: the value read, the
text written, or the reason and the index of the refusal. A refusal holds nothing of the input
(Judging a case). A refusal's words, the shape of a port's surface, what it allocates and how fast
it runs are each port's own, and no case states them.

## Where it lives

- The contract is the section between the markers below. Each hub's
  `conformance/cases/README.md` holds it byte for byte, between the same markers, followed by the
  hub's own sections: its formats, its options, its values, its reasons, its families. A reader's
  author needs that README and nothing else.
- The shared code is [`../conformance/tools/ltr8cases.py`](../conformance/tools/ltr8cases.py): the
  layout of a file, the checks of the contract, the check of a README's line stating the version
  and of its tables of families, of capabilities and of choices, and the planted faults. Each hub
  holds a copy at `conformance/tools/ltr8cases.py`, byte for byte, so that its tools run with no
  other repository beside it, in CI among others. A hub's own `write_cases.py` makes its families
  and its `check.py` names its formats; neither is shared.
- [`../conformance/tools/sync.py`](../conformance/tools/sync.py) writes the copy and the contract
  into each hub found in `../hubs`, or in the directory `LTR8_HUBS` names, and with `--check`
  writes nothing and exits 1 where one differs. It reads a hub's working tree, so a clone behind
  its `main` differs. A run that finds no hub fails. Eight TypeScript ports' tests read
  `LTR8_HUBS` too, so it is set for the one command and not exported (`project-model.md`, On the
  development machine). A change to the contract or the shared code is made here and synced,
  never in a hub.

## The decisions

The unit an index counts, the unit a length counts and where the shared code lives are decided;
each other is the owner's to confirm. The alternative to each is named.

| Decision | Taken | Alternative |
|---|---|---|
| The unit an index counts | Code points of the text; octets where the input is octets | UTF-8 octets, native to Go and Rust; UTF-16 units, native to Java and JavaScript; or every index stated in two units |
| The unit a length counts | Code points, unless the hub's README says otherwise for a format | The port's native unit, which makes a text beyond ASCII answer differently by port |
| The unit an option's length counts | For an option that bounds a value, the value's own, which the hub's README names for the option (octets for ltr8-bytes' `length`, `min_length` and `max_length`); for an option that bounds the text, its code points, a lone surrogate one and each maximal subpart of ill-formed octets one, by the owner's ruling of 2026-12-15 | The port's own unit, which refuses a text beyond ASCII in one port and reads it in another; or code points, of which one costs up to four octets |
| The reads a case is asked of | With no `options`, every read the port has for the format, the plain ones and a parser made with no option; with `options`, the parser made with them alone | Every case asked of the plain reads too, which take no options |
| A refused set of options | A verdict alone, `{"options": true}` | A reason for each way options admit nothing, which ports name in their own idiom |
| A key held twice | Caught by the hub's checker; a reader is not asked to catch it | Every reader catches it, which a JSON parser that keeps the last key cannot |
| Reason names | The hub's names, upper case with `_`, as the Java module's enums spell them | Lower case with `-`, as option names are |
| Option names | Lower case with `_`, one key a parser's option, in an object beside the input | A format name per combination of options |
| A refusal with no position | `index` absent | `-1`, which a port whose index is unsigned cannot give |
| An octet string | Lower-case base16, the empty string for no octets | An array of integers, longer to read and to diff |
| A number beyond 2^53 - 1 | A string, in the form the hub states | A JSON number, which JavaScript's parser rounds |
| Where the shared code lives | Here, copied into each hub byte for byte and checked by `sync.py` | Each hub expects the sibling directory, which CI does not have; or pins a commit of a repository with no remote |
| A family resting on the library's own choice | Named `choice-…`, its row naming the document that makes the choice | Mixed into the families of the standard's answers |
| A case on which a port and the standard differ | Out of the suite, in `../disputed/`, until the owner rules | In the suite with the standard's answer, failing that port |
| A writer's refusal | A `value` case of the format, its reason naming no index and held to the verdict alone, the port's error its own | A writing format of its own, so that each format's reason names an index or none; or a reason every port's writer carries as data |
| The options of a write | None, since a write is asked of no parser: the hub's checker refuses a `value` case that holds any, unless the hub declares that the format's writer takes them | Options beside any `value`, which a reader whose writers take none passes over unseen |
| A rule a parser always holds | A constraint the README lists that no option sets | An option that is always on, with no parser built where it is off |
| A format that answers only whether | `accepted` is `true` or `false`, and no reason | `accepted` is `true` and a refusal names a reason, which a port answering a boolean cannot give |
| A port's allowed difference | A rule in the hub's README naming its entry in `docs/differences.md` | A disputed case for each, or a skipped case |
| A case a port cannot ask | Skipped by a capability the port declares it lacks, which the case's content marks; the hub's README lists its capabilities, and its `docs/differences.md` each port's declarations | A list of case ids each port skips; or no skip, the port failing the case |
| Reading octets | A capability a port may lack | Required of every port, so a port reading strings alone decodes the octets first, and cannot answer an `octets` case's index |
| A change a reader would misread | The format's version, raised; the hub's README states the version its cases are written to, and a reader refuses another | No version, so a reader written to the last format misreads a case silently |
| An option's default | Stated by the hub's README, and what a case that does not name the option is asked under | Every case names the option, so that none states what a plain read answers |
| A text refused for a constraint on the text | The constraint refusal, naming the option and no index; the hub's README says which constraints are on the text, and the judgement of a value is not asked of one | A syntax reason, which calls a text malformed that may be of the format; or a fourth kind of refusal, which changes every reader |
| The version that holds a default and a constraint on the text | 2: a reader of version 2 that knows neither of them reports a fault of each case refused for one, and misreads none | 3, for which the reader of every port of the seven refuses the whole suite until it is changed |
| A limit: a refusal no option moves | Listed in the hub's README under `## The limits`, and refused as any other: by its reason or its constraint. The version stays 2 | A refusal key of its own, at version 3, which every reader of the seven would refuse the suite for until it is changed |
| A constraint's name | The option's name, which a port's refusal gives in its own casing | A name of the refusal's own, which each port chooses and a reader maps |
| An empty list | The set it holds: a list that admits admits nothing, and builds no parser; one that excludes excludes nothing | The option unset, which makes an empty list and no list one answer |
| A refusal whose index is into a text that the read made of the input, as by normalizing it | Superseded on 2026-12-15 by the owner's rule that a refusal holds nothing of the input: the index is into the caller's own text. The optional `value` stays, for a format whose README declares one, and holds nothing made of the input. The version stays 2: a reader that does not know the key reports a fault, and misreads nothing | The index alone, with the reader left to normalize and so to judge the port by its own host; or an index into the input, where often there is no such place |
| A lone surrogate within a value | Any string anywhere in a case is an array of code points exactly when it holds one | Only an `input` or a `written` may hold one, so a value holding one cannot be stated |
| A choice the library makes within a family of the standard's answers | Listed in the hub's README under `## The choices`, with the ids that hold it, which the checker holds to the suite | Every such case moved into a `choice-` family, which splits a family by a clause |

<!-- common: begin -->
## The version

This is version 2 of the case format. The version is raised when a reader written to the last one
would misread a case. The hub's README states the version its cases are written to on a line of
its own, before this contract, reading exactly `The cases are written to version N of the case
format.`, and the hub's checker holds that line to the version it checks. A reader states the
versions it reads. It finds that line first, and a suite with no such line, or of a version it
does not read, is refused as a fault whose message names the version found and the versions the
reader reads; no case of it is judged.

## Discovery

The suite is every regular file in this directory whose name ends in `.json`, matched
case-sensitively, and nothing in its subdirectories. There is no manifest and no order: a reader
lists the directory, reads each such file, and runs every case in it. A file of another name, this
README among them, is no part of the suite. Each of these is a fault: an entry whose name ends in
`.json` that is not a regular file, a directory or a symbolic link among them; a suite of no file;
a suite whose files hold no case.

## A file

A file is ASCII alone: every byte is a printable ASCII character (0x20 to 0x7E) or a line feed
(0x0A), and there is no byte order mark. It is strict JSON (RFC 8259): no object holds a key
twice, no number is `NaN` or `Infinity`, and nothing follows the object but its final line feed.
`null` appears nowhere. A reader's JSON parser may keep the last of a repeated key, so a reader is
not asked to catch one: the hub's own checker does, and a port reads a pinned commit, or a checkout
the hub's checker has passed.

A file is one JSON object with exactly these keys:

- `family`: a string equal to the file's name without `.json`.
- `about`: a string, one sentence ending in `.`, saying what the family aims at.
- `cases`: an array of cases, possibly empty.

The layout of a file is fixed, so that a port's test may read a file, write it back as text of its
own, and compare the two. A file is these lines, each ended by a line feed:

- `{"family": F, "about": A, "cases": [`, where `F` and `A` are the two strings;
- each case, one a line, each line but the last ended by `,` before its line feed;
- `]}`.

Within a line, `, ` separates the members of an object or an array, `: ` follows a key, and there
is no other space outside a string. The keys of a case, and of a refusal, are in the order this
README lists them; the keys of every other object, `options` and each object within a value, are
in ascending order of their names, compared as ASCII. A number is an integer, written in decimal
digits with `-` before a negative one, no leading zero, no fraction and no exponent, and its
magnitude is at most 9007199254740991 (2^53 - 1): a quantity that can be larger is a string, in the
form the hub's README states. In a string, `"` and `\` are written `\"` and `\\`; backspace, form
feed, line feed, carriage return and tab `\b`, `\f`, `\n`, `\r` and `\t`; every other character
below U+0020 or above U+007E `\uXXXX`, in four lower-case hexadecimal digits, a supplementary
character as the two escapes of its UTF-16 surrogate pair; every other character, `/` among them,
as itself. This is what Python's `json.dumps` writes with `ensure_ascii=True` and its default
separators. A reader's JSON parser decodes every escape alike, and judging a case needs none of
this layout.

## A case

A case is a JSON object with these keys, in this order:

- `id`: a string `FAMILY.NAME`, where `FAMILY` is its file's family and `NAME` matches
  `[a-z0-9-]+(\.[a-z0-9-]+)*`. An id is unique in the whole suite and never reused for another
  case. A reader reports a failure by it.
- `format`: a string, the question asked: one of the formats this README's table lists. A format
  reads a text to a value, writes a value as text, or both.
- `options`: absent, or an object of the options the question is asked under, each named and valued
  as this README's table of options says for the format. An option the object does not name is
  unset, and one this README gives a default then holds it. Which reads the question is asked of
  follows from the object (Judging a case). An option whose value is a list is the set the list
  holds, never a way of saying the option is unset. A list this README says admits what it holds
  admits nothing when it is empty, so no parser is made with it and the case refuses the options; a
  list that excludes what it holds excludes nothing when it is empty, and the parser is made as the
  options are written.
- At most one of:
  - `input`: a text value (below), read by the format.
  - `octets`: a string of lower-case base16 digits, the octets read by a format this README says
    reads octets. It is used only where the octets are no UTF-8 of a text; a text's octets are
    stated as its `input`.
  - `value`: a value, in the shape this README gives the format, written by it. A case that holds
    one holds no `options`, since a write is asked of no parser, unless this README says that the
    format's writer takes them.
- Then:
  - with `input` or `octets`, exactly one of `refused` and `accepted`, and `written` beside
    `accepted` exactly when this README says the format writes;
  - with `value`, exactly one of `refused` and `written`;
  - with none of the three, `refused`, holding `options`: the options build no parser.
- `refused`: an object with exactly one of these, in this order:
  - `reason`, a string, one of the format's reasons in this README, and `index`, an integer of
    zero or more. With `input` or `octets`, the port refuses the text with its syntax refusal, of
    that reason, at that index, and `index` is absent exactly where this README says the reason
    names no position. With `value`, the port's writer refuses the value, and `index` is absent: a
    value has no position. The reason is the case's name for why the value is refused, and a
    port's writer refusal need not carry it as data (Judging a case).
  - beside a `reason` and its `index`, possibly `value`, a text value. A case holds it only where
    this README says that a refusal of the format carries a value, and the value holds nothing made
    of the input, since a refusal holds nothing of it (Judging a case). The index is into the
    caller's own text.
  - `constraint`, a string, the name of the option broken, as `options` names it, which the case
    sets or which has a default; or of a rule this README lists for the format: one its parser
    holds every value to, which no option sets. The port refuses with its constraint refusal,
    naming that option or rule, and no index. What breaks it is the value read, from a text of the
    format, unless this README says that the constraint is on the text: then the text is refused
    for it whether or not it is of the format. A port names a constraint as it names the option or
    the rule, in its own casing: `allow_idn` is `ALLOW_IDN` or `allowIdn`, and nothing else.
  - `options`, the value `true`: building a parser with the case's options is refused.
- `accepted`: the value read, in the shape this README gives the format. A format that answers
  only whether a text is of it reads no value: its `accepted` is `true` where the text is of it
  and `false` where it is not, and its `refused` is only ever the options.
- `written`: a text value, the text the format writes for the value: the value read, for a case
  with `input` or `octets`, or `value`.

## Text values

A text value is a sequence of Unicode code points. Every string in a case is one: an `input`, a
`written`, and any string within a `value`, an `accepted` or an option. Each is written in one of
two ways:

- a JSON string, whose escapes the reader's JSON parser decodes. A string never holds a lone
  surrogate, escaped or not; a surrogate pair's escapes denote the one supplementary code point
  they encode.
- exactly when the text holds a lone surrogate (a code point from U+D800 to U+DFFF), a JSON array
  of its code points, each an integer from 0 to 1114111 (0x10FFFF). An array never holds a high
  surrogate directly followed by a low one.

"Exactly when" holds both ways: an array that holds no lone surrogate, the empty array among them,
is a fault where a text is, and so is a string that holds a lone surrogate. No shape a hub gives a
value holds an array of integers one of which is from 55296 to 57343 (U+D800 to U+DFFF) but as a
text, so a reader tells a text written as an array by its content. A port whose string type
cannot hold a lone surrogate declares that it lacks the capability `lone_surrogates` (below).

A text that holds a lone surrogate has no octets: no UTF-8 encodes it, and it is never read as
octets. An encoder that writes another character in its place, as JavaScript's `TextEncoder` writes
U+FFFD and Java's `String.getBytes` a question mark, gives the octets of another text, so a reader
that reads a case's `input` as its UTF-8 octets asks no such read of such an input.

## Indexes and lengths

An index counts the code points of the text read from its start, the first being 0, a
supplementary character counting as one; the end of the text is its length. Where the input is
`octets`, or a port reads a case's `input` as its UTF-8 octets, the index counts octets instead:
the octet index of the code-point index `i` is the length of the UTF-8 encoding of the text's
first `i` code points. A port whose own index counts another unit, UTF-16 units in Java and
JavaScript or octets in Go and Rust, converts it before comparing. The conversion is exact: an
index stands before a character or at the end, never inside one. A port's index that falls
outside the text, or inside a character, fails the case: the reader never reads it as no index.
A refusal's index is into the text read, the caller's own, whether or not the refusal holds a
`value`.

A length a format judges a text by, a whole number of quanta or a maximum, counts code points too,
unless this README says otherwise for the format. Most texts are ASCII, where every unit agrees. A
length an option states of the value counts the value's own unit, which this README names for the
option.

A length an option states of the text counts its code points too, in every port. A lone surrogate
counts one, and so does a surrogate pair. Where the input is `octets`, each well-formed character of
their UTF-8 counts one, and so does each maximal subpart of an ill-formed sequence (the Unicode
Standard, section 3.9), the one U+FFFD a decoder puts in its place: `E2 82` is one, and `ED A0 80`,
the octets of an encoded surrogate, three.

## Judging a case

A case with no `options` is asked of every read the port has for the format: its plain reads and a
parser made with no option. A case with `options` is asked of the parser made with them alone.
The questions a port may answer for a format are these, and the hub's `docs/surface.md` gives each
port's name for each:

- a read that raises a refusal;
- a read that answers nothing where it refuses, an absent value;
- a read that answers whether the text is of the format;
- a read of octets;
- a read of a range of a larger text, where both a refusal's index and an accepted read's end
  count from the larger text's start;
- the making of a parser from options;
- the judgement of a value by the options, which answers the option or rule it breaks, or none;
- why and where a text is refused, answered without raising;
- a write.

In a language that raises nothing, as Go and Rust, the read that raises a refusal is the one that
returns it as an error. What this contract says of a refusal raised holds of one returned.

A reader asks a case through every one of these its port has. A port that lacks a read of a range
or a refusal answered without raising skips no case for it, and declares nothing; a port that
cannot answer a case at all declares a capability (below). The reader holds each answer to the
case:

- **Refused, with a reason.** The raising read raises the port's syntax refusal for the format,
  whose reason is the case's and whose index is the case's, or has none where the case states
  none. Where this README says that a refusal of the format carries a value, it has the case's, or
  none where the case states none. The refusal answered without raising gives the same. Every other
  read refuses. A port that gives the format no raising read, only a boolean or an absent value, is
  held to the verdict alone.
- **Refused, with a constraint.** The raising read raises the port's constraint refusal, naming the
  case's option or rule, and the refusal answered without raising names the same. Every other read
  refuses. The judgement of the value names the same too. To have the value, the reader reads the
  text again with the case's options, leaving out each that names a constraint on the value. One
  that names a constraint on the text stays, and so does one that says how a text is read. The
  reader then asks the judgement of that value by all the case's options. It asks none where the
  constraint is on the text, since no value is judged, nor where no read of the port gives the
  value, as where each holds the rule that is broken.
- **Refused, the options.** Making the parser with the case's options is refused. This is a
  verdict alone: a case never states why options admit nothing, and the names a port gives to why
  are its own, in its language's idiom.
- **Accepted.** Every read accepts, and the value read equals `accepted` as this README says for
  the format; the judgement of it by the case's options names nothing. Where the case holds
  `written`, the port's writer for the format, given the value read, writes exactly that text. A
  format that answers whether answers `true` or `false` through every read, as `accepted` states.
- **A value.** The reader makes the port's value from `value`, as this README says, and writes it:
  the text is exactly `written`, or the writer refuses. A writer's refusal is held to the verdict
  alone: it is the port's own error, which need not carry the reason as data, and the reader fails
  the case only where the value is written.

What a read's refusal carries, by this contract, is its reason and its index, or its constraint, and
the value of a format whose refusals carry one. A refusal holds nothing of the input, in every port,
and is safe to log. Its message states the reason, the index, counted in the caller's own text, and
a length or a count. No message, field or cause holds a character or an octet of the input, quoted
or otherwise: no field returns the text, and no refusal keeps a host's error as its cause. An
argument the caller gave, a limit, an index or a code point, is outside the rule. A caller that
shows its text quotes it itself, with ltr8-unicode-units' quotation. The words of a message are each
port's own, and no case states them. Raising anything else, a refusal
of another type or reason, or any abnormal end, fails the case. A case passes when all of this
holds. Where this README allows a port another answer, a rule that names the port's entry in the
hub's `docs/differences.md` and allows that and nothing wider, a reader holds the port to the rule.

## Capabilities

A capability is a question some cases ask that a port may be unable to ask. A case's content marks
each capability it asks, and there are four kinds:

- `octets`: a case holding `octets`. Reading octets is optional for a port.
- `lone_surrogates`: a case holding a text written as an array of code points, anywhere.
- a writer's reason, named as the reason is: a `value` case refused for that reason. A port whose
  value cannot hold what the writer refuses for that reason lacks it.
- a capability of the hub's own, which its README states in one sentence: what in a case's content
  marks it, and what a port lacks that cannot ask it.

The hub's README lists each capability a case of its suite marks, under the heading
`## The capabilities`, in a table of one row a capability: its name in backquotes, then the number
of cases it marks. A port declares each capability it lacks, and the hub's `docs/differences.md`
states each port's declarations. A reader is given its port's declarations. It skips exactly the
cases a declaration marks, and judges every other. A declaration that marks no case of the suite
fails the reader, and so does a skip that no declaration marks. No other case is skipped.

## A limit

A limit is a refusal that no option moves (`docs/limits.md` of ltr8-io-standards): its receiver
must store the value another way, or use another reader. The case format has no kind of refusal for
it.

- The hub's README lists its limits under `## The limits`, outside this contract. A table of
  `Refusal`, `Reads`, `What it holds` and `Bound` has a row for each: the reason or constraint in
  backquotes, and the formats it applies to. A hub with no limit says `No refusal of this library
  is a limit.` in its place. A second table, of `` `max_length` of ``, `Default` and `Ceiling`,
  gives the ceiling of each format that holds a `max_length`, eight times its default.
- A case refused for a limit states its refusal as any other: a `reason`, or a `constraint`.
- A reader maps the list onto its port's kind of refusal, and the cases need no other key.
- The hub's checker holds the list to the suite: each reason or constraint is one of each format
  the row reads, and a case of each format is refused with it; each ceiling is eight times its
  default; and each format with a `max_length` has a row.

## Families

A family's name says the format it asks and what it aims at. A family whose answers rest on a
choice the library makes where its standard leaves one open, or on a place where the library
departs from its standard, is named `choice-…`, and its row in this README's table names the
document that makes the choice. Where such a choice is met within a family of the standard's
answers, this README lists it instead, under the heading `## The choices`, in a table of one row a
choice whose last cell names, each in backquotes, the ids of the cases that rest on it; the hub's
checker holds each id to the suite. Every other answer is the standard's.

A case on which a port and the standard, or the suite's own derivation, disagree is not in the
suite. It is in `../disputed/`, laid out as a family's file, each case holding after its other keys
a `dispute`: a string saying what each side answers and the clause of the standard. No reader reads
that directory; it waits for the owner's ruling, and then moves into the suite or out of the hub.

## When the suite and a reader disagree

A reader fails, as a fault of the suite and not as a case, on anything this README does not
describe:

- in the README: no line stating the version, or a version the reader does not read;
- in the directory: an entry whose name ends in `.json` that is not a regular file; no file; no
  case in any file;
- in a file: a byte that is neither printable ASCII nor a line feed, or a byte order mark; a breach
  of strict JSON, where the reader's parser can tell; `null`; a `family` that is not the file's
  name;
- a key this README does not name, in a file, a case or a refusal; a key it requires that is
  missing; a case holding two of `input`, `octets` and `value`, or two of `refused`, `accepted` and
  `written` where one is allowed;
- a value of the wrong kind: a number that is no integer, a string holding a lone surrogate, an
  array of code points holding none where a text is, an `octets` that is no lower-case base16;
- a format, an option, a reason or a constraint this README does not list for the format;
- an id not of the form `FAMILY.NAME` of its file's family, or an id that appears twice.

A fault in a file fails the reader. Whether it goes on to judge that file's well-formed cases is
its own choice; it judges every other file.

## What a reader reports

A reader reports how many files it read, how many cases it ran, how many passed, how many it
skipped for each capability its port declares, each fault with its file, and, for each case that
failed, its id and what differed: the expected and the actual verdict, reason, index, constraint,
value or text, and the entry point that answered so. It passes only when no case failed and the
suite held no fault.
<!-- common: end -->

## Planted faults

`ltr8cases.py plant` copies a hub's suite to another directory and plants faults in the copy, so
that both halves of the check can be shown to report them:

- `--kind answer` changes four cases' answers: an index moved by one, a value changed, a verdict
  turned, and a written text changed. A port's reader, pointed at the copy, must fail exactly those
  four cases.
- `--kind layout` breaches the layout in four files: keys out of order, a space after a comma, an
  id repeated, a byte beyond ASCII. The hub's `check.py --cases` on the copy must report each.

It prints the ids or the files it changed.

## The versions

| Version | What a reader of the version before misreads |
|---|---|
| 1 | The first |
| 2 | `accepted` of `false`; a text written as code points within a value, an accepted value or an option; an empty list that admits, refusing the options; a capability of the hub's own; the line stating the version |
