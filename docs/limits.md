# A limit is its own kind of refusal

The owner's rule, of 2026-12-16. He asked for it through the Java session, so that TSON can
report a limit as Part 1 section 9.1's `LIMIT_EXCEEDED` and never as an invalid text, and ruled
each part of it that day. It rests on a survey of every hub and of the TypeScript, Python, Go and
Rust ports at their `main` of 2026-12-16, and on the Java session's review of the Java ports at
theirs.

## The test

The owner's test asks what the one who receives a refusal must do: "can they move the constraint
to fit the value or do they need a different way to store the value. A constraint is movable and a
limit is not."

| What the receiver must do | Kind |
|---|---|
| Change the text, or set an option that changes what the grammar reads, a bound on a run it reads among them | Syntax |
| Move an option that bounds or judges what was read | Constraint |
| Store the value another way, or use another reader | Limit |

The first row's option is by the owner's rule of 2026-12-22 (`project-model.md`, Options). An
option that changes which characters the grammar reads gives a syntax refusal, with a reason and an
index: ltr8-number refuses `.5` for its syntax where `allow_leading_point` is off. So does a bound
on a run the grammar reads, by the owner's ruling of the same day on ltr8-io/ltr8-number#72: under
a `max_integer_digits` of 15, proposed there, the sixteenth digit is refused for its syntax. A
constraint is what the other options move: the text's length, a bound on the value, a set, and an
option that judges the value read, as `refuse_overflow` does.

A standard's own bound is syntax, or a constraint as its hub has it, since no conforming reader
admits a text past it: a DNS label's 63 octets, a host name's 253, a local part's 64, a media
type's `TYPE_LENGTH` of 127, a UUID's 36, 32 or 38 characters by its form, and Punycode's
`OVERFLOW`, which RFC 3492 sets.

The test depends on who receives the refusal, and each layer applies it from where it stands. TSON
sets number's `max_length` from its own policy, so to TSON a refusal for it is a constraint that it
chose and can move. A document's author cannot move it, so TSON reports it to the author as
`LIMIT_EXCEEDED`. TSON tells which of its own settings refused a text by the figure the refusal
carries. Where a schema's facet and TSON's policy feed one option, as in ltr8-bytes, it compares
the figure with both. So every port carries the figure as data.

## The limits

A bound no option moves is a limit. These eleven are the limits, by the owner's rulings. A port that
finds one of them wrong, or a limit missing, says so to its hub.

| Hub | Limit | It holds | Bound | Reported today as | Cases |
|---|---|---|---|---|---:|
| number | `exponent` | a decimal's leading digit's exponent, decimal128's | -6,176..6,144 | constraint | 78 |
| number | `RANGE` | an `int64` | -2^63..2^63 - 1 | syntax | 52 |
| datetime | `MAGNITUDE` | a duration's nanoseconds in a signed 64-bit count | 2^63 - 1 either side of zero | syntax | 21 |
| datetime | `MONTHS_RANGE` | a period's months in a signed 32-bit count | -2^31..2^31 - 1 | syntax | 14 |
| datetime | `FRACTION_LENGTH` | a fraction of a second in nanoseconds | nine digits | syntax | 25 |
| iregex | expansion | what a pattern expands to | 200,000 instructions | syntax | 449 |
| iregex | nesting | groups open at once | 1,000 | syntax | 35 |
| iregex | a quantifier's count | its figure | 2^31 - 1 | syntax | 33 |
| internet | Punycode | a text read or written | 256 code points | syntax, `TOO_LONG` | 21 |
| unicode-identifier | `INPUT_LENGTH` | a text before its form, the input ceiling | 8,192 code points | none: a new rule | 32 |
| unicode-identifier | `MARKS_IN_A_ROW` | marks in a row, counted in the text as written, before its form | 30 | none: a new rule | 105 |

