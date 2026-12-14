# The length limits

Every type of a variable length has a maximum length by default, which a caller can override. The
owner decided this in December 2026, before any of the seven libraries it covers was released. A
limit raised or removed after 1.0.0 breaks no caller, and one added after it does.

A limit protects a program whose developer set none, also from slow code that nobody has found yet.
It is no reason to leave slow code that is known. Each is set where a longer text is almost
certainly a mistake or an attack, and not where it covers the usual text. A developer who needs
more, a base64 text of 1 GB say, knows it and asks for it.

## The defaults

The sizes may still move by what the TSON implementations and the hubs find.

A text's length is its length as the port is given it: `String.length()`, `.length`, the octets of
an input of octets. Nothing is counted or converted. The shared contract keeps a case from turning
on the unit.

| What is parsed | Default | Counted in |
|---|---|---|
| URI, IRI, URI template, a JSON Pointer as a URI fragment | 8,192 | the text's length |
| Media type, JSON Pointer | 4,096 | the text's length |
| Number, rational, complex, hexadecimal float | 128 | the text's length; for an integer also the digits of its value, those an exponent adds among them |
| Duration, period | 64 | the text's length |
| base64, base64url, base32, base16 | 16 MiB, 16,777,216 | octets decoded, judged from the text's length before it is read |
| Host name | 253, and 63 a label | octets as A-labels, by the standard; judged before the costlier checks |
| Host and port | 260 | the text's length |
| Mailbox | 64 before the `@`, and the host name's after it | octets, by the standard |
| Mailbox whose domain is any `dot-atom` | 1,024 | the text's length |

A date, a time, a date-time, an IP address, a network, an EUI and a UUID are bounded by their own
form, at 49 characters or fewer, and need no limit of this kind.

A number has 128 because the longest form of each type in common use fits. A signed 64-bit integer
is at most 20 characters, the shortest text of a binary64 about 25, a decimal128 about 42, and an
unsigned 256-bit integer 78 digits, 103 characters with a separator every three. What does not fit,
and needs the option, is a large binary64 written out with no exponent, to 309 digits, an RSA
modulus in decimal, 617 digits at 2,048 bits, and 256 bits in binary. The limit bounds the work and
the size of a text, and not the value: `1e12` is four characters, and a caller who wants no large
value sets `max`.

RFC 9110 section 4.1 recommends that URIs of at least 8,000 octets are supported, and the first row
holds them. A `data:` URI is often longer, so a caller that reads them sets the limit.

## In every README

A limit is a surprise to a developer who was not told of it, so each port's `README.md` documents
its own, where it says what the library refuses. It gives:

- each limit, as a table of the type, the default and what it counts;
- that it is the library's default and not the standard's, or that it is the standard's;
- how a text over it is refused, and how that is told from a text that is malformed;
- an example that raises it, one a developer can paste;
- for a type with no limit of this kind, what bounds it.

A test of the port holds the figures the README states.

## The design

Proposed to each hub, after both TSON implementations said what a limit does to them. Both read a
number as text where the library answers nothing for it, so a limit that looked like any other
refusal made a string of a number of 5,000 digits, and said nothing.

1. **A limit is told apart from a fault.** A text over a default is not malformed: the library
   declines it. It is refused as a constraint is, naming the option and the limit, and not as a
   syntax error with one more reason. So no syntax reason is added, and no `index` becomes optional.
2. **The standard's own limits stay what they are.** A host name past 253 octets keeps
   `NAME_TOO_LONG`, and a label past 63 `LABEL_TOO_LONG`. They are faults of the text, and no option
   raises them.
3. **A read that answers nothing can be asked why.** Wherever a read answers empty for a refused
   text, the library has an entry point that tells a text over a limit from one that is not of the
   form, and the README says so beside the limits. The length of the text does not tell it: `1e128`,
   five characters, is an integer over ltr8-number's limit. A caller who wants the form of a longer
   `number`, and not the reason, asks ltr8-number's scan, which has no limit.
4. **The limit is judged first**, before any character is read for its form. The one exception is
   the digits an exponent adds to an integer, which are judged before the value is built.
5. **Every read has a limit, and every limit has an override**, with a way to say that there is
   none. A library that reads through functions without options, or through a grammar, gains the
   option there: a caller who needs another limit is not left without a way. A scan of a number is
   the exception (7).
6. **A `length` replaces the default, and a `minLength` does not.** A caller who sets a `length` has
   said how long the text is, and is never refused for a maximum nobody gave. A `minLength` above
   the default admits nothing, so no parser is made, and needs a `maxLength` with it. A number's
   bounds are not lengths: a `min` of 5,000 digits builds a parser, and the limit on the text stays.
7. **A read of a range is held to the length of the range.** A scan that finds where a number ends
   in a larger text has no limit: it builds nothing, and its time is linear.

The option is `maxLength`, and the two beside it `minLength` and `length`: the names are TSON's own,
its `text_type`'s. ltr8-number has the three, judged on the text. ltr8-bytes has them of the value,
and there the limit is the default of its `maxLength`. A case states a limit, and that there is
none, as [`case-format.md`](case-format.md) says.

A processor with a policy of its own, as TSON has, sets these limits from it.

## The two libraries already released

ltr8-iregex and ltr8-unicode-identifier are at 1.0.0 or later. A default limit in either would
refuse a text it accepts today, so it waits for a next major version. The owner has not decided it.
