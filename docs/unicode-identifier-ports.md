# ltr8-unicode-identifier in Python, Go and Rust

What the three languages answer for themselves, and what the owner decided from it on 14 December
2026. No port is started. Each waits for the pilot of ltr8-number and for the parser of identifiers
to be merged, and the order proposed is Python, Go, Rust.

Checked on Python 3.11.18, 3.12.16, 3.13.15, 3.14.11 and 3.15.3, Go 1.26.0 and 1.27.5, and Rust 1.85
and 1.100.1, against unicode.org's files of the version each one has.

## Decided

- **Python starts at 3.12**, and not at 3.11 as ltr8-iregex and ltr8-number do. 3.11 has Unicode
  14.0, and the hub's data starts at 15.0. Python ends its support of 3.11 in October 2027. A Python
  library that depends on this one starts at 3.12 too.
- **Go may depend on `golang.org/x/text`**, the Go team's, for normalization.
- **Rust may depend on `unicode-normalization`**, for normalization.

## The Unicode version of each release

| Unicode | Python | Go | Rust's standard library |
|---|---|---|---|
| 13.0 | 3.10 | 1.20 | |
| 14.0 | 3.11 | | |
| 15.0 | 3.12 | 1.21 to 1.26 | 1.70 |
| 15.1 | 3.13 | | 1.78, 1.80 |
| 16.0 | 3.14 | | 1.83 to 1.91 |
| 17.0 | 3.15 | 1.27 | 1.92 to 1.99 |
| 18.0 | its `main` | | 1.100 |

Each is read from the release's own source. Of Rust, fifteen releases were read, from 1.70 to 1.100,
1.91, 1.92, 1.99 and 1.100 among them. 1.81 and 1.82 were not.

## What each answers

| Question | Python | Go | Rust |
|---|---|---|---|
| `XID_Start`, `XID_Continue` | `str.isidentifier`, exact | From `ID_*` and NFKC, exact | No |
| `ID_Start`, `ID_Continue` | From the category and a short list, exact | From `unicode`'s tables, exact | No |
| NFC, NFD, NFKC, NFKD | `unicodedata` | `x/text/unicode/norm` | `unicode-normalization` |
| `NFKC_Casefold` | From `casefold`, NFKC and the default-ignorables, exact | The same way, wrong for 172 Cherokee letters | Not tried |
| `Default_Ignorable_Code_Point` | No | From `unicode`'s tables, exact | No |
| Script | No | `unicode.Scripts`, exact | No |
| `Script_Extensions`, joining types, UTS #39 | No | No | No |

## Python

- The identifier properties and the four forms are the interpreter's, so the version is too.
- The port carries the script of each character. One table of the newest version answers for every
  host: no character that existed in 14.0, 15.0 or 17.0 has another script in 18.0. The hub's `ucd/`
  does not hold `Scripts.txt` yet, and gains it, at the newest version alone.
- On 3.12 U+200C and U+200D are no `XID_Continue`, as on any host of 15.0. The TypeScript has the
  same difference, in the hub's `docs/differences.md`.
- A `str` may hold a lone surrogate, which the parser refuses.

## Go

- `x/text` v0.45.0 asks for Go 1.26, and carries tables of 15.0 and 17.0, of which the Go that
  builds it takes its own. Both agreed with `unicode.Version`, and passed `NormalizationTest.txt`.
- **`norm` changes a run of more than 30 marks.** It puts U+034F after the thirtieth, so that the
  text is in UAX #15's Stream-Safe form. `IsNormalString` answers false of 31 marks that the other
  languages find in NFC. A text of 62 bytes of marks is under the default length, so the parser
  meets it. It is to be an entry of the hub's `docs/differences.md`, until a limit of 30 marks
  settles it (ltr8-io/ltr8-unicode-identifier#34).
- `cases.Fold` maps 172 Cherokee letters otherwise than Unicode's case folding. The port corrects
  them.
- A `string` may hold bytes that are no UTF-8, which `norm` passes unchanged. The parser refuses
  them, as it does a lone surrogate.

## Rust

- The standard library answers none of the questions, so the compiler's version decides nothing.
- Each crate has a version of Unicode of its own, and Cargo may pick them apart: one build had
  normalization of 16.0 and identifier characters of 18.0. So `unicode-normalization` is the only
  one, at 0.1.26 or later, which is 18.0, and every other table is generated from the hub's `ucd/`.
- The port then judges by 18.0 on every compiler, until a release moves it. A later
  `unicode-normalization` does no harm to the parser: a character newer than the port's tables is no
  identifier character, and is refused.
- 0.1.26 passed `NormalizationTest.txt` on both compilers.

## What the hub needs first

- `Scripts.txt` of the newest version in `ucd/`.
- Its `docs/adding-a-port.md` says a port has no runtime dependency. It names the two above.
- Its comparison runs hosts of one Unicode version. Rust compares with a Java and a Node of 18.0, Go
  with those of 15.0 and 17.0, and Python with those of 15.0 to 17.0.
