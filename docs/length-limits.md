# The length limits

Every type of a variable length has a maximum length by default, which a caller can raise to an
upper bound and no further. A limit raised after 1.0.0 breaks no caller, and one added after it
does.

A limit protects a program whose developer set none, also from slow code that nobody has found yet.
It is no reason to leave slow code that is known.

## The 80/18/2 rule

The rule is the owner's, of December 2026:

- **The default** covers the usual text, some 80% of uses.
- **From the default to the upper bound** is some 18%, where the developer makes a conscious,
  explicit choice.
- **Past the upper bound** is the last 2%, the unusual work a developer writes a parser of their own
  for. The library does not support it, and has no way to say that there is no limit.

The upper bound is eight times the default. One that needs special code is too high: code that a
shorter text would not need, a rule for one host, or a way round a slow path. A writer who meets
that stops and flags it.

## The sizes

| What is parsed | Default | Upper bound |
|---|---:|---:|
| Number, rational, complex, hexadecimal float | 128 | 1,024 |
| URI, IRI, URI template, a JSON Pointer as a URI fragment | 8,192 | 65,536 |
| JSON Pointer | 1,024 | 8,192 |
| Media type | 1,024 | 8,192 |
| Duration, period | 64 | 512 |
| base64, base64url, base32, base16, in octets decoded | 16 MiB | 128 MiB |
| Mailbox whose domain is any `dot-atom` | 1,024 | 8,192 |
| I-Regexp pattern | 1,024 | 8,192 |
| Unicode identifier, in the parser of one | 256 | 2,048 |

A length is the number of the text's code points, in every language, by the owner's ruling of
2026-12-15, so every port refuses the same texts. A lone surrogate counts one, and so does a
surrogate pair. Where the input is octets, each well-formed character counts one, and so does each
maximal subpart of an ill-formed sequence (the Unicode Standard, section 3.9). ltr8-bytes counts the
octets decoded. The standards' own limits stay in octets, as their RFCs give them: a label's 63, a
name's 253 and a local part's 64.

A port counts only where it has to, and encodes nothing:

- A text of `n` UTF-16 units, as in Java and JavaScript, is of `n/2` to `n` code points. So one of
  at most the maximum passes, and one of more than twice it is refused, each by one comparison.
- A text of `n` octets, as in Go and Rust, is of `n/4` to `n` code points, and four times stands for
  twice.
- Only a text between is counted, and no further than the maximum, to judge it. A refusal for a
  length states the text's length, its count, and counts it to the end, once it is refused: every
  library's own refusal for a length carries the count beside the bound, but where the text is
  within the bound and the value written out broke it (`project-model.md`, A format, Refusals). A
  check that answers yes or no states nothing, and counts no further than the judgement needs.
- A text of fewer units than the `minLength` does not meet it, and one of at least twice it, or four
  times in octets, does.

The two checks are ltr8-unicode-units', `is_longer_than_code_points` and
`is_shorter_than_code_points`, named in the language's casing (`docs/unicode-units-ports.md`). Each
answers yes or no, and stops as soon as the characters left can change nothing. A format whose every
text is ASCII may compare the units first, and ask the two only of a text it is about to refuse.
Until a library moves onto ltr8-unicode-units, its own helpers stand. What a limit of code points
does to the upper bound in octets, up to 32 times a default, is the owner's to review as the
libraries take the dependency.

A host name and any other mailbox are bounded by their standards, and a date, a time, an address, a
network, an EUI and a UUID by their own form. None has an option. Two more have none:

- **A host and port** is bounded by its standards in its host alone. RFC 3986 lets the port be any
  digits, so nothing bounds its leading zeros. They take time in line with their number, and nothing
  is held of them.
