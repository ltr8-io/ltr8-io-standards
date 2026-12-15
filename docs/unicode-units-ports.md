# ltr8-unicode-units in Python, Go and Rust

What the three languages answer for themselves of ltr8-unicode-units, what each port would declare
and export, what it would replace in the other libraries, and what is the owner's to decide. It is a
plan. No port is started, and nothing here is decided.

It rests on the hub at `b23aadbb74016a90478b16a2536327e361937b9f`, which merged #11, the
TypeScript's names for the name, the steps and `escape`. Its suite is that of 8fb83b8: 27 files,
11,535 cases, and the hub's checker finds no fault. The Java and the TypeScript were read at the
heads of their pull requests #2, `eeade21` and `443d487`, for their surface alone.

Checked on Python 3.11.18, 3.12.16, 3.13.18, 3.14.11 and 3.15.3, Go 1.26.0 and 1.27.5, and Rust
1.85.1 and 1.100.1. What was run is under What was run, at the end.

## In short

- **Rust first, now.** Its queue of the 23 ports is empty, its standard library answers almost
  every question exactly, and it settles the hub's open questions before the other two meet them.
  Go and Python follow, each after its last library of the 23.
- **The hosts answer most of it.** Python's codecs and Rust's `core::str::from_utf8` and
  `utf8_chunks` answer every question of UTF-8 in the suite exactly. Go's `utf8.Valid` answers the
  verdict alone, and Go's counts differ from the suite on 206 of 1,297 cases, so the Go port scans.
- **Each port holds the frozen escape set**, a table of 30 ranges. Go's `unicode` tables match it
  on 1.26 and 1.27; Python's `unicodedata` on 3.11 and Rust's `escape_debug` do not.
- **Go and Rust declare `lone_surrogates`**, 2,342 cases. Python declares nothing.
- **The suite asks three things that a string of UTF-8, or of code points, cannot**: the four steps
  over UTF-16 indexes, the first lone surrogate of a text that cannot hold one, and a negative index
  or limit in Rust's `usize`. The hub decides each before the Rust is written.
- **Python needs the library for the quotation alone.** A Python `str` is code points, so a length
  in code points is `endpos - pos`, and no library is needed for it.
- **Every port but iregex promises that its refusal holds nothing of the text.** A quotation in
  every message reverses that, and is the owner's to decide first.

## What each host answers

One row a question of the contract. "Exact" means that the host's own call, or a short composition
of its calls, answered every case of the suite that it could be asked.

| Question | Python | Go | Rust |
|---|---|---|---|
| Code points of a text | `len(text)`, exact, a lone surrogate one | `utf8.RuneCountInString`: one a byte that is no UTF-8, 206 of 1,297 differ | `str::chars().count()`, exact; a `&str` is always UTF-8 |
| Code points of octets | `len(b.decode("utf-8", "replace"))`, exact | `utf8.RuneCount` differs as above; of `bytes.ToValidUTF8`, 476 differ | `utf8_chunks()`, a chunk's `valid().chars().count()` and one for its `invalid()`, exact; `from_utf8_lossy` too, but it allocates |
| UTF-16 units of octets | `len(replaced.encode("utf-16-le")) // 2`, exact | `len(utf16.Encode([]rune(string(b))))`, 206 differ | `utf8_chunks()` with `encode_utf16().count()`, exact |
| UTF-8 octets of a text | `len(text.encode("utf-8", "surrogatepass"))`, exact; it allocates | `len(s)` | `str::len()` |
| The bounds | From the counts above | `len(s)` for octets; code points as above | `len()` for octets; code points as above |
| First lone surrogate | `UnicodeEncodeError.start` of `text.encode("utf-8")`, exact, and `re.search("[\ud800-\udfff]")`, exact | A `string` holds none | A `&str` holds none |
| Octets are UTF-8 | `bytes.decode("utf-8")`, exact | `utf8.Valid`, exact | `core::str::from_utf8`, exact |
| The refusal's index | `UnicodeDecodeError.start`, exact | The byte where `utf8.DecodeRune` first gives `(RuneError, 1)`, exact | `Utf8Error::valid_up_to()`, exact |
| The refusal's reason | `UnicodeDecodeError.reason`, the three strings, exact | None | `error_len() == None` is `TRUNCATED`; the other two are told apart by the octet at `valid_up_to()`, not by `Utf8Error` |
| The maximal subpart | `end - start`, exact | None: `DecodeRune` gives a width of 1 at every fault, 189 of 1,194 differ | `error_len()`, or the octets left where it is `None`, exact |
| A byte order mark | Kept by `"utf-8"`; `"utf-8-sig"` strips it | Kept | Kept |
| UTF-16 index of a code point | `len(text[:i].encode("utf-16-le", "surrogatepass")) // 2`, exact; it copies | None | `encode_utf16().count()` of a prefix; not run against the suite |
| A step over UTF-16 | None: a `str` is code points | Over `[]uint16`, by `utf16.IsSurrogate` and `utf16.DecodeRune`, exact | Over `&[u16]`, by `char::decode_utf16`, exact |
| A code point's name | `f"U+{cp:04X}"` after `chr(cp)` refuses the range, exact | `%U`, exact in range; it writes `U+FFFFFFFFFFFFFFFF` for -1 and `U+110000` past the last | `format!("U+{:04X}")` of a `u32`; `char::from_u32` is `None` for a surrogate |
| The escape set | Not by `unicodedata`: on 3.11 it lacks 7 | `unicode` tables give it exactly on 1.26 and 1.27 | Not by `char::escape_debug` |

### Maximal subparts

The suite counts each maximal subpart of Unicode section 3.9 one code point.

