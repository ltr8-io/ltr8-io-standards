# The other libraries in Python, Go and Rust

ltr8-number is in all five languages ([`number-pilot.md`](number-pilot.md)). This is what the owner
has decided for the rest, on 14 December 2026: 23 ports. Each has its repository, which holds its
licence and its rules until the port is written.

| Library | Python | Go | Rust |
|---|---|---|---|
| ltr8-unicode-identifier | to write | to write | to write |
| ltr8-iregex | released | to write | to write |
| ltr8-uuid, ltr8-bytes, ltr8-datetime, ltr8-http, ltr8-internet, ltr8-jsonpointer | to write | to write | to write |

## Who does what

- **A Sonnet agent writes a port, as far as one can**, from its hub alone and from
  [`port-setup.md`](port-setup.md). **An Opus agent that did not write it reviews it.**
- The manager reads each port after its review, and merges it when both are clean. The owner is
  given a summary of each library, and the questions that are theirs.
- `main` of each is protected once its first checks have run. Every release waits for the owner's
  word.
- A question that a hub does not answer is raised at the hub and answered there, for every port.

## The order

**One library at a time in each language**, so that each is written with what the one before it
taught. A language's next library starts when its last is reviewed and merged, and when what the
review found is in [`port-setup.md`](port-setup.md). The three languages do not wait for each other.

1. ltr8-iregex, in Go and in Rust.
2. ltr8-uuid, and then each library as its hub's guide is ready.
3. ltr8-unicode-identifier before ltr8-internet, which is built on it. It tests what ltr8-number
   could not: the host's version of Unicode, and an index in text beyond ASCII.

## The types

| Library | Python | Go | Rust |
|---|---|---|---|
| ltr8-uuid | `uuid.UUID` | the standard library's `uuid.UUID`, so it starts at Go 1.27 | the `uuid` crate's `Uuid` |
| ltr8-jsonpointer | our own | the standard library's `jsontext.Pointer`, so it starts at Go 1.27 | our own |
| ltr8-datetime: a date | our own | our own | our own |
| ltr8-datetime: a time with its offset | our own | our own | our own |
| ltr8-datetime: a date-time with its offset | our own | `time.Time` | our own |
| ltr8-datetime: a duration | our own | `time.Duration` | our own |
| ltr8-datetime: a period | our own | our own | our own |

ltr8-bytes and ltr8-http take each language's bytes and text, and small types of our own. A Go
package whose project is named as a package of the standard library that its callers also import
takes another name: `uuids`, `octets` and `httpfield`. The types of ltr8-internet are not settled,
but that each language has one for an IP address.

### ltr8-datetime

The contract reads years 0000 to 9999, nine places of a second, an offset to `±23:59` and the
unknown offset, `-00:00`. No package met all of it. These were read of, and not run: `whenever`,
`cloud.google.com/go/civil`, `jiff`, `time` and `chrono`, which its authors no longer maintain.

- **Python**: `datetime` begins at year 1 and keeps six places, and drops the rest in silence. Our
  types convert to it and from it. `to_datetime()` refuses a value that it would lose a digit or a
  year of. It answers an unknown offset as UTC, the same instant.
- **Go**: `time.Time` holds every year, place and offset. `-00:00` is kept by a `*time.Location`
  that the library exports, since `time.Time` has no unknown offset. `==` of two is not whether they
  are one instant, so the documentation names `Equal`. `time.Duration` has the contract's range
  and one value past it, -2^63, which the writer refuses.
- **Rust**: `std::time::Duration` has no negative. A conversion to a crate's types can be added
  after a release, and breaks nobody.
- **A type of our own** holds the fields as written, does not change, and cannot be made of a date
  that does not exist. `==` compares what was written, and a function beside it the instant.

### ltr8-iregex

Each port matches by its own automaton, as the three there are do, and never by the language's
regular expressions or a package of them. What the library answers is then exact, and the limits of
a host's engine are none of its own.

### ltr8-internet

A host name is judged by what ltr8-unicode-identifier answers, and ltr8-internet carries no table of
its own for it. What that library does not answer yet, as `Bidi_Class` and `General_Category` in
Rust, is added there.

## What the hubs need first

- `docs/adding-a-port.md` sends a writer to the code of the other ports and to an adapter that is
  not written. It is to send them to the contract, as ltr8-number's does.
- ltr8-unicode-identifier needs what [`unicode-identifier-ports.md`](unicode-identifier-ports.md)
  lists. It has no stated cases, and a port of it is held by the comparison with another port.
- `docs/surface.md` gains a column for each language, with the types above.