The cases are those of each hub's `main` of 2026-12-16 whose refusal is the limit's. The first nine
hold 728. The tenth came with its rule, the owner's of the same day, that a parser of identifiers
counts `min_length` and `max_length` on the value after its form, and refuses a text over 8,192 code
points before the form is put on it. The eleventh came with the owner's ruling of the same day that
a parser of identifiers refuses more than 30 marks in a row, as written, before the form, so that
the form's reordering is bounded (ltr8-io/ltr8-unicode-identifier#34, #75). Their cases are those
of the hub's `main` after #75.

Two things found on 2026-12-31 are to be settled, and are not counted above. ltr8-number has a limit
this table does not list, `WIDTH`, in its Java, its Go and its Rust: a read to a 32-bit float
through a float format of binary64 width refuses a value no 32-bit float holds exactly, with the
bound 32 and the index the number's first character. The TypeScript and the Python have no such
read. The hub's `docs/surface.md` and `docs/differences.md` state it. The suite's list of limits
does not, and whether it is to is open. The order is not pinned (The order), and the ports still
give the same reason for the same text. Every limit is judged before the bounds in every port that
has the read, but the Go's `WIDTH`, which is judged after them: under a `max` of 0.05, `0.1` is
refused for `WIDTH` in the Java and the Rust, and for the constraint `MAX` in the Go. No case states
it. Whether the Go is to change is the owner's. And ltr8-internet's Java has `HostParserException`,
a sealed base over one kind, `HostSyntaxException`, against the ruling that a family with one kind
has no base (What a port answers).