- **Python** answers it exactly. `errors="replace"` writes one U+FFFD a maximal subpart, and a
  strict `UnicodeDecodeError` holds the subpart as `start` and `end`. That is how the hub computes
  its cases, so it is no independent check of the hub. All 1,322 cases of `utf8-text` and 1,194 of
  `utf8-maximal-subpart` passed on every version.
- **Go** counts one a byte. `utf8.DecodeRune` answers `(RuneError, 1)` for every byte that begins no
  well-formed sequence, so `utf8.RuneCount`, `for range` and `[]rune(s)` count `E2 82 41` three
  where the suite counts two. `bytes.ToValidUTF8` puts one U+FFFD for a run of bad bytes, however
  long, so it is further off. Go's `utf8.Valid` and the index of the first fault are exact, and the
  reason and the length of the subpart are the port's own scan.
- **Rust** answers it exactly. `Utf8Error::error_len()` is the subpart's length, `None` where the
  octets end inside a sequence, and `<[u8]>::utf8_chunks`, stable from 1.79, gives each subpart as
  one chunk's `invalid()`. The hub's README says that "Rust's `Utf8Error` tells the same three
  apart". It tells `TRUNCATED` from the others, and no more: `80` and `E0 80` each give
  `error_len() == Some(1)`. The octet at `valid_up_to()` tells the other two apart: `C2` to `F4`
  is `INVALID_CONTINUATION`, any other `INVALID_START`. That rule passed all 1,322 cases.

### Lone surrogates

- **Python's `str` holds them**, and counts each one. `"surrogatepass"` writes three octets for one,
  as the suite counts. `UnicodeEncodeError.start` names the first, and holds the whole text in
  `.object`.
- **A Python `str` can hold a high surrogate and a low one after it as two code points**:
  `len("\ud83d" + "\ude00")` is 2 and `"surrogatepass"` writes six octets. Java and JavaScript hold
  the same units as one pair. The suite cannot state such a text, since its arrays never hold a high
  surrogate followed by a low one. The hub does not say what Python answers.
- **Go's `string` holds one only as the three octets `ED A0 80`**, which are no UTF-8 and three
  maximal subparts. The other Go ports read a case's lone surrogate so. Here that fails every count
  in code points: 140 of 140 cases of `code-points` and 183 of 434 bounds. So the Go port declares
  `lone_surrogates`, as the hub's table allows of a string that "is octets". It is the first Go port
  of the family that has to; `port-setup.md` says that a Go port declares none.
- **Rust's `&str` cannot hold one.** `[u16]` can, and `char::decode_utf16` reads one.

### The byte order mark

The suite keeps a U+FEFF that begins the octets. All 35 cases of `choice-byte-order-mark` passed in
each host: Python's `"utf-8"` keeps it, Go's `string(b)` and Rust's `from_utf8` change nothing.
Python's `"utf-8-sig"` strips it, and a port does not use that codec.

### Indexes

The contract states each index in code points, and an API's index is its host's own: code points in
Python, octets in Go and Rust.

- **Python's index is the contract's.** A refusal's index needs no conversion. Octets have no
  native index of code points, so `utf8_index` and `code_point_index` of octets are the port's.
- **Go and Rust index octets.** Their readers convert the case's code-point index, as every Go and
  Rust reader of the family does with `len(string(points[:i]))`.
- **Rust slices a `&str` only at a boundary of a character, or panics.** `str::floor_char_boundary`
  answers the rounding the suite asks, but it is stable on 1.100 and not on 1.85, so the port has
  its own. On 1.85 the panic's message holds the whole text; on 1.100 it does not. The port never
  slices at an index it has not judged.
- **The negative indexes.** The suite asks an index of -1 and of -(2^31). Python's `int` and Go's
  `int` hold them. Rust's `usize` cannot.

### The escape set

The quotation escapes a set frozen in the hub's README: the controls, `"` and `\`, U+2028 and
U+2029, the surrogates, the format characters of Unicode 16.0, the other default ignorables, and the
ranges Unicode reserves for them. A port asks its runtime nothing. Each host was held to it over all
1,114,112 code points.

| Host | Unicode | Its nearest answer | Escapes beyond the set | Leaves out of the set |
|---|---|---|---|---|
| Python 3.11 | 14.0 | `unicodedata` Cc, Cf, Cs, Zl, Zp, by name the other ignorables, the reserved ranges | 0 | 7: U+13439 to U+1343F, assigned in 15.0 |
| Python 3.12 to 3.15 | 15.0 to 17.0 | The same | 0 | 0 |
| Python 3.11 to 3.15 | | Cc, Cf, Cs, Zl, Zp alone | 0 | 4,043 on 3.11, 4,036 on the others |
| Python 3.11 to 3.15 | | `not str.isprintable()` | 948,445 to 963,542 | 269 |
| Go 1.26, 1.27 | 15.0, 17.0 | `unicode`'s Cc, Cf, Cs, Zl, Zp, `Other_Default_Ignorable_Code_Point` and `Variation_Selector` | 0 | 0 |
| Go 1.26, 1.27 | | `strconv.Quote` | 959,060 and 948,445 | 2,315 |
| Rust 1.85 | 16.0 | `char::escape_debug` | 955,081 | 4: U+115F, U+1160, U+3164, U+FFA0 |
| Rust 1.100 | 18.0 | `char::escape_debug` | 937,345 | 0 |

`char::is_control` is Cc alone, 65 code points, on both. So each port holds the table of 30 ranges,
the hub's `ESCAPED`. A test holds it against the host's tables, as the hub's second means does, so
that a version of Unicode that assigns an invisible character outside the reserved ranges is seen.
The README of each port says why `repr`, `strconv.Quote` and `{:?}` are not the quotation: they
escape every unassigned code point, and leave out the default ignorables.

### A code point's name

