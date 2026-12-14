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

A length is the number of octets of the text's UTF-8, in every language, so every port refuses the
same texts. The limit protects memory and time, and octets measure them alike in every language. A
lone surrogate, which has no UTF-8, counts three. Where the input is octets, the length is their
number. ltr8-bytes counts the octets decoded.

A port whose strings are not UTF-8 counts only where it has to, and encodes nothing:

- A text of `n` UTF-16 units, as in Java and JavaScript, is of `n` to `3n` octets. So one of more
  units than the maximum is refused, and one of at most a third of it passes, each by one
  comparison.
- A text of `n` code points, as in Python, is of `n` to `4n` octets, and a quarter stands for the
  third.
- Only a text between is counted, and no further than the maximum.
- A text of as many units as the `minLength` meets it, and one of fewer than a third of it, or a
  quarter, does not.

Every port whose strings are not UTF-8 has the same two checks, in a file of their own and not
public: `isLongerThan(text, from, to, maxBytes)` and `isShorterThan(text, from, to, minBytes)`,
named in the language's casing. Each answers yes or no, and stops as soon as the characters left can
change nothing. Neither is made from the other, and nothing answers the length itself. A format
whose every text is ASCII may compare the units first, and ask the two only of a text it is about to
refuse.

A host name and any other mailbox are bounded by their standards, and a date, a time, an address, a
network, an EUI and a UUID by their own form. None has an option. Two more have none:

- **A host and port** is bounded by its standards in its host alone. RFC 3986 lets the port be any
  digits, so nothing bounds its leading zeros. They take time in line with their number, and nothing
  is held of them.
- **Punycode by itself** is held to 256 octets, both read and written. The limit is the library's,
  where RFC 3492 has none, and is above the 59 that a label's 63 leave after `xn--`. A read and a
  write each take time that grows with the square of the text, and a write is refused before it
  encodes a text of more than 256 code points. The refusal has a reason of its own, as a fault of
  the text has, since there is no option to name.

A number has 128 because the longest form of each type in common use fits, an unsigned 256-bit
integer with separators the longest, at 103. A binary64 written out with no exponent, to 309 digits,
and an RSA modulus in decimal, 617 digits at 2,048 bits, take a choice. The limit bounds the work
and not the value: `1e12` is four octets, and a caller who wants no large value sets `max`. A URI
has the 8,000 octets that RFC 9110 section 4.1 recommends. An identifier has 256 because many
languages take three octets of UTF-8 a character.

A number read to an exact value, an integer or a decimal, is held to the same limit a second time,
on the digits it has when written out with no exponent. `1e-20000000` is eleven octets, and 1 added
to it took more than two seconds. A read to a binary64 or a binary32 is not, since the value has one
size.

## In every README

Each port's `README.md` documents its limits where it says what the library refuses. It gives:

- each limit, as a table of the type, the default and the upper bound, in octets of UTF-8;
- that they are the library's and not the standard's, or that they are the standard's;
- how a text past a limit is refused, with a message that says octets of UTF-8, and how that is told
  from a text that is malformed;
- an example that raises the default, one a developer can paste;
- that the library does not read a text past the upper bound, which takes a parser of one's own;
- for a type with no option, what bounds it;
- that a writer is not limited, where it may write a text longer than a read admits.

A test of the port holds the figures the README states.

## The design

1. **The options are `minLength` and `maxLength`**, the names of TSON's `text_type`. Each is
   optional, and `maxLength` alone has a default. There is no fixed `length`, which would be of
   characters and need code points counted. ltr8-bytes is apart: its options count the value's
   octets, so it has a `length`, and its `maxLength` may be 0.
2. **Options that admit nothing are refused**: a `maxLength` above the upper bound, and a
   `minLength` above the `maxLength`, set or by default.
3. **A length is refused as a constraint**, naming the option and no index, and not as a syntax
   error: the text is not malformed, the library declines it. Where a read answers empty for a
   refused text, an entry point tells the two apart, and the README names it. A standard's own
   limits stay faults of the text, as a label past 63 octets is.
4. **Lengths are judged first**, before any character is read, `minLength` first. The one exception
   is the digits an exponent adds to an integer or an exact decimal, which are judged before the
   value is built. ltr8-bytes counts the octets its text would decode to from the text's size, and
   so judges them first too.
5. **Every read has a limit**, a port's leading zeros apart. A library that reads through functions
   without options, or through a grammar, gains the option there. A read of a range is held to the
   range's length. A scan that finds where a number ends in a larger text has none: it builds
   nothing, and its time is linear. Building a value from a program's own parts has none, nor has
   writing one, Punycode apart: a limit is on a text that is read.
