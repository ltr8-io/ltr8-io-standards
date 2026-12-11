# The case format

The suite of stated cases that the hubs of ltr8-bytes, ltr8-datetime, ltr8-http, ltr8-internet,
ltr8-jsonpointer, ltr8-number and ltr8-uuid hold in `conformance/cases/`, and the tools that keep
it. ltr8-iregex's suite (`../ltr8-iregex/conformance/cases/README.md`) is the model; its design is
the one this format generalises from one question, a pattern's verdict, to many formats, each read,
written or both.

A case states a text or a value, the question asked of it, and the answer: the value read, the
text written, or the reason and the index of the refusal. A refusal's message, the shape of a
port's surface, what it allocates and how fast it runs are each port's own, and no case states
them.

## Where it lives

- The contract is the section between the markers below. Each hub's
  `conformance/cases/README.md` holds it byte for byte, between the same markers, followed by the
  hub's own sections: its formats, its options, its values, its reasons, its families. A reader's
  author needs that README and nothing else.
- The shared code is [`../conformance/tools/ltr8cases.py`](../conformance/tools/ltr8cases.py): the
  layout of a file, the checks of the contract, the check of a README's table of families, and the
  planted faults. Each hub holds a copy at `conformance/tools/ltr8cases.py`, byte for byte, so that
  its tools run with no sibling directory, in CI among others. A hub's own `write_cases.py` makes
  its families and its `check.py` names its formats; neither is shared.
- [`../conformance/tools/sync.py`](../conformance/tools/sync.py) writes the copy and the contract
  into each hub found as a sibling directory, and with `--check` writes nothing and exits 1 where
  one differs. A change to the contract or the shared code is made here and synced, never in a hub.

## The decisions

The unit an index counts, the unit a length counts and where the shared code lives are decided;
each other is the owner's to confirm. The alternative to each is named.

| Decision | Taken | Alternative |
|---|---|---|
| The unit an index counts | Code points of the text; octets where the input is octets | UTF-8 octets, native to Go and Rust; UTF-16 units, native to Java and JavaScript; or every index stated in two units |
| The unit a length counts | Code points, unless the hub's README says otherwise for a format | The port's native unit, which makes a text beyond ASCII answer differently by port |
| Reason names | The hub's names, upper case with `_`, as the Java module's enums spell them | Lower case with `-`, as option names are |
| Option names | Lower case with `_`, one key a parser's option, in an object beside the input | A format name per combination of options |
| A refusal with no position | `index` absent | `-1`, which a port whose index is unsigned cannot give |
| An octet string | Lower-case base16, the empty string for no octets | An array of integers, longer to read and to diff |
| A number beyond 2^53 - 1 | A string, in the form the hub states | A JSON number, which JavaScript's parser rounds |
| Where the shared code lives | Here, copied into each hub byte for byte and checked by `sync.py` | Each hub expects the sibling directory, which CI does not have; or pins a commit of a repository with no remote |
| A family resting on the library's own choice | Named `choice-…`, its row naming the document that makes the choice | Mixed into the families of the standard's answers |
| A case on which a port and the standard differ | Out of the suite, in `../disputed/`, until the owner rules | In the suite with the standard's answer, failing that port |
| A writer's refusal | A `value` case of the format, its reason naming no index | A writing format of its own, so that each format's reason names an index or none |
| A rule a parser always holds | A constraint the README lists that no option sets | An option that is always on, with no parser built where it is off |
| A format that answers only whether | `accepted` is `true`; reasons the hub names, checked where a port can answer them | No reason, so a refusal states only the verdict |
| A port's allowed difference | A rule in the hub's README naming its entry in `docs/differences.md` | A disputed case for each, or a skipped case |

<!-- common: begin -->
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
`null` appears nowhere.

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
- `options`: absent, or an object of the options the question is asked under, each named and
  valued as this README's table of options says for the format. Absent, the question is asked of
  the port's parser with no option set; an option the object does not name is unset.
- At most one of:
  - `input`: a text value (below), read by the format.
  - `octets`: a string of lower-case base16 digits, the octets read by a format this README says
    reads octets. It is used only where the octets are no UTF-8 of a text; a text's octets are
    stated as its `input`.
  - `value`: a value, in the shape this README gives the format, written by it.
- Then:
  - with `input` or `octets`, exactly one of `refused` and `accepted`, and `written` beside
    `accepted` exactly when this README says the format writes;
  - with `value`, exactly one of `refused` and `written`;
  - with none of the three, `refused`, holding `options`: the options build no parser.
- `refused`: an object with exactly one of these, in this order:
  - `reason`, a string, one of the format's reasons in this README, and `index`, an integer of
    zero or more. With `input` or `octets`, the port refuses the text with its syntax refusal, of
    that reason, at that index, and `index` is absent exactly where this README says the reason
    names no position. With `value`, the port's writer refuses the value with its refusal of that
    reason, and `index` is absent: a value has no position.
  - `constraint`, a string, the name of the option the value read breaks, as `options` names it,
    or of a rule this README lists for the format: one its parser holds every value to, which no
    option sets. The text is of the format, and the port refuses its value with its constraint
    refusal, naming that option or rule.
  - `options`, the value `true`: building a parser with the case's options is refused.