Each host writes the name. None refuses what is no code point. Python's `f"{-1:04X}"` is `-001`;
Go's `%U` writes any `rune`; Rust's `char` cannot hold a surrogate, which the suite names, so the
Rust takes a `u32`. Go's `utf8.ValidRune` is false for a surrogate too, and is no test of the
range.

## The capabilities each port declares

Counted from the suite at b23aadb. A case marked by two declarations is counted once.

| Declaration | What marks it | Cases | Python | Go | Rust |
|---|---|---:|---|---|---|
| `octets` | the hub's | 4,539 | no | no | no |
| `lone_surrogates` | the hub's | 2,342 | no | yes | yes |
| A step over UTF-16 | proposed: the four step formats | 1,552 | yes | yes | yes |
| A first lone surrogate | proposed: `first-lone-surrogate` | 243 | no | yes | yes |
| A negative option | proposed: an option below 0 | 229 | no | no | yes |
| **Cases skipped** | | | **1,552** | **2,993** | **3,136** |
| **Cases run** | | | **9,983** | **8,542** | **8,399** |

The three proposed declarations are not in the hub, and are open below. If the owner rules
otherwise:

| Port | Every question asked, with the types proposed | Skipped |
|---|---|---:|
| Python | Steps over a `str` by UTF-16 index | 0 |
| Go | Steps over `[]uint16`; a first lone surrogate of `[]uint16` | 2,342 |
| Rust | Steps over `&[u16]`; limits and indexes as `usize` | 2,533 |
| Rust | The same, with limits and indexes as `i64` | 2,342 |

Go and Rust would still skip the 1,004 lone-surrogate cases of the steps and the 295 of the two
UTF-16 index formats, which a `[]uint16` could hold, since a declaration skips every case it marks.
The reader of each port asserts these counts.

## The surface proposed

Rows beside the Java and the TypeScript of `docs/surface.md`. The names follow each language:

- **Python**: the package `ltr8-unicode-units`, imported as `ltr8.unicode_units`, at Python 3.11,
  since it holds no Unicode data. A text is `str`, octets `bytes | bytearray | memoryview`, the one
  argument positional, `pos` and `endpos` by keyword.
- **Go**: the module `ltr8.io/unicode-units`, the package `units`. A text is a
  `string`, with a method for `[]byte` beside each read of any length, as `unicode/utf8` has.
- **Rust**: the crate `ltr8-unicode-units`, `ltr8_unicode_units`, `#![no_std]` with `alloc` for a
  quotation. A text is `&T where T: AsRef<[u8]> + ?Sized`, so one function reads a `&str` and
  octets.

None has a dependency.

"Host" in a cell means that the port exports nothing for the row, since the host answers it exactly
and no wrapper adds to it. The hub's `surface.md` says that a port exports the questions and nothing
else, and that a question needs a form in every port. Whether a form may be the host's own is open
below.

### Counting

| Question | Python | Go | Rust |
|---|---|---|---|
| The code points in a text | host: `len(text)`, or `endpos - pos` | `CodePointsInString(s string) int` | host: `s.chars().count()` of a `&str` |
| The code points in the text UTF-8 octets decode to | `code_point_length(octets, /, pos=0, endpos=...)` → `int` | `CodePoints(b []byte) int` | `code_point_length(text: &T) -> usize` |
| The UTF-16 units in the text UTF-8 octets decode to | `utf16_length(octets, /, pos, endpos)` → `int` | `UTF16Len(b []byte) int`, `UTF16LenInString(s string) int` | `utf16_length(text: &T) -> usize` |
| The octets of a text's UTF-8, a lone surrogate three | `utf8_length(text, /, pos, endpos)` → `int` | host: `len(s)` | host: `s.len()` |

### Bounds

| Question | Python | Go | Rust |
|---|---|---|---|
| More than `max` code points | `is_longer_than_code_points(text_or_octets, max, /, pos, endpos)` → `bool`; host for a `str` | `LongerThanCodePoints(s string, max int64) bool`, and `…Bytes(b []byte, …)` | `is_longer_than_code_points(text: &T, max: usize) -> bool` |
| Fewer than `min` code points | `is_shorter_than_code_points(…, min, …)` → `bool`; host for a `str` | `ShorterThanCodePoints(s string, min int64) bool`, and `…Bytes` | `is_shorter_than_code_points(text: &T, min: usize) -> bool` |
| More than `max` octets of UTF-8 | `is_longer_than_utf8(text, max, /, pos, endpos)` → `bool` | host: `int64(len(s)) > max` | host: `s.len() > max` |
| Fewer than `min` octets of UTF-8 | `is_shorter_than_utf8(text, min, /, pos, endpos)` → `bool` | host | host |
| A limit below zero | answered | answered | unrepresentable in `usize` |

Go's limit is an `int64`, as `io.LimitReader`'s is, so that every limit of the suite to 2^53 - 1 is
asked under `GOARCH=386` too: 222 cases have a limit past 2^31 - 1. Rust's is a `usize`, its idiom;
on a 32-bit target no text is longer than a `usize` counts.

### Lone surrogates

| Question | Python | Go | Rust |
|---|---|---|---|
| The index of a text's first lone surrogate | `lone_surrogate_index(text, /, pos, endpos)` → `int \| None`, a code-point index | none: a `string` holds none | none: a `&str` holds none |

`None` and not -1, which is an index in Python.

### UTF-8