A period past datetime's range carries the bound it passed as its figure, 2^31 - 1 above zero and
-2^31 below it, in every port (ltr8-datetime's `docs/differences.md`, The figure of `MONTHS_RANGE`
below the range). A duration's bound is of its magnitude, 2^63 - 1 nanoseconds either side of
zero (the hub's `conformance/cases/README.md`), and a duration past it carries that figure of
either sign.

`refuse_overflow` is a constraint, by the owner's ruling: the caller turns it off, and the float
read answers an infinity. Today its refusal is `RANGE`, the limit's reason, in 109 cases. By the
owner's ruling it is refused as the constraint `refuse_overflow`, as every other constraint is
named for its option, so that `RANGE` is the limit alone; the 109 cases are rewritten.

ltr8-uuid and ltr8-unicode-units have no limit. ltr8-jsonpointer's array index past 2^53 - 1 is no
refusal: the token is read, with no value.

`max_length` is a constraint, as every port reports it today. A caller raises it up to its
ceiling, eight times the default (`docs/length-limits.md`), and a ceiling past that is refused when
the parser is built, as `{"options": true}`. A ceiling bounds an option, and a limit is a bound no
option names. So a text over a `max_length` set at the ceiling is refused for `MAX_LENGTH`, a
constraint like any other, though it can be moved no further and to its receiver is a limit. The
refusal does not say so. A receiver tells it by the figure, which equals the ceiling. Every format
with a `max_length` is to answer its ceiling, `maxLengthCeiling()` in the Java, the largest
`max_length` its builder takes, so that a receiver compares the figure with the format and not with
a number copied from the hub's README. No empty limit kind is added for it. This is the manager's
recommendation, to which the owner answered on 2026-12-31 "yes.. go ahed."

## What a port answers

The owner's direction for the shape, of 2026-12-16, in the Java:

```java
public sealed abstract class MediaTypeParserException extends IllegalArgumentException
        permits MediaTypeSyntaxException, MediaTypeConstraintException { … }
```

- **Each library has a sealed base,** which permits only the kinds it throws. A caller catches the
  base and switches over it, checked for completeness with no `default`, or catches
  `IllegalArgumentException` as today.
- **A library or a family with a single kind of refusal has no base,** by the owner's ruling, and
  gains one when a second kind arrives, which breaks no source and no binary. ltr8-unicode-units,
  whose `Utf8SyntaxException` is its one kind, stays as it is, and so does internet's MAC address
  family.
- **The base is named after the parser that throws it,** `XParserException`, by the owner's ruling:
  `BytesParserException`, `MediaTypeParserException`, `JsonPointerParserException`,
  `UuidParserException`, `NumberParserException`, `IRegexParserException` and
  `IdentifierParserException`. A library with several families has a base for each family that
  shares a syntax exception, named after its parser, or after the family where two parsers share
  one. ltr8-datetime has `DateTimeParserException` over its date, time and date-time refusals, its
  near-clash with `java.time.format.DateTimeParseException` accepted, and `SpanParserException`
  over its duration and period refusals.
- **No kind is renamed.** `XSyntaxException` and `XConstraintException` keep their names, and a
  superclass put between them and `IllegalArgumentException` breaks no source and no binary where
  the kind already extended `IllegalArgumentException`. ltr8-iregex's `IRegexSyntaxException`
  extended `RuntimeException` at 1.0.0, so its move under `IllegalArgumentException` at 1.1 stops
  two catches from compiling: a `catch (IllegalArgumentException)` before a
  `catch (IRegexSyntaxException)`, and a multi-catch of the two. Its `CHANGELOG.md` says so.
  "Constraint" keeps one meaning: an option the caller can move that bounds or judges what was
  read. An option that changes what the grammar reads gives a syntax refusal, a bound on a run it
  reads among them (The test).
- **A library with a limit adds `XLimitException`,** with an enum of its limits and the figure as
  data: number, datetime, iregex, internet and unicode-identifier. The five others add no empty
  class. In those five,
  the refusal function a caller gives a parser's builder gains `limit(text, from, to, limit,
  bound, index)`. A limit refusal carries its index, as the cases state one. Every `limit` hook, of
  a read and of a write, is handed the limit, its figure and an index, -1 or absent where the limit
  names no place: the manager's recommendation, to which the owner answered on 2026-12-31
  "yes.. go ahed."
- **The figure is `bound()`,** and -1 where there is none, by the owner's ruling of 2026-12-16. On a
  limit refusal it is the limit's figure. On a constraint refusal it is the figure of the option
  that was broken, wherever that figure is a whole number: a length, by `min_length` or
  `max_length`, with the count beside it; a count of fraction digits or of integer digits; a port; a
  prefix's length; a template's level; a count of seconds; a size's bits. It is -1, as `index()`
  answers where it names no position, for a constraint with no such figure: a set, as of types,
  suffixes, schemes, versions or variants, or a network within or excluding, and a bound held in the
  value's own type, as a date, a time, a duration, a period, a decimal, a big integer, a double or a
  rational. A port whose refusal can hold that bound in the value's own type may carry it there, as
  the Rust of ltr8-datetime does (`DateTimeBound`, `SpanBound`), since it is the format's option and
  nothing of the text: the manager's reading. The hook of the same constraint is handed the same
  figure. The library's own refusal carries every figure its hook is handed that is the format's,
  and of the text an index and a length's count alone: never a figure read from the text, as a port,
  a prefix's length or a level read, nor the value. Until 2026-12-31 this note gave a constraint's
  `bound()` as a length's alone, and said that a value's bound, a port, a prefix or a template's
  level answers -1. Its widening is the manager's recommendation, to which the owner answered on
  2026-12-31 "yes.. go ahed." The refusal functions name the parameter `bound`. Each port uses its
  own idiom's none: `None` in Python and Rust, -1 in Go to match its index.
- **A new kind is a change a caller sees.** A library that gains its first limit, or any new kind,
  breaks a switch checked for completeness. Each library's rule that a minor version may add a
  reason, and that a caller keeps a default arm, gains a sentence saying so.
- **ltr8-iregex moves its limits at 1.1,** by the owner's ruling, a minor version with a break he
  accepts. Its expansion, nesting and quantity limits move from syntax to its limit kind, with no
  subtype of syntax between.
- **Every port has the same kinds in its own idiom:** an exception hierarchy in Python and in
  TypeScript, the targets of `errors.As` in Go, an enum with a variant for each kind in Rust.
- **Every limit and every `max_length` refusal carries its figure as data.** The figure is the
  bound, not anything of the input, by the rule of 2026-12-15. A refusal for a length carries the
  count beside it, the text's length in the unit the format counts, a number that holds nothing of
  the text: every library's own, by the owner on 2026-12-27, and none where the text is within the
  bound and the value written out broke it (`project-model.md`, A format, Refusals). ltr8-bytes'
  `count` stays. Each hub's `docs/surface.md` names each port's shape.

Today the figure is carried unevenly. By the survey and the Java session's review:

- **As typed data:**
  - number's Go and Rust;
  - iregex's Rust;
  - unicode-identifier's Python and Go;
  - four of the Java ports;
  - ltr8-bytes' `count` in every port, and its limit in the Java.
- **In the message alone:**
  - the TypeScript and Python of most hubs;
  - Go's unexported field in datetime, http, jsonpointer and internet;
  - number's and iregex's Java.
- **Nowhere:**
  - the Rust of datetime, http, jsonpointer, internet and unicode-identifier;
  - number's Python;
  - unicode-identifier's Java.

iregex's limits have no reason code in its TypeScript, Python, Go or Java, which tell them by their
description alone. Its Rust has `TooManyStates`, `NestedTooDeeply` and `QuantityTooLarge`.
Internet's Punycode, written, was an empty answer in the Java and the TypeScript and a plain
`ValueError` in the Python. Every port of ltr8-internet now refuses Punycode past 256 code points
as a limit, read and written, with the figure, the Java and the TypeScript on their `main` and in
no release (ltr8-io/ltr8-internet#79).

## The order

The order is not pinned, by the owner's ruling: a port judges whatever it can judge first. Every
read answers its first refusal and no other, and none collects them. A port never reads past a
limit to find a verdict.

The ports still give the same reason and index for the same text, and where a text has more than
one fault, the hub's case states which. A port that finds the stated refusal harder or slower to
reach than another pushes back, by the owner's ruling, and the hub changes the case where the
port is right. Every port judges `max_length` first today, since it is the cheapest judgement, and
ltr8-number#55's cases, which every port passes, stay.

## The cases

By the owner's ruling, the limits change no version of the case format, and no case changes but
the 109 of `refuse_overflow`. The limits are the same in every port, since each library sets them
and none follows the host. A limit's case keeps its refusal as it is, a reason or a constraint.
Each hub's README gains a section, `## The limits`, which lists each reason or constraint that is
a limit, what it holds and its bound, and the ceiling of each `max_length`; the checker holds the
list to the suite. A reader maps the list onto its port's kind of refusal. A key of the limit's
own would have every reader of every port refuse the suite until it is changed, and says nothing
the list does not. Version 3 of the case format, of ltr8-io/ltr8-io-standards#102, adds to a
refusal for a length its `count`, the one figure a case cannot otherwise hold, and still gives a
limit no key: its bound is the figure of the hub's list.