- `accepted`: the value read, in the shape this README gives the format. A format that asks only
  whether a text is of it reads no value, and its `accepted` is `true`.
- `written`: a text value, the text the format writes for the value: the value read, for a case
  with `input` or `octets`, or `value`.

## Text values

A text value is a sequence of Unicode code points, written in one of two ways:

- a JSON string, whose escapes the reader's JSON parser decodes. A string never holds a lone
  surrogate, escaped or not; a surrogate pair's escapes denote the one supplementary code point
  they encode.
- exactly when the text holds a lone surrogate (a code point from U+D800 to U+DFFF), a JSON array
  of its code points, each an integer from 0 to 1114111 (0x10FFFF). An array never holds a high
  surrogate directly followed by a low one.

"Exactly when" holds both ways: an array that holds no lone surrogate, the empty array among them,
is a fault, and so is a string that holds a lone surrogate. A port whose string type cannot hold a
lone surrogate skips each case whose input or written text is an array, and reports how many it
skipped. No other case may be skipped.

## Indexes and lengths

An index counts the code points of the text read from its start, the first being 0, a
supplementary character counting as one; the end of the text is its length. Where the input is
`octets`, or a port reads a case's `input` as its UTF-8 octets, the index counts octets instead:
the octet index of the code-point index `i` is the length of the UTF-8 encoding of the text's
first `i` code points. A port whose own index counts another unit, UTF-16 units in Java and
JavaScript or octets in Go and Rust, converts it before comparing. The conversion is exact: an
index stands before a character or at the end, never inside one.

A length a format judges a text by, a whole number of quanta or a maximum, counts code points too,
unless this README says otherwise for the format. Most texts are ASCII, where every unit agrees.

## Judging a case

A reader builds the port's parser for the format with the case's options, or takes the one with no
option set, and asks the question through every entry point the port gives the format: the read
that refuses by raising, each read that answers without raising (an optional, a boolean), and a
read of a range of a larger text where the port has one, the index then counted from the start of
the larger text. It holds each to the case:

- **Refused, with a reason.** The raising read raises the port's syntax refusal for the format,
  whose reason is the case's and whose index is the case's, or has none where the case states
  none. Every other entry point refuses. A port that gives the format no raising read, only a
  boolean or an optional, is held to the verdict alone: the reason, which this README then names
  itself, and the index are checked only where this README says how the port answers them.
- **Refused, with a constraint.** The raising read raises the port's constraint refusal, naming
  the case's option or rule. Every other entry point refuses.
- **Refused, the options.** Building the parser with the case's options is refused.
- **Accepted.** Every entry point accepts, and the value read equals `accepted` as this README says
  for the format. Where the case holds `written`, the port's writer for the format, given the value
  read, writes exactly that text.
- **A value.** The reader makes the port's value from `value`, as this README says, and writes it:
  the text is exactly `written`, or the writer refuses with the reason `refused` names.

Raising anything else, a refusal of another type or reason, or any abnormal end, fails the case.
A case passes when all of this holds. Where this README allows a port another answer, a rule that
names the port's entry in the hub's `docs/differences.md` and allows that and nothing wider, a
reader holds the port to the rule.

## Families

A family's name says the format it asks and what it aims at. A family whose answers rest on a
choice the library makes where its standard leaves one open, or on a place where the library
departs from its standard, is named `choice-…`, and its row in this README's table names the
document that makes the choice. Every other family's answers are the standard's.

A case on which a port and the standard, or the suite's own derivation, disagree is not in the
suite. It is in `../disputed/`, laid out as a family's file, each case holding after its other keys
a `dispute`: a string saying what each side answers and the clause of the standard. No reader reads
that directory; it waits for the owner's ruling, and then moves into the suite or out of the hub.

## When the suite and a reader disagree

A reader fails, as a fault of the suite and not as a case, on anything this README does not
describe:

- in the directory: an entry whose name ends in `.json` that is not a regular file; no file; no
  case in any file;
- in a file: a byte that is neither printable ASCII nor a line feed, or a byte order mark; a breach
  of strict JSON, where the reader's parser can tell; `null`; a `family` that is not the file's
  name;
- a key this README does not name, in a file, a case or a refusal; a key it requires that is
  missing; a case holding two of `input`, `octets` and `value`, or two of `refused`, `accepted` and
  `written` where one is allowed;
- a value of the wrong kind: a number that is no integer, a string holding a lone surrogate, an
  array of code points holding none, an `octets` that is no lower-case base16;
- a format, an option, a reason or a constraint this README does not list for the format;
- an id not of the form `FAMILY.NAME` of its file's family, or an id that appears twice.

A fault in a file fails the reader. Whether it goes on to judge that file's well-formed cases is
its own choice; it judges every other file.

## What a reader reports

A reader reports how many files it read, how many cases it ran, how many passed, how many it
skipped by the rule for lone surrogates, each fault with its file, and, for each case that failed,
its id and what differed: the expected and the actual verdict, reason, index, constraint, value or
text, and the entry point that answered so. It passes only when no case failed and the suite held
no fault.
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