| Question | Python | Go | Rust |
|---|---|---|---|
| The text UTF-8 octets encode, raising a refusal | `decode_utf8(octets, /, pos, endpos)` → `str` | host: `string(b)` after `Check` | `decode_utf8(octets: &[u8]) -> Result<&str, Utf8Error>`, borrowing |
| Whether octets are UTF-8, raising a refusal | `check_utf8(octets, /, pos, endpos)` → `None` | `Check(b []byte) error`, `CheckString(s string) error` | the same `decode_utf8` |
| Whether octets are UTF-8 | `is_valid_utf8(octets, /, pos, endpos)` → `bool` | host: `utf8.Valid`, `utf8.ValidString` | host: `core::str::from_utf8(b).is_ok()` |
| The refusal answered without raising | `utf8_refusal(octets, /, pos, endpos)` → `Utf8Refusal \| None` | the `error` returned | the `Err` returned |
| The refusal | `Utf8SyntaxError`, a `ValueError` | `*SyntaxError`, found by `errors.As` | `Utf8Error`, `#[non_exhaustive]`, `core::error::Error` |
| Its reason | `.reason` → `Utf8Reason`, an `Enum` of the three names | `.Reason` → `Reason`, an `int` with `String()` | `.reason()` → `Utf8Reason`, `#[non_exhaustive]` |
| Its index | `.index` → `int` | `.Index int` | `.index() -> usize` |
| The octets of the maximal subpart | `.length` → `int` | `.Length int` | `.len() -> usize`, or `subpart_len()` |

Python's refusal is not a `UnicodeDecodeError`, whose `object` holds the octets. It is raised
outside the `except` that caught the codec's, so that `__context__` holds nothing of them either.
Rust's error is named `Utf8Error`, as `core`'s is, or `Utf8SyntaxError` as the Java's; the second
keeps the two apart where a caller imports both.

### Quoting

| Question | Python | Go | Rust |
|---|---|---|---|
| The quotation of a text, or of octets | `quote(text_or_octets, /, pos, endpos)` → `str` | `Quote(s string) string`, `QuoteBytes(b []byte) string` | `quote(text: &T) -> String` |
| The escapes of a text, or of octets | `escape(text_or_octets, /, pos, endpos)` → `str` | `Escape(s string) string`, `EscapeBytes(b []byte) string` | `escape(text: &T) -> String` |
| A code point's name | `code_point_name(code_point, /)` → `str` | `CodePointName(cp rune) (string, error)` | `code_point_name(code_point: u32) -> Result<String, OutOfRange>` |
| A value that is no code point, refused | `ValueError`, read as `OUT_OF_RANGE` | `ErrOutOfRange`, by `errors.Is` | `OutOfRange`; a negative is unrepresentable |

A Go `string` with octets that are no UTF-8 is quoted as the hub quotes octets, each maximal subpart
one U+FFFD. Rust could give a `Display` in place of a `String`, and allocate nothing; a quotation
is short, and a `String` is what a message keeps.

### Indexes

| Question | Python | Go | Rust |
|---|---|---|---|
| The UTF-16 index of a text's code point | `utf16_index(text, code_point_index, /)` → `int` | `UTF16Index(s string, cp int) (int, error)` | `utf16_index(text: &str, code_point_index: usize) -> Result<usize, OutOfRange>` |
| The code-point index of a text's UTF-16 unit | `code_point_index_of_utf16(text, utf16_index, /)` → `int` | `CodePointIndexOfUTF16(s string, i int) (int, error)` | `code_point_index_of_utf16(text: &str, utf16_index: usize) -> Result<usize, OutOfRange>` |
| The octet index of octets' code point | `utf8_index(octets, code_point_index, /)` → `int` | `ByteIndex(b []byte, cp int) (int, error)`, `ByteIndexInString` | `utf8_index(text: &T, code_point_index: usize) -> Result<usize, OutOfRange>` |
| The code-point index of octets' octet | `code_point_index_of_utf8(octets, octet_index, /)` → `int` | `CodePointIndex(b []byte, i int) (int, error)`, `CodePointIndexInString` | `code_point_index(text: &T, octet_index: usize) -> Result<usize, OutOfRange>` |
| Out of range, refused | `IndexError`, read as `OUT_OF_RANGE` | `ErrOutOfRange` | `OutOfRange` |
| Inside a character | the character's start | the character's start | the character's start |

The two UTF-16 rows matter beyond Java and JavaScript: the Language Server Protocol counts UTF-16
units by default, and a server in any of the three converts its positions so. Python names the
direction, since a Python index is already a code point's. A range form takes `pos` and `endpos` in
Python and a slice in Go and Rust, where the octet index is then the slice's.

### Stepping

If the hub keeps the steps for every port:

| Question | Python | Go | Rust |
|---|---|---|---|
| The code point at a UTF-16 index | `code_point_at_utf16(text, index, /, endpos)`, over the `str`'s UTF-16 | `CodePointAt(u []uint16, i int) (rune, error)` | `code_point_at(units: &[u16], index: usize) -> Result<u32, OutOfRange>` |
| The code point before it | `code_point_before_utf16(…)` | `CodePointBefore(u []uint16, i int) (rune, error)` | `code_point_before(units: &[u16], index: usize)` |
| The next index | `next_utf16_index(…)` | `NextIndex(u []uint16, i int) (int, error)` | `next_index(units: &[u16], index: usize)` |
| The previous index | `previous_utf16_index(…)` | `PreviousIndex(u []uint16, i int) (int, error)` | `previous_index(units: &[u16], index: usize)` |

Go's `utf16.IsSurrogate` and `utf16.DecodeRune`, and Rust's `char::decode_utf16`, answered all 1,552
cases of the steps exactly, the 1,004 that hold a lone surrogate among them. Python's would be the
port's own, and slow: a `str` has no UTF-16 index, so each step converts one first. The plan
proposes that the steps be marked as a capability instead, open below.

## What each port would replace

Read by three agents, one a language, at each port's `main`, and ltr8-unicode-identifier-python at
its pull request #1 (`9cbf8d6`). Lines are those of that commit. "Changes" means that the answer is
not the same once lengths count code points.

### Python

