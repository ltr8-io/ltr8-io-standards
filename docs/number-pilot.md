# ltr8-number in three more languages: the pilot's design

**Done.** All three ports are written, reviewed and merged, and nothing is released. What follows is
the design as the owner approved it. The other libraries are in
[`new-languages.md`](new-languages.md).

ltr8-number was in Java and TypeScript. This added Rust, Go and Python, one port each, to learn what
a port in each language takes before the other libraries follow. `number` suits it: 4,173 stated
cases, text that is all ASCII, and the hardest question a language brings, which is how it holds a
value. C# comes later, by the owner's word, and nothing here waits for it.

It is done before `number` 1.0.0. A port written from the contract alone shows where the contract
is unclear, and a correction is free until then.

## What each language gives

Checked on Go 1.27.5, Rust 1.100.1 and Python 3.13.

| Value | Rust | Go | Python |
|---|---|---|---|
| `int64` | `i64` | `int64` | `int`, held to 64 bits |
| `integer`, to 1,024 digits | `num-bigint`'s `BigInt` | `*big.Int` | `int` |
| `decimal`, exact | `bigdecimal`'s `BigDecimal` | **our own** | `decimal.Decimal` |
| An exact fraction | **our own** | `*big.Rat` | `fractions.Fraction` |
| `binary64` | `f64` | `float64` | `float` |
| `binary32` | `f32` | `float32` | `float`, rounded once |
| Reads a hexadecimal float | no | yes | yes |

- **The port judges the text itself, in every language.** A platform's own parser is used only to
  make a value of text already judged. Rust's reads `1e400` as infinity and not as an error, for
  one.
- Rust's `integer` and `decimal` come from crates (decision 1).
- An exact decimal of our own is a whole number and a power of ten, as the TypeScript has.

## The decisions

Each has a recommendation, and is the owner's.

### 1. Rust has no type for a large or an exact number

**Decided: `bigdecimal`, and it alone.** The owner relaxed, for Rust, the rule that a library
depends on the ltr8 family alone. Its `BigDecimal` is `decimal`, and the `BigInt` of `num-bigint`,
which it brings, is `integer`. It holds any number of digits, and an exponent of 64 bits.

- `rust_decimal` holds 28 digits. It refuses 30 digits, a 256-bit integer and `1e30`, which the
  default limit of 128 digits admits. A read to its type waits until somebody asks for one.
- The crates' types are part of our interface, so a breaking version of one is a breaking version
  of ours. `num-bigint` is at 0.5 and `bigdecimal` still takes 0.4, whose `BigInt` is another
  type. The port gives the caller the one that `bigdecimal` uses.

### 2. How a refusal reaches the caller

The reason, the index and the constraint are the same everywhere. How they arrive is the
language's. A reader who knows each language reviewed its row, and the table is what they
recommend.

| Language | A read that refuses | Options that are refused | A yes or no alone |
|---|---|---|---|
| Rust | `Result<T, NumberError>`: one enum, `Syntax { reason, index }` or `Constraint { constraint }` | `BuildError` | `.is_ok()`, the language's |
| Go | `(T, error)`: `*ParseError` or `*ConstraintError` | an ordinary `error` | `Valid`, on the grammar |
| Python | raises `NumberSyntaxError` or `NumberConstraintError`, each a `NumberError`, which is a `ValueError` | `ValueError`, or `TypeError` for a wrong type | `is_valid`, on the grammar |

- **Rust**: the error, its variants and its enums are `#[non_exhaustive]`. Without it, a new
  reason breaks every caller.
- **Go**: it is `ParseError` and not `SyntaxError`, since it carries `RANGE` too, which no Go
  reader calls a fault of syntax.
- **Python**: the exceptions pickle. One that does not breaks the whole pool when a worker process
  raises it. `try_parse` answers `None`, as `re.match` does, for a caller who wants no exception.

Go and Rust raise no exception, so the family's rule becomes a typed refusal in them.

### 3. What a text is, and reading part of a larger one

| Language | Takes | A part of a larger text, without a copy | An index counts |
|---|---|---|---|
| Rust | `&T` where `T: AsRef<[u8]> + ?Sized`: text or bytes, borrowed | a slice, `&text[4..12]` | bytes, from the slice's start |
| Go | `string` | a slice, `text[4:12]` | bytes, from the slice's start |
| Python | `str` | `pos` and `endpos`, as `re.Pattern.match` takes | code points, from the whole text's start |

- **Rust** borrows the text. Taken by value, a `String` is gone once it is read, and a form has to
  copy its parts.
- **Go** has plain methods and no generic one. A generic method satisfies no interface, so a
  caller could put nothing in a parser's place in a test, and it was no faster. A caller who holds
  bytes writes `string(b)`, which allocated nothing for a short number. A method for bytes can be
  added later.
- **Python** copies a slice. Each number `scan` finds would copy the rest of the document: 2.2 s
  over 1.6 million characters, where `pos` took 0.06 s.

For `number` the unit of an index makes no difference: no index in the suite is past a character
beyond ASCII. It will for the Unicode libraries, and this pilot does not test it.

### 4. The oldest version each supports

| Language | Oldest | Why |
|---|---|---|
| Rust | 1.85 | The first with the 2024 edition |
| Go | 1.26 | With 1.27, the two releases that Go supports |
| Python | 3.11 | As `ltr8-iregex` |