- **Punycode by itself** is held to 256 code points, both read and written. The limit is the
  library's, where RFC 3492 has none, and is above the 59 that a label's 63 leave after `xn--`.
  Punycode is ASCII, so for every text that is Punycode its code points and its octets agree. A read
  and a write each take time that grows with the square of the text, and a write is refused before
  it encodes a text of more than 256 code points. The refusal has a reason of its own, as a fault of
  the text has, since there is no option to name.

A number has 128 because the longest form of each type in common use fits, an unsigned 256-bit
integer with separators the longest, at 103. A binary64 written out with no exponent, to 309 digits,
and an RSA modulus in decimal, 617 digits at 2,048 bits, take a choice. The limit bounds the work
and not the value: `1e12` is four octets, and a caller who wants no large value sets `max`. A URI
has the 8,000 octets that RFC 9110 section 4.1 recommends. An identifier has 256, set when a length
counted octets, because many languages take three octets of UTF-8 a character. Counted in code
points it is unchanged, by the owner's ruling. It counts the value after its normalization form, by
a later ruling, and a text over 8,192 code points before the form is refused as a limit
([`limits.md`](limits.md)).

A number read to an exact value, an integer or a decimal, is held to the same limit a second time,
on the digits it has when written out with no exponent. `1e-20000000` is eleven octets, and 1 added
to it took more than two seconds. A read to a binary64 or a binary32 is not, since the value has one
size.

## In every README

Each port's `README.md` documents its limits where it says what the library refuses. It gives:

- each limit, as a table of the type, the default and the upper bound, in code points;
- that they are the library's and not the standard's, or that they are the standard's;
- how a text past a limit is refused, with a message that says code points, and how that is told
  from a text that is malformed;
- an example that raises the default, one a developer can paste;
- that the library does not read a text past the upper bound, which takes a parser of one's own;
- for a type with no option, what bounds it;
- whether a write is limited: a format's write is held to the format's length bounds
  (`project-model.md`, A format, The writes), which on 2026-12-27 only the Java has; a port that
  still has a parser and a separate writer does not limit the writer, where it may write a text
  longer than a read admits.

A test of the port holds the figures the README states.

## The design

1. **The options are `minLength` and `maxLength`**, the names of TSON's `text_type`. Each is
   optional, and `maxLength` alone has a default. There is no fixed `length`, which would be of
   characters and need code points counted. ltr8-bytes is apart: its options count the value's
   octets, so it has a `length`, and its `maxLength` may be 0.
2. **Options that admit nothing are refused**: a `maxLength` above the upper bound, and a
   `minLength` above the `maxLength`, set or by default. The upper bound is the option's ceiling,
   and no limit: a text past a `maxLength` at its ceiling is refused for `MAX_LENGTH`, a constraint
   like any other, and a caller tells it by the figure. Every format with a `maxLength` is to
   answer its ceiling, `maxLengthCeiling()` in the Java ([`limits.md`](limits.md), The limits).
3. **A length is refused as a constraint**, naming the option and no index, and not as a syntax
   error: the text is not malformed, the library declines it. Where a read answers empty for a
   refused text, an entry point tells the two apart, and the README names it. A standard's own
   limits stay faults of the text, as a label past 63 octets is.
4. **Lengths are judged first**, before the text is parsed, `minLength` first. A length counts
   code points, so a port whose text is octets or UTF-16 units judges it from the text's size where
   the size settles it, and counts the code points where it does not: a text of more than four
   times the `maxLength` in octets, or twice it in UTF-16 units, is refused unread, and one between
   is counted. The one exception is the digits an exponent adds to an integer or an exact decimal,
   which are judged before the value is built. ltr8-bytes counts the octets its text would decode to from the text's size, and
   so judges them first too.
5. **Every read has a limit**, a port's leading zeros apart. A library that reads through functions
   without options, or through a grammar, gains the option there. A read of a range is held to the
   range's length. A scan that finds where a number ends in a larger text has none: it builds
   nothing, and its time is linear. Building a value from a program's own parts has none, nor has
   writing one, Punycode apart: a limit is on a text that is read.
