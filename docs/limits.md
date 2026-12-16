# A limit is its own kind of refusal

A proposal, not yet the owner's ruling. The owner asked for it on 2026-12-16, through the Java
session, so that TSON can report a limit as Part 1 section 9.1's `LIMIT_EXCEEDED` and never as an
invalid text. It rests on a survey of every hub and of the TypeScript, Python, Go and Rust ports at
their `main` of 2026-12-16, and on the Java session's review of the Java ports at theirs. Where it
says "the owner decides", it proposes and does not rule.

## The three kinds

A reader answers a text that it does not accept with one of three refusals:

- **Syntax.** The text is not in the grammar. Every reader of the format refuses it.
- **Constraint.** The text is of the format, and outside what the caller or the type admits: `min`,
  `max`, a version, `excluding`, a standard's own bound. Every reader with the same options refuses
  it.
- **Limit.** The reader declined to read the text, or to hold its value. A reader with a higher
  limit would accept it. A limit is a fact about the reader, and says nothing of the text.

Syntax and constraints are verdicts on the text. A limit is not, and a caller that reports one as
an invalid text misleads whoever reads the report.

## What is a limit

A bound is a limit when the library or the caller chose it, for the reader's resources or for the
value it can hold. Its origin decides, and not its figure: a library's default that equals some
standard's figure is still a limit, where no standard sets it for that format.

A bound a standard sets is a verdict, and stays a syntax reason or a constraint as its hub has it:
a DNS label's 63 octets, a host name's 253, a local part's 64, a media type's `TYPE_LENGTH` of 127,
and a UUID's 36 characters. No conforming reader admits a text past one.

The limits today, by the survey:

| Hub | Limit | It counts | Default | Ceiling | Reported today as |
|---|---|---|---:|---:|---|
| number | `max_length` on the text | code points | 128 | 1,024 | constraint |
| number | `max_length` on an exact integer's digits | digits written out | 128 | 1,024 | constraint |
| number | `exponent`, decimal128's range | the leading digit's exponent | -6,176..6,144 | none | constraint |
| bytes | `max_length` | octets decoded | 16 MiB | 128 MiB | constraint |
| datetime | `max_length` on a duration or period | code points | 64 | 512 | constraint |
| http | `max_length` on a media type | code points | 1,024 | 8,192 | constraint |
| jsonpointer | `max_length` on a pointer; on a fragment | code points | 1,024; 8,192 | 8,192; 65,536 | constraint |
| internet | `max_length` on a reference, IRI or template | code points | 8,192 | 65,536 | constraint |
| internet | `max_length` on a mailbox of a `dot-atom` domain | code points | 1,024 | 8,192 | constraint |
| internet | Punycode, read and written | code points | 256 | none | syntax, `TOO_LONG` |
| iregex | `max_length` on a pattern | code points | 1,024 | 8,192 | constraint |
| iregex | what a pattern expands to | instructions | 200,000 | none | syntax |
| iregex | groups nested | depth | 1,000 | none | syntax |
| iregex | a quantifier's count | its figure | 2^31 - 1 | none | syntax |
| unicode-identifier | `max_length` | code points | 256 | 2,048 | constraint |

ltr8-uuid and ltr8-unicode-units have none. ltr8-jsonpointer's array index past 2^53 - 1 is no
refusal: the token is read, with no value. A text refused unread, past four times the limit in
octets or twice it in UTF-16 units, is the same limit's refusal, not one of its own.

Three of ltr8-datetime's reasons are bounds the library chose for the value it holds, as number's
`exponent` is. By the origin test they are limits:

- `FRACTION_LENGTH`, ten fraction digits or more, where RFC 3339 sets no count;
- `MAGNITUDE`, a duration past 2^63 - 1 nanoseconds;
- `MONTHS_RANGE`, a period's months past a signed 32-bit count, the library's range for a period.

The owner decides whether a bound of the value held is a limit, as a bound of the text read is.

## A caller's maximum and the reader's limit

One option does two jobs today. `max_length` is the reader's limit, with its default and its
ceiling, and it is also how a caller holds a text to a schema's maximum, such as TSON's `maxLength`
facet. A text over a maximum the caller lowered is refused for a verdict of the caller's. A text
over the default the caller left alone is refused for a fact about the reader. The refusal is the
same, and TSON tells the two apart by hand.

There are three ways:

- **Recommended: two options.** `limit` is the reader's, with the default and the ceiling of
  `docs/length-limits.md`, and its refusal is a limit. `max_length` is the caller's, any figure up
  to the limit, and its refusal is a constraint, beside `min_length`. A caller that sets
  `max_length` past the default raises nothing; it sets `limit` too. This breaks every caller that
  raises `max_length` today, in the eight hubs with one.
- **One option, judged by its figure.** A refusal is a limit when `max_length` is at or above the
  default, and a constraint when the caller lowered it. Nothing breaks, but a caller that sets the
  default's own figure as a schema's maximum is told it met a limit.
- **One option, always a limit.** A caller that holds a text to a schema's maximum counts the code
  points itself, with ltr8-unicode-units, after the read. Nothing breaks, and the library holds
  less of the constraint, against the direction that the libraries hold the constraints.