No Python port depends on another ltr8 library, and none reads octets, so none meets the counting
of maximal subparts. A length in code points is `endpos - pos`, and needs no helper.

| Library | Helper | File and line | Today | With units |
|---|---|---|---|---|
| bytes | `utf8_size` | `src/ltr8/bytes/_utf8_length.py:10-19`, used at `_read.py:55-56` | Octets, a lone surrogate three; also `size == end - start` stands for ASCII, `_read.py:60-62` | Changes; the ASCII test becomes `str.isascii` |
| bytes | `_not_of_alphabet` | `_forms.py:100-106` | `ascii()` of one character | Changes to the quotation, if a refusal quotes |
| datetime | `is_longer_than`, `is_shorter_than` | `src/ltr8/datetime/_length.py:8-35`, at `_values.py:833-839` | Octets | Changes |
| http | the same helpers | `src/ltr8/http/_length.py:8-35`, at `_read.py:195-200` | Octets | Changes; line 34's "65,536 at the most" is jsonpointer's, and wrong here |
| jsonpointer | the same helpers | `src/ltr8/jsonpointer/_length.py:8-35`, at `_read.py:114-119` | Octets; a fragment is ASCII | Changes for a pointer beyond ASCII |
| jsonpointer | `read_fragment` | `_read.py:77-88` | `bytes.decode`, `ENCODING` at `start` | The same index; three reasons fold into `ENCODING` |
| number | `_utf8_length` | `src/ltr8/number/_utf8_length.py:16-33`, at `_grammar.py:234-246` | Octets | Changes |
| number | `_syntax_error` | `_grammar.py:55-64` | `ascii()` of one character | Changes, if a refusal quotes |
| iregex | `_utf8_length` | `src/ltr8/iregex/_utf8_length.py:10-17`, at `__init__.py:189-194` | Octets | Changes |
| iregex | `show_code_points`, `_excerpt` | `src/ltr8/iregex/_errors.py:7-64` | 64 code points about the position, `...` at both ends, Bidi_Control, `"` and `\` not escaped | Changes on every point |
| iregex | `U+` names | `_category.py:119`, `:123` | `U+{:04X}` | The same |
| unicode-identifier | the same helpers | `src/ltr8/unicode_identifier/_length.py:8-35`, at `_parser.py:145-148` | Octets | Changes |
| uuid | `_refusal` | `src/ltr8/uuid/_read.py:60`, `:66` | `ascii()` of one character | Changes, if a refusal quotes |
| internet | | a stub | | |

The bound helpers are five copies of one file. Messages that say "octets of UTF-8" or "in UTF-8
bytes" are compared whole in the tests of datetime, http, jsonpointer, number, iregex and
unicode-identifier.

### Go

No Go port requires another ltr8 module. Five hold a test that fails on any `require` or `replace`:
bytes, datetime, http, jsonpointer and uuid, at `surface_test.go:171` to `:192`; iregex at `:249`;
unicode-identifier admits `golang.org/x/text` alone, at `:207-217`. Each changes with the
dependency.

| Library | Helper | File and line | Today | With units |
|---|---|---|---|---|
| bytes | `characters` | `parse.go:55-72`, at `:101-113` | One a byte outside 80 to BF | Changes: `BF` counts 0 and 1, `ED A0 80` 1 and 3 |
| http | `scanName` | `scan.go:119-145` | The same lead-byte count, to 127 | Changes: 127 letters and `BF` turn `TYPE_CHARACTER` into `TYPE_LENGTH` |
| http | `MediaTypeParser.length` | `parser.go:154-163` | `len`, to 1,024 and 8,192 | Changes; `scan` panics past 8,192 octets (`scan.go:155-157`), so a byte bound stays beside it |
| datetime | `lengthBroken`, `lengths` | `parser.go:95-155`, at `duration.go:47`, `period.go:64` | `len`, generic over `string` and `[]byte` | Changes; needs the `[]byte` form |
| jsonpointer | `scanPointer`, `scanFragment` | `scan.go:12-43`, `:99-150` | `utf8.DecodeRune`; `ENCODING` at the first octet | The same index |
| jsonpointer | `Parser.judge` | `parser.go:132-150` | `len` | Changes |
| number | `Grammar.scanner` | `grammar.go:72-78` | `len`, to 128 | Changes beyond ASCII |
| iregex | `Parser.Parse` | `iregex.go:77-95` | `len`; a position counts runes, one a bad byte | Changes |
| iregex | `decode`, `needsEscape`, `showWindow`, `quoteName` | `show.go:21-104`, `parse.go:231-243` | `\xHH` a bad byte, 64 about the position, no `"` or `\`, `\uXXXX` alone | Changes on every point; `hub_test.go:142`, `:183` compare the hub's `message` |
| iregex | U+ name | `errors.go:99` | `"U+" + upperHex` | The same |
| unicode-identifier | `Parser.read`, `firstInvalid` | `parser.go:101-138` | `len`; the first bad byte | The count changes, the index does not |
| uuid | | `parse.go:15` | Fixed 36 | The same |
| every reader | `c.index = len(string(points[:c.index]))` | `suite_test.go:304` to `:331` | A code-point index to octets | The same |

Five ports hold a guard test that a length refusal reads no octet: bytes, datetime, http,
jsonpointer and unicode-identifier, at `guard_test.go`. A count of code points reads the text. A
bound keeps most of the promise: a text of at most `max` octets passes unread, one of more than
`4 × max` is refused unread, and only the band between is read.

### Rust

Every Rust port is `no_std`, at edition 2024 and Rust 1.85, and takes `&T where T: AsRef<[u8]>`,
iregex apart, which takes `&str`. ltr8-internet-rust depends on ltr8-unicode-identifier-rust by
`git` and `rev = "c7e512cb82592f0cabfc6edefd3a88cbdedb0728"` (`Cargo.toml:20`).