## What would change

- The 728 cases above become limits by their hub's list, and none of them is rewritten.
- number's 109 cases of `refuse_overflow` are refused as that constraint.
- Every port of every library gains its sealed base, or its idiom's like.
- The ports of number, datetime, iregex, internet and unicode-identifier give each limit its kind
  and its figure.
- Every port carries the figure of a `max_length` refusal as data, where today it does not.
- Each hub's README lists its limits, and `docs/surface.md` names each port's shape.
- `docs/length-limits.md` points here.

A caller sees each change, so each is a minor version, in every port together.

## The rulings

The owner ruled each part on 2026-12-16:

- the test, by the remedy its receiver needs;
- the nine limits above, which implementers question where they find one wrong or one missing, and
  the tenth, unicode-identifier's input ceiling, and the eleventh, its marks in a row;
- `refuse_overflow` a constraint of its own name, and `RANGE` for an `int64` a limit;
- a sealed base for each library, and a limit kind in each that has a limit;
- the base named `XParserException`, after its parser, in every library, one base for each family
  that shares a syntax exception, and none where there is one kind;
- the figure's accessor `bound()`, -1 where there is none;
- ltr8-iregex's limits moved at 1.1;
- the order not pinned, with a port pushing back on a case that states the harder refusal;
- the case format at version 2, with each hub's README listing its limits.
