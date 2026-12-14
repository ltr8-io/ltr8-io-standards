# ltr8-number in four more languages: the pilot's design

**A design for the owner's approval.** Nothing is built and no repository is created until then.

ltr8-number is in Java and TypeScript. This adds Rust, Go, C# and Python, one port each, to learn
what a port in each language takes before the other libraries follow. `number` suits it: 4,173
stated cases, no dependency, text that is all ASCII, and the hardest question a language brings,
which is how it holds a value.

It is done before `number` 1.0.0. A port written from the contract alone shows where the contract
is unclear, and a correction is free until then.

## What each language gives

Checked on Go 1.27.5, Rust 1.100.1 and Python 3.13. The C# column is from the platform's
documentation, and is checked once .NET is installed.

| Value | Rust | Go | C# | Python |
|---|---|---|---|---|
| `int64` | `i64` | `int64` | `long` | `int`, held to 64 bits |
| `integer`, to 1,024 digits | `num-bigint`'s `BigInt` | `*big.Int` | `BigInteger` | `int` |
| `decimal`, exact | `bigdecimal`'s `BigDecimal` | **our own** | **our own**: `decimal` holds 28 digits | `decimal.Decimal` |
| An exact fraction | **our own** | `*big.Rat` | **our own** | `fractions.Fraction` |
| `binary64` | `f64` | `float64` | `double` | `float` |
| `binary32` | `f32` | `float32` | `float` | `float`, rounded once |
| Reads a hexadecimal float | no | yes | no | yes |

- **The port judges the text itself, in every language.** A platform's own parser is used only to
  make a value of text already judged. Rust's reads `1e400` as infinity and not as an error, for
  one.
- Rust's `integer` and `decimal` come from crates, if decision 1 is taken as recommended.
- An exact decimal of our own is a whole number and a power of ten, as the TypeScript has.

## The decisions

Each has a recommendation, and is the owner's.

### 1. Rust has no type for a large or an exact number

Rust's own numbers stop at 128 bits, and it has no decimal. The owner would relax, for Rust, the
rule that a library depends on the ltr8 family alone, and named `rust_decimal`. Two crates were
tested:

| | `rust_decimal` 1.43 | `bigdecimal` 0.4.11 |
|---|---|---|
| What it holds | 96 bits: 28 digits, and 28 decimal places | Any number of digits, and an exponent of 64 bits |
| 30 digits, or a 256-bit integer | refused | not limited |
| `1e30`, or 30 decimal places | refused | not limited |
| 1,024 digits, `1e2147483648` | refused | read |
| What it brings with it | `arrayvec`, `num-traits`, `serde` | `num-bigint`, `num-integer`, `num-traits`, `libm` |

`rust_decimal` cannot be the one type: it does not hold what the default limit of 128 digits
admits, and a port with it alone would refuse numbers the other ports read.

**Recommended: both, each for what it is.**

- `bigdecimal` is a dependency. Its `BigDecimal` is `decimal`, and the `BigInt` of `num-bigint`,
  which it brings, is `integer`.
- `rust_decimal` is an optional feature, off by default. It adds a read to a
  `rust_decimal::Decimal`, which refuses as `RANGE` a number that type cannot hold exactly, as
  `int64` does.

The cost is that the crates' types are part of our interface, so a breaking version of one is a
breaking version of ours. `num-bigint` is at 0.5 and `bigdecimal` still takes 0.4, whose `BigInt`
is another type. The port gives the caller the one that `bigdecimal` uses.

The other way is a small type of our own, which keeps the rule and gives callers a number that no
other Rust code knows.

### 2. How a refusal reaches the caller

The reason, the index and the constraint are the same everywhere. How they arrive is the
language's.

| Language | A read that refuses | A read without a reason | Whether |
|---|---|---|---|
| Rust | `Result<T, NumberError>`, an enum: `Syntax { reason, index }` or `Constraint(which)` | `.ok()`, the language's | `is_valid` |
| Go | `(T, error)`: `*SyntaxError` or `*ConstraintError`, told apart by `errors.As` | none: the caller drops the error | `Valid` |
| C# | throws `NumberSyntaxException`, a `FormatException`, or `NumberConstraintException` | `TryParse(text, out value)` | `IsValid` |
| Python | raises `NumberSyntaxError` or `NumberConstraintError`, each a `ValueError` | `try_parse`, answering `None` | `is_valid` |

**Recommended as it stands.** Two things bend a family rule. Go and Rust raise no exception, so
the rule becomes a typed refusal. And Python's `try_parse` answers `None`, where the rule says
nothing returns null: `None` is Python's way to say "no value", as `undefined` is in the
TypeScript.

### 3. What a text is, and reading part of a larger one

| Language | Takes | A part of a larger text, without a copy |
|---|---|---|
| Rust | `impl AsRef<[u8]>`: a `&str`, a `String` or bytes | a slice, `&text[4..12]` |
| Go | a `string` or a `[]byte`, by one generic method | a slice, `text[4:12]` |
| C# | `ReadOnlySpan<char>`, which a `string` converts to by itself | a slice, `text[4..12]` |
| Python | `str` | none: a slice of a `str` is a copy |

**Recommended as it stands.** The first three slice for nothing, so none needs `from` and `to`,
and an index counts from the slice's start. None has the Java's trouble with a mix of text types:
Rust compiles the code for each type, and C# has one. Go may share its code between the two, so
the pilot times it.

An index counts bytes in Rust and Go, UTF-16 units in C# and code points in Python. For `number`
it makes no difference: no index in the suite is past a character beyond ASCII. It will for the
Unicode libraries, and this pilot does not test it.

### 4. The oldest version each supports

| Language | Oldest | Why |
|---|---|---|
| Rust | 1.85 | The first with the 2024 edition |
| Go | 1.27 | The first whose methods can be generic, by which one method takes both kinds of text |
| C# | .NET 10 | The release with long support |
| Python | 3.11 | As `ltr8-iregex` |

**Recommended as it stands.** Go's is the strict one. Supporting 1.26 as well would take a second
method for bytes.

### 5. Names

| Language | Repository | Package | In code |
|---|---|---|---|
| Rust | `ltr8-number-rust` | `ltr8-number` on crates.io | `use ltr8_number::NumberGrammar;` |
| Go | `ltr8-number-go` | `github.com/ltr8-io/ltr8-number-go` | `import number "github.com/ltr8-io/ltr8-number-go"` |
| C# | `ltr8-number-csharp` | `Ltr8.Number` on NuGet | `using Ltr8.Number;` |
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

```csharp
var grammar = new NumberGrammar { AllowSeparators = true, MaxLength = 256 };
var parser = new NumberParser(grammar) { Min = 0 };
long count = parser.ParseInt64("1_000");
```

```python
grammar = NumberGrammar(allow_separators=True, max_length=256)
parser = NumberParser(grammar, min=0)
count = parser.parse_int64("1_000")
```

Options that make no grammar or parser are refused when it is made, in each.

## How it is done

1. **The order is Rust, Go, C#, Python.** Rust differs most from what there is, so it shows the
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

- A yes or a change to each of the five decisions.
- Word to create the four repositories, when the design is approved.
- .NET on this machine, before the C# port.
- Nothing from a registry. No version is set and nothing is published until the owner agrees that
  it is ready.