| Library | Helper | File and line | Today | With units |
|---|---|---|---|---|
| bytes | `characters` | `src/read.rs:110-115`, at `:130` | One a byte outside 80 to BF | Changes, as the Go's |
| http | `judge_name` | `src/read.rs:71-97` | The same lead-byte count, to 127 | Changes, as the Go's |
| http | `length_violation` | `src/parser.rs:133`, `:149-161` | `len()` | Changes; its `u16` positions stay safe |
| datetime | `length_violation` | `src/parser.rs:108-118`, at `:303` | `len()` | Changes |
| jsonpointer | `well_formed` | `src/read.rs:123-155` | Its own Table 3-7; `Encoding` at the first octet | The same index; replaced by `from_utf8` through units |
| jsonpointer | `violation` | `src/parser.rs:121`, `:129-140` | `len()` | Changes beyond ASCII |
| number | `check_length` | `src/grammar.rs:111-122` | `len()` | Changes; `Limit::Bytes` (`error.rs:45`) is public, and is renamed |
| iregex | the length | `src/regex.rs:220-231` | `pattern.len()` | Changes |
| iregex | `show::excerpt`, `is_hidden`, `code_point` | `src/show.rs:7-57` | As the Go's | Changes on every point |
| unicode-identifier | the length, the first fault | `src/parser.rs:130-155` | `len()`; `valid_up_to()` | The count changes, the index does not |
| internet | `text::decode`, `Chars` | `src/text.rs:15-97` | Its own Table 3-7, one character a bad octet | Changes in a count: `E2 82` is two, and one subpart |
| internet | lengths of IRI, template, mailbox | `iri.rs:609`, `template.rs:838`, `mailbox.rs:317` | `len()` | Changes |
| internet | `names.push(start as u16)` | `template.rs:269` | Safe below 65,536 octets | Overflows: 65,536 code points may be four times as many octets |
| uuid | | `src/read.rs:14-45` | Fixed 36 | The same |

No Rust port uses `utf8_chunks`, `escape_debug` or `encode_utf16`. Messages in octets are compared
whole in datetime, http, jsonpointer, number, iregex, unicode-identifier and internet.

### The cases that move

The TypeScript's survey of the hubs was reproduced exactly, by a script that applies each hub's
limits to each case in octets and then in code points, against fresh clones of the hubs' `main`.
Python lacks `octets` and holds lone surrogates; Go and Rust do the reverse.

| Hub | All | With a lone surrogate | `octets` | Python meets | Go and Rust meet |
|---|---:|---:|---:|---:|---:|
| bytes | 109 | 34 | 0 | 109 | 75 |
| datetime | 44 | 12 | 6 | 38 | 32 |
| http | 20 | 4 | 3 | 17 | 16 |
| internet | 88 | 30 | 6 | 82 | 58 |
| internet, with Punycode's 256 | 92 | 31 | 6 | 86 | 61 |
| jsonpointer | 39 | 8 | 6 | 33 | 31 |
| number | 132 | 4 | 20 | 112 | 128 |
| unicode-identifier | 31 | 2 | 4 | 27 | 29 |
| iregex | 50 | 6 | 0 | 50 | 44 |

The local checkouts of every hub but ltr8-bytes are behind GitHub's `main`, and the counts are of
GitHub's. Beyond the limits, ill-formed octets counted by maximal subpart move more: 254 cases of
ltr8-bytes's `no-utf8` family, 33 of ltr8-http's, 8 of ltr8-internet's labels, and one of
ltr8-unicode-identifier's, `choice-octets.length.21`.

## Order and dependencies

### Which first

**Rust, now.** Of the three it alone has no library of the 23 left; ltr8-internet-rust is merged.
Its host answers every question of UTF-8 in the suite exactly, so the port is mostly the escape set,
the indexes and the hub's open questions. It meets all three of those questions, so writing it
settles them for the other two. ltr8-internet-rust already depends on a sibling by `git` and `rev`,
the route the others will take.

**Then Go and Python, each after its last library of the 23**: Go after ltr8-internet-go, Python
after ltr8-unicode-identifier-python and ltr8-internet-python. The three languages do not wait for
each other, as in `new-languages.md`. Go has the most code of its own, a scan for the reason, the
subpart and every count, and is the one to gain most from the Rust's review. Python's port is the
smallest, since its codecs answer almost all of it.

### Whether a port must come before its language's move

- **Rust and Go: yes.** Their libraries count in octets and quote nothing; the count of maximal
  subparts and the frozen table come from the port.
- **Python: for the quotation alone.** A length in code points is `endpos - pos`. If refusals do
  not quote, the Python libraries can move without the port.

### Depending before a release

| Language | How | What to watch |
|---|---|---|
| Rust | `ltr8-unicode-units = { git = "…/ltr8-unicode-units-rust", rev = "<sha>" }`, as ltr8-internet-rust takes ltr8-unicode-identifier-rust | crates.io refuses a crate with a `git` dependency, so the units crate is published first. Each `test-lowest.sh` and the "no dependency" tests change |
| Go | `require ltr8.io/unicode-units` at a pseudo-version of its `main`, with `GOPRIVATE=github.com/ltr8-io/*,ltr8.io/*` | Without `GOPRIVATE`, a pseudo-version asks `proxy.golang.org`, which keeps the module for good before its first tag (`port-setup.md`, Go, Release). The surface tests that refuse a `require` change |
| Python | `"ltr8-unicode-units @ git+https://github.com/ltr8-io/ltr8-unicode-units-python@<sha>"`, with hatchling's `allow-direct-references` | PyPI refuses a direct reference, and the `0.0.0.dev0` and `Private :: Do Not Upload` already refuse an upload |