## What a port answers

Every port reports a limit as a limit, so that a caller tells it from syntax and from a constraint
without reading the message. It carries the limit's figure as data. Neither carries anything of the
input, by the rule of 2026-12-15. A count of the text is carried only where it costs nothing more:
ltr8-bytes' `count` stays.

The rule says what a caller can tell apart, and not the shape. The Java's builder is the Java's
alone, by the owner's word, and each port answers in its own idiom: a class or a kind in Java and
TypeScript, an exception class in Python, a type or a field that `errors.As` finds in Go, an enum
variant in Rust. Each hub's `docs/surface.md` names it.

Today no port tells a limit from a constraint except by its name, and the figure is carried
unevenly:

- **As typed data:**
  - number's Go and Rust;
  - iregex's Rust;
  - unicode-identifier's Python and Go;
  - bytes' `count` in all four, but not the limit.
- **In the message alone:**
  - the TypeScript and Python of most hubs;
  - Go's unexported field in datetime, http, jsonpointer and internet.
- **Nowhere:**
  - the Rust of datetime, http, jsonpointer, internet and unicode-identifier;
  - number's Python.

A limit shaped as syntax has no reason code at all in iregex's TypeScript, Python and Go, and in
the Java, whose nesting, expansion and quantity limits are told apart by their description alone.

In the Java, all eight report a length limit as `Constraint.MAX_LENGTH`, the kind of the caller's
`MIN_LENGTH`. ltr8-bytes carries the count and the limit, four libraries the limit alone, number
and iregex the figure in the message alone, and unicode-identifier none. Datetime's three bounds of
the value are syntax reasons, Punycode's length is an empty answer, and `NumberForms` throws
`ArithmeticException` past decimal128. The word "limit" is in no public API.

## The order

A port judges a limit as soon as the reader can know it, and never reads past a limit to find a
verdict. Every library is given the whole text, so its length is known first. The order is:

1. The length limit, before any character is read.
2. The syntax, with a limit met while reading, such as nesting depth, in the order the text is read.
3. A limit that needs the text read, such as number's `exponent` or iregex's expansion.
4. The constraints.

The ports give the same reason and index for the same text, by the owner's rule. So a hub pins
the order, and does not let a port choose it. ltr8-number#55 pins the first, the second and the
third for number. Each hub with a limit of the third step adds cases like it.

## The cases

The case format of 2026-12 turned down "a fourth kind of refusal, which changes every reader"
(`docs/case-format.md`). A limit reopens that. There are two ways:

- **Recommended: the version stays 2.** A limit stays `{"refused": {"constraint": "max_length"}}` in
  the case. The hub's README gains a section, `## The limits`, listing each constraint or reason
  that is a limit, with what it counts, its default and its ceiling; the checker holds the list to
  the suite. A reader maps the list onto the port's kind of refusal. No reader misreads a case, and
  none has to change before its port does.
- **A case of its own, version 3.** `{"refused": {"limit": "max_length"}}`, and a `limit` reason
  for syntax-shaped limits. A case says what it is. Every reader of every port refuses the suite
  until it is changed.

## What would change

- Every port of the eight hubs with a limit gives it a kind of its own, or a marker on its
  constraint refusal, with the figure.
- iregex's expansion and nesting, and internet's Punycode, move from syntax to limit. Each keeps its
  index where it has one.
- Each hub's README lists its limits, and `docs/surface.md` names each port's shape.
- `docs/length-limits.md` points here.

A caller sees each change, so each is a minor version, in every port together. ltr8-iregex has
released 1.0.0 in Java, TypeScript and Python, and ltr8-unicode-identifier in Java and, at 1.0.1,
TypeScript. For them a new kind is a break where a caller catches the old one. A marker on the
constraint refusal, or a subtype of it, breaks nothing. Moving iregex's syntax-shaped limits off
syntax breaks a caller that catches them as syntax, unless the limit is a subtype of the syntax
refusal there. The other six with a limit are unreleased, and can take a kind of their own before
1.0.0.

The Java session counts the hub cases a split of `max_length` would touch: about 120 in datetime,
35 in http, 47 in jsonpointer, 140 in internet, 430 in number and 78 more if `exponent` is a limit,
415 in iregex and 45 in unicode-identifier.

## For the owner

1. Whether the three kinds stand as above, with a limit told by its origin.
2. Whether a caller's maximum and the reader's limit become two options, `max_length` and `limit`.
3. Whether a bound of the value held is a limit: number's `exponent`, datetime's
   `FRACTION_LENGTH`, `MAGNITUDE` and `MONTHS_RANGE`, number's `refuse_overflow` and Punycode's
   `OVERFLOW`.
4. Whether a limit is a kind of its own or a marker on the constraint refusal. The recommendation is
   a kind of its own in the six unreleased libraries with a limit. In iregex and
   unicode-identifier, it is a subtype of the refusal it was, so that no 1.x caller breaks.
5. Whether the case format stays at version 2, with a README list, or goes to version 3.
6. Whether the order above is pinned in every hub.
