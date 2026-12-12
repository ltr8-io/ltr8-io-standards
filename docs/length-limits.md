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

| What is parsed | Default | Counted in |
|---|---|---|
| URI, IRI, URI template, a JSON Pointer as a URI fragment | 8,192 | characters of the text |
| Media type, JSON Pointer | 4,096 | characters of the text |
| Number, rational, complex, hexadecimal float | 4,300 | characters of the text; for an integer also the digits of its value, those an exponent adds among them |
| Duration, period | 64 | characters of the text |
| base64, base64url, base32, base16 | 16 MiB, 16,777,216 | octets decoded, judged from the text's length before it is read |
| Host name | 253, and 63 a label | octets as A-labels, by the standard; judged before the costlier checks |
| Host and port | 260 | characters of the text |
| Mailbox | 320 | characters of the text |

A date, a time, a date-time, an IP address, a network, an EUI and a UUID are bounded by their own
form, at 49 characters or fewer, and need no limit of this kind.

RFC 9110 section 4.1 recommends that URIs of at least 8,000 octets are supported, and the first row
holds them. A `data:` URI is often longer, so a caller that reads them sets the limit.

## In every README

A limit is a surprise to a developer who was not told of it, so each port's `README.md` documents its
own, where it says what the library refuses. It gives:

- each limit, as a table of the type, the default and what it counts;
- that it is the library's default and not the standard's, or that it is the standard's;
- what a text over it is refused for;
- an example that raises it, one a developer can paste;
- for a type with no limit of this kind, what bounds it.

A test of the port holds the figures the README states.

## What each library still has to settle

These are proposals, for each hub to rule on with its ports.

- A text over the limit is refused before anything else is judged, for one reason with one name in
  every library, `TOO_LONG`, which names no index.
- A character is a code point, so that every language gives the same answer whatever its strings
  are made of. A host that counts in another unit can admit or refuse most texts without counting.
- The functions that take no options apply the default. A parser made from options can raise it.
- What the option is called, and for ltr8-bytes how it stands beside `maxLength`, which is a
  constraint on the value.
- A read of a range is held to the length of the range.

## The two libraries already released

ltr8-iregex and ltr8-unicode-identifier are at 1.0.0 or later. A default limit in either would
refuse a text it accepts today, so it waits for a next major version. The owner has not decided it.