ltr8-internet already depends on ltr8-unicode-identifier this way in Rust. Its Go and Python are not
written. The Go and the Python routes above are not tried.

### What is released in what order

1. ltr8-unicode-units, in all five ports, at one version.
2. ltr8-unicode-identifier, after it in each language; then ltr8-internet, after both.
3. The other libraries, after ltr8-unicode-units, in any order.

In Go a dependent is tagged after the tag it requires, and no Go port is tagged until every port of
its project is ready. ltr8-iregex and ltr8-unicode-identifier have released 1.0.0, in part; their
move is a change after 1.0.0, open below.

## What is open for the owner

1. **How ill-formed octets are counted.** Today four rules: one a maximal subpart (this library),
   one an octet (ltr8-internet's labels, ltr8-iregex's positions, Go's decoder), and one an octet
   outside 80 to BF (ltr8-bytes and ltr8-http). *Recommended*: one a maximal subpart everywhere, the
   rule the owner set for this library, raised as an issue at each hub; it moves 254 + 33 + 8 + 1
   cases. ltr8-iregex's hub is not told until ltr8-internet shows how the direction works out, by
   `CLAUDE.md`.
2. **The standards' own limits.** A label's 63, a name's 253 and a local part's 64 are octets by
   their RFCs. *Recommended*: they stay in octets; RFC 5321 gives the 64 in octets, and
   `mailbox-options.mode.51` would move if it were read as code points. Punycode's 256 is the
   library's: *recommended* that it count code points, as a write already does by
   `length-limits.md`.
3. **What code points do to the defaults' reasons.** `length-limits.md` says that octets measure
   memory and time alike in every language. A limit of `n` code points admits `4n` octets in Go
   and Rust, `2n` UTF-16 units, and `4n` bytes of a Python `str`, so the upper bound becomes 32
   times the default in octets. *Recommended*: keep the figures, which are counts a person makes,
   and restate the reason: the limit bounds what a person wrote, and the cost a port states is
   measured at four octets a code point. The identifier's reason, "three octets of UTF-8 a
   character", falls away. Three things then break: ltr8-http's scan past 8,192 octets,
   ltr8-internet-rust's `u16` at `template.rs:269`, and the guard tests that a refusal reads
   nothing.
4. **What a host cannot answer.** The hub's contract asks three things that no capability lets
   these ports decline:
   - *The steps*, over UTF-16 indexes. Python's index is a code point's and Go's and Rust's an
     octet's, and each host has its own step. *Recommended*: a capability of the hub's, marking the
     four step formats (1,552 cases), that the three declare; the steps are Java's and JavaScript's
     loop. The other way is `[]uint16` and `&[u16]` forms, which the hosts answer exactly.
   - *The first lone surrogate* of a Go `string` or a Rust `&str`, which cannot hold one.
     *Recommended*: a capability marking the format (243 cases).
   - *A negative limit or index* in Rust's `usize`. *Recommended*: `usize`, and a capability
     marking an option below 0 (229 cases). The other way is `i64`, which no Rust caller has.
5. **Whether a surface row may name the host's own**, as Go's `len(s)`, Rust's `s.len()` and
   Python's `len(text)`. *Recommended*: yes; the reader asks the host's form, and the port wraps
   nothing that the host answers.
6. **A quotation against "a refusal holds nothing of the text".** Every Go, Rust and Python port but
   iregex promises that its refusal holds nothing of the text and is safe to log, and tests it.
   *Recommended*: a refusal still holds no text, and its message none; a caller who wants the
   quotation calls `quote` on the text it holds. Where a library quotes, as ltr8-iregex does, it
   quotes by this library. If the owner wants the quotation in every message, the lesson of
   `port-setup.md` is restated as "nothing beyond the quotation's 40 code points".
7. **Two surrogates in a Python `str`.** A high one and a low one after it are two code points in
   Python and one pair in Java. *Recommended*: Python answers its own code points, two lone
   surrogates of six octets, and the hub's `docs/differences.md` says so.
8. **The two released libraries.** Code points change ltr8-iregex's and ltr8-unicode-identifier's
   messages and make a `min_length` refuse more. *Recommended*: in their next minor version, with
   the change in the changelog, since no text accepted today is refused by a `max_length`.
9. **Rust's limit type in the other libraries.** ltr8-number-rust's public `Limit::Bytes` and the
   setters named `bytes` and `octets` are renamed. *Recommended*: in the same pass, before 1.0.0.

## What the owner decided

On 2026-12-15 the owner settled the questions above:

1. Ill-formed octets count as this library counts them, one a maximal subpart, everywhere.
2. The standards' own limits stay in octets: a label's 63, a name's 253 and a local part's 64.
   Punycode's 256 counts code points.
3. What code points do to the defaults' reasons, and to the upper bound in octets, is reviewed when
   the libraries take their dependency on this one.
4. The hub has the three capabilities: the steps over UTF-16 indexes, the first lone surrogate of
   a text that cannot hold one, and an option below zero.
5. A surface row may name the host's own expression.
6. A refusal holds nothing of the input, in every ltr8 library, an I-Regexp pattern among them: no
   quotation, no field of the text and no cause from the host; a reason, an index and a length or
   count alone. The owner ruled so later on 2026-12-15, in place of a first ruling of that day that
   a refusal quote the text by this library's quotation unless the text were commonly secret.
   `quote` stays the caller's tool, and no refusal uses it. ltr8-unicode-units moved first: its
   hub's cases README states the rule (What a refusal holds, ltr8-unicode-units#21), and its Java,
   TypeScript and Rust meet it.
7. Python answers two surrogates as its own two code points, and the hub's `docs/differences.md`
   says so.
8. No library is released, and no version set, until the owner says so.
9. The Rust names in octets, such as ltr8-number-rust's `Limit::Bytes`, are raised with the owner
   before 1.0.0.

After a review of the five ports for consistency and readiness, the owner decided these later on
2026-12-15:

10. A Go `string` that is not UTF-8 is answered as the hub's contract says: `utf8-octets` is its
    length in octets, `len(s)`, and each maximal subpart counts one code point and one UTF-16 unit,
    as the text a decoder writing one U+FFFD for each makes. A later version may revisit it.
11. A refusal's message states the reason, the index and the length, in every port. The Python's
    and the Rust's carried the length as a field and are mended to state it.
12. Every port's README links back to TSON in its Origin section.
13. Each port goes to 1.0.0, one library at a time, when the owner says so.

The two released libraries, ltr8-iregex and ltr8-unicode-identifier, move onto this one now, in
the next minor version of each, by the owner's ruling of 2026-12-15 (ltr8-io/ltr8-iregex#31 and
ltr8-io/ltr8-unicode-identifier#55). A length limit that is a library's own counts code points, its
figures unchanged, so no text accepted today is refused by a maximum length.

The Rust is written first, from 2026-12-15.

## What the hub needs first

- A `docs/differences.md`, which the contract names for each port's declarations, and does not
  exist.
- The capabilities of item 4, or forms of the steps for Python, Go and Rust.
- A line on the octets of a Go `string` that is no UTF-8 for `utf8-octets` and the UTF-16 formats:
  *recommended*, its length for octets, and each subpart one U+FFFD for UTF-16.
- The sentence on Rust's `Utf8Error` corrected (`cases/README.md:561`).
- Its README and `CONTRIBUTING.md` still say that nothing is written, and `surface.md:9` that the
  implementations are in TSON's repositories.
- A `docs/adding-a-port.md` that sends a writer to the contract, as `new-languages.md` asks of
  every hub.

## Who writes and reviews

As in `new-languages.md`: a Sonnet agent writes each port from the hub and `port-setup.md`, an Opus
agent that did not write it reviews it, and the manager merges when both are clean. One agent a
language at a time. The writer of the Rust starts once the hub has answered item 4.

The lessons of `port-setup.md` that bear most here:

- **The dearest text.** A quotation is bounded at 40 code points, so `escape` is the dear one: a
  text of U+E0020 escapes to nine characters a code point, `\u{E0020}`, where U+0000 takes six. The
  search tries each escaped range, octets of maximal subparts, and runs of each width. Each README
  gives the octets out for each octet in.
- **A kept value no larger than its size.** Rust shrinks the `String` of an escape that grew by
  pushing; Python and Go build it in one allocation of a size counted first.
- **Nothing of the text in a refusal.** Python's `UnicodeDecodeError` and `UnicodeEncodeError` hold
  the text in `object`, so the port raises outside the `except`. Rust 1.85 prints a whole `&str` in
  the panic of a slice inside a character. A refusal of `OUT_OF_RANGE` holds no text either.
- **No clock in a test.** That a bound reads no further than `4 × max` octets is held by a count of
  what was read, or Go's guard of protected pages, not by time.
- **CPython 3.11.0 to 3.11.4.** A plain class, `[\ud800-\udfff]`, found every first lone surrogate
  of the suite. If the port writes a possessive group for the escapes, the fault applies, and CI's
  `Python 3.11` runs 3.11.0.
- **Go's `encoding/json/v2`.** On 1.26 it needs `GOEXPERIMENT=jsonv2`; on 1.27 it builds by
  default. It refuses the escape of a lone surrogate and a string that is no UTF-8, where v1 gives
  U+FFFD. The suite holds neither, so the reader is on v1 at Go 1.26. A caller that unmarshals with
  v1 gives this library U+FFFD and not the octets, which the README says.
- **Rust's `compile_fail` twins.** `Utf8Reason` and the error are `#[non_exhaustive]`; each
  `compile_fail` doctest has a twin that compiles and differs by the line under test, so that it is
  seen to fail for the reason it names.
- **A table in the code is held by an input for each row.** Go's scan is held to `utf8.Valid` and to
  the suite over every leading octet from 80 with every second octet; Python's and Rust's are the
  host's.

## What was run

Scripts are in `/private/tmp/claude-501/s/090312439111/scratchpad/units-plan/verify/`.

- `flatten.py` wrote the suite at b23aadb as a table for Go and Rust; `counts.py` and `skips.py`
  counted the capabilities and the skips.
- `host_python.py`, on each Python from 3.11 to 3.15: every case of the counts, bounds, first lone
  surrogate, `utf8-text`, maximal subpart, UTF-16 index of a code point and name, by the host's
  calls of the first table.
- `escapes_python.py`, on each Python: the frozen set against `unicodedata`, `isprintable` and
  `repr`, over every code point.
- `py_misc.py`, `py_lone_re.py` and `wtf8.py`: two surrogates in a `str`, what the codecs' errors
  hold, the byte order mark, the regular expression, and a Go reading of a lone surrogate as octets.
- `gohost/` on Go 1.26.0 and 1.27.5: `utf8`, `utf16`, `bytes.ToValidUTF8`, `%U`, the steps over
  `[]uint16`, and the escape set against `unicode` and `strconv`. `gomisc/`: `%U` out of range,
  `ED A0 80`, `for range`, and `encoding/json/v2` with and without `GOEXPERIMENT`.
- `rshost/` on Rust 1.85.1 and 1.100.1: `from_utf8`, `Utf8Error`, `utf8_chunks`,
  `from_utf8_lossy`, the steps over `&[u16]`, the name, and the escape set against
  `char::escape_debug` and `is_control`. `rsmisc/`: `floor_char_boundary`, slicing inside a
  character, `char::from_u32`.

Not run: a CPython from 3.11.0 to 3.11.4; the Go, Rust and Python routes of a dependency before a
release; any measure of speed or memory.