The owner agreed to this table. The oldest version matters more to the Unicode libraries, since the
version of Unicode comes with the language's: [`unicode-identifier-ports.md`](unicode-identifier-ports.md)
has what was found for the first of them.

### 5. Names

| Language | Repository | Package | In code |
|---|---|---|---|
| Rust | `ltr8-number-rust` | `ltr8-number` on crates.io | `use ltr8_number::NumberGrammar;` |
| Go | `ltr8-number-go` | `ltr8.io/number`, moved from `github.com/ltr8-io/ltr8-number-go` before any tag | `import "ltr8.io/number"` |
| Python | `ltr8-number-python` | `ltr8-number` on PyPI | `from ltr8.number import NumberGrammar` |

**Recommended as it stands.** Go's import path is the repository's address, and it is permanent.
The other way is an address on our own site, such as `ltr8.io/number`, which reads better and has
to be kept working for as long as anyone builds with it. crates.io held no `ltr8-number` on 14
December 2026, and nothing is reserved there. No other registry has been asked.

### 6. Go and a version 2

Go writes the major version in the import path: 2.0.0 is `ltr8-number-go/v2`. The family has one
version for a library in every language, so a 2.0.0 that only the TypeScript needed would have
every Go caller edit their imports.

**Recommended: accept it, and keep the one version.** A 2.0.0 is rare by intent, and the number
means the same behaviour in every language.

## What the reviews settle for the writers

**Rust**

- One read, generic over its result: `parser.parse::<BigDecimal>(text)`. `bigdecimal` is not at
  1.0, and its next version is on the way. A new version, or `rust_decimal`, is then one more type
  to read to, and no breaking change of ours. The crate is re-exported.
- The builders are `const`, so a grammar can be a constant. It is `no_std`. There is no `serde`
  until somebody asks.
- Hashing a `BigDecimal` writes out its zeros: `1e200000000`, eleven characters, took 200 MB. The
  hub now holds an exact decimal to `maxLength` as if it were written out, so no such value is read.
- Rust's text cannot hold a lone surrogate, so the port declares that it lacks `lone_surrogates`.
  Seven cases are not asked.

**Go**

- Options are structs, `GrammarOptions` and `ParserOptions`. A 0 is "not set", as everywhere in
  Go, where the suite refuses a `max_length` of 0. That is a difference on purpose, for the hub to
  state, over ten cases.
- `Decimal` is our own: immutable, compared by `Cmp`, and written to text and JSON from the first
  version, since adding JSON later would change what a caller's program writes.
- A `*big.Int` is never shared, since a caller can change one.

**Python**

- Every option is by keyword. A bound is an `int` or a `Decimal`. A `float` is refused, since
  `0.3` is not three tenths, and so is a `bool`.
- A number of many digits is read in parts of 640, as a process may lower Python's own limit on
  `int(text)` to that. `Decimal` is no way round it: where Python is built without the one in C, the
  one in Python has the same limit.
- `multiple_of` is judged in integers, since `Decimal` rounds to 28 digits when it divides.
- An exact complex number is our own, since Python's `complex` is of floats.
- A 32-bit Python needs no statement. An exponent of a `Decimal` stops at 425,000,000 there, and the
  hub's limits stop far below it: a value at 1,024 digits written out, and a bound at an exponent of
  8,192. The port has not been run on one.

## How it reads

The same text, grammar and limit in each. The names are proposals.

```rust
let grammar = NumberGrammar::builder().allow_separators(true).max_length(256).build()?;
let parser = NumberParser::builder(grammar).min(0).build()?;
let count: i64 = parser.parse("1_000")?;
let price = parser.parse::<BigDecimal>("1.50")?;
```

```go
grammar, err := number.NewGrammar(number.GrammarOptions{AllowSeparators: true, MaxLength: 256})
parser, err := number.NewParser(grammar, number.ParserOptions{Min: new(number.NewDecimal(0, 0))})
count, err := parser.ParseInt64("1_000")
```

```python
grammar = NumberGrammar(allow_separators=True, max_length=256)
parser = NumberParser(grammar, min=0)
count = parser.parse_int64("1_000")
count = parser.parse_int64(document, 6, 11)
```

Options that make no grammar or parser are refused when it is made, in each.

## How it is done

1. **The order is Rust, Go, Python.** Rust differs most from what there is, so it shows the most.
   Python is last, since `ltr8-iregex` has a port to copy.
2. **Each is written from the hub alone**: the contract, `docs/surface.md` and the cases. Its
   writer does not read the Java or the TypeScript. A question the hub does not answer is raised
   at the hub and answered there, for every port.
3. **A port is done when** it passes every case of the hub, but those it declares with the hub's
   agreement, its CI is green on its oldest and newest versions, and the owner has reviewed it.
4. **What is written down as it goes**: each question the hub did not answer, what had to be our
   own, the size and the speed, and what another port in that language would do the same.
5. **What it leaves** is a section for each language in `port-setup.md`: the files, the build, the
   checks, CI and the release.
6. **Then `unicode-identifier` in the same languages**, before the rest is automated. It tests
   what `number` cannot: the host's version of Unicode, and an index in text beyond ASCII.

## What it needs of the owner

- A yes or a change to decisions 2, 3, 5 and 6, and to 1.26 for Go.
- Word to create the three repositories, when the design is approved.
- Nothing from a registry. No version is set and nothing is published until the owner agrees that
  it is ready.
