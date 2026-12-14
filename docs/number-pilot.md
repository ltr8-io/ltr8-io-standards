# ltr8-number in three more languages: the pilot's design

**A design for the owner's approval.** Nothing is built and no repository is created until then.

ltr8-number is in Java and TypeScript. This adds Rust, Go and Python, one port each, to learn what a
port in each language takes before the other libraries follow. `number` suits it: 4,173 stated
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

**Decided: `bigdecimal`, and it alone.** The owner relaxed, for Rust, the rule that a library depends
on the ltr8 family alone. Its `BigDecimal` is `decimal`, and the `BigInt` of `num-bigint`, which it
brings, is `integer`. It holds any number of digits, and an exponent of 64 bits.

- `rust_decimal` holds 28 digits. It refuses 30 digits, a 256-bit integer and `1e30`, which the
  default limit of 128 digits admits. A read to its type waits until somebody asks for one.
- The crates' types are part of our interface, so a breaking version of one is a breaking version of
  ours. `num-bigint` is at 0.5 and `bigdecimal` still takes 0.4, whose `BigInt` is another type. The
  port gives the caller the one that `bigdecimal` uses.

### 2. How a refusal reaches the caller

The reason, the index and the constraint are the same everywhere. How they arrive is the
language's.

| Language | A read that refuses | A read without a reason | Whether |
|---|---|---|---|
| Rust | `Result<T, NumberError>`, an enum: `Syntax { reason, index }` or `Constraint(which)` | `.ok()`, the language's | `is_valid` |
| Go | `(T, error)`: `*SyntaxError` or `*ConstraintError`, told apart by `errors.As` | none: the caller drops the error | `Valid` |
| Python | raises `NumberSyntaxError` or `NumberConstraintError`, each a `ValueError` | `try_parse`, answering `None` | `is_valid` |

**In review.** The owner wants each language's own idiom, and a reader who knows the language
reviews its row. Two things bend a family rule. Go and Rust raise no exception, so
the rule becomes a typed refusal. And Python's `try_parse` answers `None`, where the rule says
nothing returns null: `None` is Python's way to say "no value", as `undefined` is in the
TypeScript.

### 3. What a text is, and reading part of a larger one

| Language | Takes | A part of a larger text, without a copy |
|---|---|---|
| Rust | `impl AsRef<[u8]>`: a `&str`, a `String` or bytes | a slice, `&text[4..12]` |
| Go | a `string` or a `[]byte`, by one generic method | a slice, `text[4:12]` |
| Python | `str` | none: a slice of a `str` is a copy |

**In review**, as decision 2 is. Rust and Go slice for nothing, so neither needs `from` and `to`, and
an index counts from the slice's start. Rust compiles the code for each type of text, so a mix of
them costs nothing. Go may share its code between the two, so the pilot times it.

An index counts bytes in Rust and Go, and code points in Python. For `number`
it makes no difference: no index in the suite is past a character beyond ASCII. It will for the
Unicode libraries, and this pilot does not test it.

### 4. The oldest version each supports

| Language | Oldest | Why |
|---|---|---|
| Rust | 1.85 | The first with the 2024 edition |
| Go | 1.27 | The first whose methods can be generic, by which one method takes both kinds of text |
| Python | 3.11 | As `ltr8-iregex` |

**Decided as it stands.** Go's is the strict one. Supporting 1.26 as well would take a second method
for bytes. The oldest version matters more to the Unicode libraries, since the version of Unicode
comes with the language's, and is looked at again for them.

### 5. Names

| Language | Repository | Package | In code |
|---|---|---|---|
| Rust | `ltr8-number-rust` | `ltr8-number` on crates.io | `use ltr8_number::NumberGrammar;` |
| Go | `ltr8-number-go` | `github.com/ltr8-io/ltr8-number-go` | `import number "github.com/ltr8-io/ltr8-number-go"` |
| Python | `ltr8-number-python` | `ltr8-number` on PyPI | `from ltr8.number import NumberGrammar` |

**Recommended as it stands.** Go's import path is the repository's address, and it is permanent.
The other way is an address on our own site, such as `ltr8.io/number`, which reads better and has
to be kept working for as long as anyone builds with it. No registry has been asked whether a name
is free.

## How it reads

The same text, grammar and limit in each. The names are proposals.

```rust
let grammar = NumberGrammar::builder().allow_separators(true).max_length(256).build()?;
let parser = NumberParser::builder(grammar).min(0).build()?;
let count: i64 = parser.parse_i64("1_000")?;
```

```go
grammar, err := number.NewGrammar(number.Options{AllowSeparators: true, MaxLength: 256})
parser, err := number.NewParser(grammar, number.Bounds{Min: number.Int(0)})
count, err := parser.ParseInt64("1_000")
```

```python
grammar = NumberGrammar(allow_separators=True, max_length=256)
parser = NumberParser(grammar, min=0)
count = parser.parse_int64("1_000")
```

Options that make no grammar or parser are refused when it is made, in each.

## How it is done

1. **The order is Rust, Go, Python.** Rust differs most from what there is, so it shows the
   most. Python is last, since `ltr8-iregex` has a port to copy.
2. **Each is written from the hub alone**: the contract, `docs/surface.md` and the cases. Its
   writer does not read the Java or the TypeScript. A question the hub does not answer is raised
   at the hub and answered there, for every port.
3. **A port is done when** it passes all 4,173 cases with none skipped, its CI is green on its
   oldest and newest versions, and the owner has reviewed it.
4. **What is written down as it goes**: each question the hub did not answer, what had to be our
   own, the size and the speed, and what another port in that language would do the same.
5. **What it leaves** is a section for each language in `port-setup.md`: the files, the build, the
   checks, CI and the release.
6. **Then `unicode-identifier` in the same languages**, before the rest is automated. It tests
   what `number` cannot: the host's version of Unicode, and an index in text beyond ASCII.

## What it needs of the owner

- A yes or a change to decisions 2 and 3, once they are reviewed, and to decision 5.
- Word to create the three repositories, when the design is approved.
- Nothing from a registry. No version is set and nothing is published until the owner agrees that
  it is ready.
