# ltr8-io-standards — the manager of the project managers

ltr8-io is a family of standard libraries, each an implementation of a published standard in
several programming languages. Every project is a hub repository and one port repository a
language, and each project has a manager session of its own, opened in its hub directory.

A session here sits above those managers. It sets up new projects and keeps every project's setup
consistent with the others. Where one piece of work runs over several libraries in one language,
it may manage that work (Across libraries, across languages). It writes no library code.

## Across libraries, across languages

A hub acts across programming languages: one library, in every port. A session here acts across
libraries. Both are ways to manage a port's work, and the work decides which.

| The work | Who manages it |
|---|---|
| A change to a library that affects its corpus or its implementation: an answer, the surface, a case, a difference between ports | The library's hub, since every port has to agree |
| The same work over several libraries in one programming language: an import, the build, CI, how the suite is fetched, a test technique, feedback from one reading of them all | One agent across those libraries, here |

- Managing here is managing as a hub does: a worker writes, an assessor who did not write it
  reads, and the manager merges when the assessment is clean. A release waits for the owner.
- What such work finds in a library's corpus or implementation is raised as an issue at that
  library's hub, and is the hub's to settle. Where the owner says so, a port's own fix is managed
  here, and the hub keeps the suite's cases and the other ports' part.
- The owner says which work is managed here. It is the import of the seven Java ports and of the
  seven TypeScript ports from the TSON implementations, in December 2026, with the fixes their pull
  requests waited on; and then what the seven libraries need before 1.0.0, in their hubs as well:
  the suite, its tools and the documents (The direction). It is also the conversion of the Java
  ports of eight libraries from parsers to formats, in December 2026
  (ltr8-io/ltr8-io-standards#99), on the owner's words that ltr8-io/ltr8-uuid-java#23 records: "I
  think we've got enough to keep going to other ltr8-\*-java libraries? Kick off an agent per
  library?"
  It is also the forms of a UUID's text in the hub and the five ports of ltr8-uuid
  (ltr8-io/ltr8-uuid#62), item 1 of the manager's list of what is to be settled before the next
  release, on the owner's words of 2026-12-31: "track the rest and start on item 1." It is also
  that list's item "ltr8-internet: Punycode past 256 code points in the Java and the TypeScript"
  (ltr8-io/ltr8-internet#79), on the owner's words of 2026-12-31: "agree that this should be done
  next." The rest of that list is tracked in ltr8-io/ltr8-io-standards#118, and each item waits for
  the owner's word.

## The projects

| Project | Standard | Hub directory | Ports | State |
|---|---|---|---|---|
| ltr8-iregex | I-Regexp, RFC 9485 | `../hubs/ltr8-iregex` | Java, TypeScript, Python, Go, Rust | 1.1.0 released by all five; the Java, the TypeScript and the Python released 1.0.0 before it |
| ltr8-unicode-identifier | UAX #31, UAX #15, UTS #39 | `../hubs/ltr8-unicode-identifier` | Java, TypeScript, Python, Go, Rust | 1.1.0 released by all five; the Java and the TypeScript released 1.0.1 before it |
| ltr8-uuid | UUIDs, RFC 9562 | `../hubs/ltr8-uuid` | Java, TypeScript, Python, Go, Rust | 1.0.0 released by all five, on 2026-12-17 |
| ltr8-bytes | Base encodings, RFC 4648 | `../hubs/ltr8-bytes` | Java, TypeScript, Python, Go, Rust | 1.0.0 released by all five, on 2026-12-17 |
| ltr8-datetime | Dates, times and durations, RFC 3339 | `../hubs/ltr8-datetime` | Java, TypeScript, Python, Go, Rust | 1.0.0 released by all five, on 2026-12-17 |
| ltr8-http | HTTP field values: the media type, RFC 6838, RFC 9110, RFC 6839 | `../hubs/ltr8-http` | Java, TypeScript, Python, Go, Rust | 1.0.0 released by all five, on 2026-12-17 |
| ltr8-internet | Network identifiers: RFC 3986, RFC 3987, RFC 4291, RFC 4632, RFC 9542, IDNA2008, RFC 5322 | `../hubs/ltr8-internet` | Java, TypeScript, Python, Go, Rust | 1.0.0 released by all five, on 2026-12-17; the Java and the TypeScript 1.0.1 the same day |
| ltr8-number | A number's text: RFC 8259 and wider forms | `../hubs/ltr8-number` | Java, TypeScript, Rust, Go, Python | 1.0.0 released by all five, on 2026-12-17 |
| ltr8-jsonpointer | JSON Pointer, RFC 6901 | `../hubs/ltr8-jsonpointer` | Java, TypeScript, Python, Go, Rust | 1.0.0 released by all five, on 2026-12-17 |
| ltr8-unicode-units | Text in Unicode's units: code points, UTF-8 bytes, UTF-16 units, and a quotation for a caller's message | `../hubs/ltr8-unicode-units` | Java, TypeScript, Python, Go, Rust | 1.0.0 released by all five, on 2026-12-15 and 2026-12-16; the Go and the Rust 1.0.1 since |
| ltr8-http-structuredfields | Structured Field Values for HTTP, RFC 9651 | `../hubs/ltr8-http-structuredfields` | Java; the other languages await the owner | hub and the Java's repository created 2026-12-22 as ltr8-http-structured-fields, renamed 2026-12-23; the Java's first implementation on its `main`, not released, built against the unreleased `main` of ltr8-number, ltr8-datetime and ltr8-bytes |

ltr8-http-structuredfields reads and writes the Structured Field Values of RFC 9651, which a draft
in Java had read inside ltr8-http (ltr8-io/ltr8-http-java#28). The owner decided on 2026-12-22 that
it is a project of its own: "I agree it shouldn't. It re-implements various mini-parsers that could
be imported from other ltr8-* and it is large enough to be its own project." Its name then:
"\"ltr8-http-structured-fields\" agree.. any length restrictions on library names like maven
central/pypi/etc?" That it imports from ltr8-number, ltr8-datetime and ltr8-bytes through options
and readers they add: "In terms of the imports vs building your own. ltr8-number should have an
option for accepting leading zeros.  and datetime should have a epoch seconds reader.  So its also a
question of providing lenient options to parsers." And of a Date's digits, on
ltr8-io/ltr8-datetime#58: "\"ltr8-datetime: a digit bound for the Date.\" agree.. don't put a
dependency on ltr8-number though." Its hub was created the same day, under the name of then, on the
owner's word: "create a hub project for ltr8-http-structured-fields  and have it start on the
corpus." Its Java port's repository was created the same day, on the owner's word: "create the
ltr8-io/ltr8-http-structured-fields-java. repo." Its first implementation is on its `main`, not
released, and reads every case of the hub's suite at the commit it pins, which is written to version
2 of the case format; the hub's `main` is at version 3. It builds against ltr8-number, ltr8-datetime
and ltr8-bytes at commits of their Java ports' `main`, which no release holds yet, so it cannot be
released before they are. Its package, `io.ltr8.http.structuredfields`, is its writer's, on the
owner's words "structuredfields is probably a good idea.. what would it look like across languages?
ltr8-structuredfields?" The project was created on 2026-12-22 as ltr8-http-structured-fields, and
renamed on 2026-12-23 on the owner's word: "close ltr8-http-java#28 and rename to
ltr8-http-structuredfields". So the hub is ltr8-io/ltr8-http-structuredfields and the Java port
ltr8-io/ltr8-http-structuredfields-java; GitHub redirects the old names. The draft,
ltr8-io/ltr8-http-java#28, is closed unmerged. The Java package is unchanged. Nothing else of it is
decided: its open decisions are its hub's first issue, ltr8-io/ltr8-http-structuredfields#1.

The Java and the TypeScript of the seven libraries of atoms and values were imported from the TSON
implementations in December 2026. Their Python, Go and Rust were written from each hub:
ltr8-number's first (`docs/number-pilot.md`), then by 2026-12-15 the 23 of `docs/new-languages.md`,
which are the Python, Go and Rust of the six others and of ltr8-unicode-identifier, and the Go and
Rust of ltr8-iregex. The hub of the second project is `ltr8-unicode-identifier`, singular. The
website is `../ltr8-io`, which another agent keeps from the hubs.

On the owner's machine the clones are sorted by kind, since 2026-12-18. A hub's directory is
`../hubs/<hub>`, and a port's is `../<language>/<hub>-<language>`: `../java` holds eleven ports,
and `../typescript`, `../python`, `../go` and `../rust` ten each. `../github` is the
organisation's `.github` repository. No hub is beside its ports, and the hubs' and the ports' own
scripts and documents still name a sibling directory, but ltr8-http-structuredfields', made after
the move ([`docs/project-model.md`](docs/project-model.md), On the development machine).

ltr8-unicode-units was created on 2026-12-15 as ltr8-unicode-text and renamed the same day, on the
owner's word; GitHub redirects the old names. It counts and judges text in Unicode's units and
quotes text for a caller's message. It holds no Unicode data that changes between versions:
graphemes, normalization and case are ltr8-unicode-identifier's. Its hub is managed by another
session. The owner has decided these of it:

- The ltr8 libraries count a text's length in code points, through this library.
- A refusal holds nothing of the input, in every ltr8 library: no quotation, no field of the text
  and no cause from the host, but a reason, an index and a length or count. This library's
  quotation, one set of escapes the same in every port at one minor version, is a caller's tool; a
  minor release may change it.
- A negative limit is answered and not refused, a byte order mark is kept, and each ill-formed
  subpart of UTF-8 counts as one code point (Unicode section 3.9).

The move to code points, and to a refusal that holds nothing of the input, was one pass over the
libraries. It began on 2026-12-15, when the 23 ports of Python, Go and Rust were merged
(`docs/new-languages.md`), and every port of the nine had moved by 2026-12-16: each counts its
limits in code points, and depends on ltr8-unicode-units where it would call it. None of it is
released. `docs/length-limits.md` counts in code points.

The Java ports of eight libraries hold formats on their `main` since 2026-12-27, in place of their
parsers, and none is released: ltr8-io/ltr8-uuid-java#23, ltr8-io/ltr8-jsonpointer-java#24,
ltr8-io/ltr8-http-java#29, ltr8-io/ltr8-unicode-identifier-java#51,
ltr8-io/ltr8-datetime-java#25, ltr8-io/ltr8-bytes-java#24, ltr8-io/ltr8-internet-java#29, and
ltr8-io/ltr8-number-java#31 and ltr8-io/ltr8-number-java#32. The hubs of ltr8-number and
ltr8-bytes changed for them the same day: ltr8-io/ltr8-number#86, ltr8-io/ltr8-number#87,
ltr8-io/ltr8-number#88 and ltr8-io/ltr8-bytes#59. The rules are
[`docs/project-model.md`](docs/project-model.md), A format. The next release of each is a minor one,
1.1.0, and 1.2.0 for ltr8-unicode-identifier, by the owner on 2026-12-27 (`docs/project-model.md`,
Versions); no version is set on the `main` of any, and the release drafts below set one on branches
of their own. The TypeScript, Python, Go and Rust ports were put on hold by the owner on 2026-12-28:
"restart any hub work and any Java work. leave the ports on hold for now." All 32 of them, of the
same eight libraries, have since had formats merged on their `main` in place of their parsers,
between 2026-12-28 and 2026-12-29, and none is released. No draft pull request for the formats is
open in any of them.

How a suite states a write under a format was ruled by the owner on 2026-12-27, in
ltr8-io/ltr8-io-standards#102: the case format goes to version 3, the contract and the shared tool
here first, then ltr8-datetime as the pilot, and ltr8-number last. Version 3 was written by
ltr8-io/ltr8-io-standards#104 and amended in place seven times, by ltr8-io/ltr8-io-standards#105,
ltr8-io/ltr8-io-standards#106, ltr8-io/ltr8-io-standards#107, ltr8-io/ltr8-io-standards#108,
ltr8-io/ltr8-io-standards#110, ltr8-io/ltr8-io-standards#113 and ltr8-io/ltr8-io-standards#122,
the sixth corrected in place by ltr8-io/ltr8-io-standards#115 (`docs/case-format.md`, The
versions). Every hub moved to it between 2026-12-27 and 2026-12-28, ltr8-datetime first
(ltr8-io/ltr8-datetime#62), and ltr8-number last, in two parts (ltr8-io/ltr8-number#97 and
ltr8-io/ltr8-number#98). So the ten hubs of the case format are at version 3. The ten are synced
to the seventh amendment, each by a documents pull request merged on 2026-12-31:
ltr8-io/ltr8-internet#101, ltr8-io/ltr8-uuid#70, ltr8-io/ltr8-unicode-identifier#108,
ltr8-io/ltr8-http#72, ltr8-io/ltr8-datetime#73, ltr8-io/ltr8-bytes#73, ltr8-io/ltr8-number#108,
ltr8-io/ltr8-jsonpointer#65, ltr8-io/ltr8-unicode-units#55 and
ltr8-io/ltr8-http-structuredfields#17. ltr8-iregex's suite is not of the case format: it is the
model the format generalises from (`docs/case-format.md`).

The suite's reader of nine Java ports reads version 3 on their `main`, not released:
ltr8-io/ltr8-datetime-java#26, ltr8-io/ltr8-uuid-java#25, ltr8-io/ltr8-jsonpointer-java#25,
ltr8-io/ltr8-http-java#30, ltr8-io/ltr8-bytes-java#25, ltr8-io/ltr8-internet-java#31,
ltr8-io/ltr8-unicode-identifier-java#52, ltr8-io/ltr8-number-java#38, after its count fix
(ltr8-io/ltr8-number-java#37), and ltr8-io/ltr8-unicode-units-java#19. The reader of
ltr8-http-structuredfields-java reads version 2 and has not moved.

The five option names released at 1.0.0 that broke the rule of Options are corrected on every
port's `main`, and in no release: ltr8-internet's `refuse_idn`, `refuse_relative`,
`refuse_fragment` and `refuse_no_port` (ltr8-io/ltr8-internet#80), and ltr8-http's
`refuse_parameters` (ltr8-io/ltr8-http#56). Each of the two issues is labelled `awaiting release`.
Every hub has that label since 2026-12-30: it marks an issue whose change is on every `main` it
names and waits for a release ([`docs/hub-setup.md`](docs/hub-setup.md), Labels).

The rule of a refusal's index (ltr8-io/ltr8-io-standards#112) is held on the `main` of every port it
changed, and in no release: ltr8-http's five, by ltr8-io/ltr8-http-java#34,
ltr8-io/ltr8-http-typescript#27, ltr8-io/ltr8-http-python#19, ltr8-io/ltr8-http-go#18 and
ltr8-io/ltr8-http-rust#17, and ltr8-internet's Python, Go and Rust, by
ltr8-io/ltr8-internet-python#20, ltr8-io/ltr8-internet-go#20 and ltr8-io/ltr8-internet-rust#23.
ltr8-internet's Java and TypeScript held it already. The ten hubs hold the contract that states it,
synced from ltr8-io/ltr8-io-standards#113 and again from ltr8-io/ltr8-io-standards#115. The issue
stays open until the ports are released.

A host and port's syntax refusal is handed the host's reason in the four ports whose format takes a
caller's refusal, on their `main` and in no release (ltr8-io/ltr8-io-standards#114):
ltr8-io/ltr8-internet-java#35, ltr8-io/ltr8-internet-typescript#34, ltr8-io/ltr8-internet-python#21
and ltr8-io/ltr8-internet-go#21. The Rust carries the host's reason in the reason itself,
`Host(HostReason)`. The owner, of starting it in the four ports, on 2026-12-30: "yes.. go ahead."
The shape is the manager's. In the Java it removes `HostPortSyntaxException.detail(text, from, to,
reason, index)`, which 1.0.1 has, for `detail(text, from, to, reason, index, host)`: a break its
`CHANGELOG.md` records.

A UUID's text has three forms, each read and written by a format of its own (ltr8-io/ltr8-uuid#62):
`HYPHENATED`, RFC 9562's 36 characters and the default; `COMPACT`, the 32 digits; and `BRACED`, the
36 inside `{` and `}`, the curly braced GUID string of [MS-DTYP] section 2.3.4.3. The owner, on
2026-12-29: "use COMPACT. yes.. reads either and writes lower case. A value's own text is its own
under its language. Don't add a BRACE.. widen SEPARATOR.  each form as a format of its own... so a
BRACED form does not accept a non-braced form." And of starting it, on 2026-12-31: "track the rest
and start on item 1." The hub's suite states the two new forms as the formats `uuid-compact` and
`uuid-braced`, beside `uuid` (ltr8-io/ltr8-uuid#66, 5,042 cases at `b053b6b`, `uuid`'s 1,974
unchanged), and its documents name each port's form (ltr8-io/ltr8-uuid#67). Every port holds the
option `form` on its one format, on its `main` and in no release: ltr8-io/ltr8-uuid-java#28,
ltr8-io/ltr8-uuid-typescript#22, ltr8-io/ltr8-uuid-python#18, ltr8-io/ltr8-uuid-go#19 and
ltr8-io/ltr8-uuid-rust#16. No reason was added: `SEPARATOR` is widened to the braces. A format reads
and writes its own form alone, reads a digit in either case and writes lower case. The manager chose
the suite's format names, one format type a port with the option `form`, the Python's values in
lower case, the Rust's syntax error carrying the form as a public field, since its format takes no
caller's refusal, and the release of the forms with the next minor. The issue is labelled `awaiting
release` and stays open. The cases of `uuid` held a `+` in a digit's place only at the last digit
and a `_` in no digit's place, so a port that reads with its host's hexadecimal parser after a
length check could pass them all. The owner, of adding them, on 2026-12-31: "yes.. add the tests."
ltr8-io/ltr8-uuid#68, merged the same day, the hub's `main` then at `5c1fb85`, adds 19 cases, each
refused for `DIGIT`: a `+` and a `_` in a digit's place, the first digit of each group among them.
The suite holds 5,061 cases: `uuid`'s 1,985, `uuid-compact`'s 1,478 and `uuid-braced`'s 1,598. That
the two new formats gained the group-start cases beside `uuid` is the manager's reading of the
owner's word. Every port pins that commit on its `main` and passes every new case, with no library
code changed: ltr8-io/ltr8-uuid-java#29, ltr8-io/ltr8-uuid-typescript#23,
ltr8-io/ltr8-uuid-python#19, ltr8-io/ltr8-uuid-go#20 and ltr8-io/ltr8-uuid-rust#17.

Every port of ltr8-internet refuses Punycode past 256 code points as a limit, read and written, with
the figure (ltr8-io/ltr8-internet#79). The Java and the TypeScript do so on their `main`, in no
release. The Java, by ltr8-io/ltr8-internet-java#36, gains `Idna.readPunycode` and
`Idna.writePunycode`, which throw. Its `PunycodeParserException` is sealed over
`PunycodeSyntaxException`, of a reason and an index, and `PunycodeLimitException`, of `TOO_LONG`,
the bound 256, and the index 0 of a text read and -1 of a text written. Its
`InternetTextException.Reason` gains `CODE_POINT`, for a text holding a lone surrogate written.
`Idna.decodePunycode` and `Idna.encodePunycode` stay, each an `Optional`. The TypeScript, by
ltr8-io/ltr8-internet-typescript#35, gains `writePunycode`, which throws the `PunycodeLimitError`
past the limit, with no index, and an `InternetTextError` of `CODE_POINT` for a lone surrogate. Its
`PunycodeLimitError`'s `index` is declared optional, absent of a text written: against 1.0.1, one
change of type that breaks a caller at compile time, which its `CHANGELOG.md` records. Its
`InternetTextReason`'s `CODE_POINT` breaks no caller of 1.0.1, since `InternetTextReason` and
`InternetTextError` are new since that release. And `encodePunycode` of a text holding a lone
surrogate answers `undefined` where 1.0.1 answered a string: a change to a released answer, which
its `CHANGELOG.md` records. The hub's documents name both (ltr8-io/ltr8-internet#100). No case
changed: the suite stated these answers already. The owner, of the item in
ltr8-io/ltr8-io-standards#118, on 2026-12-31: "agree that this should be done next." The shape is
the manager's: forms that throw, added beside the forms that answer nothing, which keep their types.
The issue is labelled `awaiting release` and stays open.

The other seven items of ltr8-io/ltr8-io-standards#118's section on the surface are closed as
documented. The owner, of that issue, on 2026-12-31: "reading issue #118 the other recommendations
are leave or document.. so go ahead an document where required to close those items off." Each
recommendation is the manager's.

- ltr8-unicode-identifier's syntax refusal is handed a `rule` where every other library's is handed
  a reason. It is kept (`docs/project-model.md`, A format, Refusals; the hub's `docs/surface.md`).
- The Java of ltr8-internet removes 1.0.1's `HostPortSyntaxException.detail(text, from, to, reason,
  index)`. It stays removed, and its `CHANGELOG.md` records it.
- What a library's own refusal makes of a host's reason that does not fit is left as ltr8-internet's
  `docs/differences.md` states it.
- The Rust of ltr8-uuid keeps its constraint refusal's variant and version bits. The contract is
  amended to allow them (`docs/case-format.md`, Judging a case), and the hub's `docs/differences.md`
  and `docs/surface.md` say so.
- ltr8-datetime's `MONTHS_RANGE` below zero: the table of `docs/limits.md` is corrected, and so is
  the hub's table of limits, -2^31 to 2^31 - 1. The Rust's suite adapter states the end by the
  text's sign (ltr8-io/ltr8-datetime-rust#18, tests alone, on its `main` and in no release).
- In the TypeScript of ltr8-http and ltr8-internet, a removed option key throws a `TypeError` that
  names the key in its place. It is kept, each port's `CHANGELOG.md` records it, and ltr8-http's
  `docs/surface.md` names `allowParameters`.
- ltr8-http's parameter under `refuse_parameters` is refused for the reason `PARAMETER`. It is kept,
  and the hub's `conformance/cases/README.md` states it.

A review of the Java libraries of formats before the release was put to the owner, section by
section. Of its section A, on 2026-12-31: "1. agree, to be done when ready.  2. I'm not concerned,
I'm sure int holds the required ranges. 3. Review and provide recommendations. 4,5 and 6. review
and recommendations too (should I reconsider any rulings here)? Section B and C to follow." Of the
manager's four recommendations on its points 3 to 6, the same day: "yes.. go ahed." Each is the
manager's, and each is a rule of the notes:

- a value function may not answer null (What the owner has decided; `docs/project-model.md`, The
  reads);
- every `limit` hook is handed the limit, its figure and an index, -1 or absent where the limit
  names no place, of a read and of a write (`docs/project-model.md`, Refusals; `docs/limits.md`);
- `bound()` is the figure of the option that was broken wherever that figure is a whole number,
  and -1, or the port's none, for a set and for a bound held in the value's own type
  (`docs/limits.md`, What a port answers);
- a ceiling bounds an option, and a limit is a bound no option names: a text past a `max_length` at
  its ceiling is refused for `MAX_LENGTH`, and a format is to answer its ceiling
  (`docs/limits.md`, `docs/length-limits.md`). A new kind of refusal and a new hook are, like an
  enum's member, open in a minor and closed in a patch (`docs/project-model.md`, Versions).

The four rules are held on the `main` of the eight Java ports, in no release:
ltr8-io/ltr8-http-java#35, ltr8-io/ltr8-datetime-java#29, ltr8-io/ltr8-bytes-java#28,
ltr8-io/ltr8-internet-java#37, ltr8-io/ltr8-uuid-java#30, ltr8-io/ltr8-jsonpointer-java#27,
ltr8-io/ltr8-unicode-identifier-java#54 and ltr8-io/ltr8-number-java#42.

- The null: a value function's null throws with the message `the value function answered null` in
  every one. ltr8-bytes' reads and ltr8-number's rational and complex reads throw where they
  answered the null.
- The limit hook: ltr8-number's `DecimalFormat.WriteRefusal.limit` and
  `ComplexFormat.WriteRefusal.limit` gain an `int index`, handed -1.
- The bound: ltr8-datetime's `FRACTION_DIGITS` and a count of seconds' four bounds carry the
  option's figure. ltr8-internet's `HostPortConstraintException.bound()` and
  `CidrConstraintException.bound()` are new, the IRI's, the mailbox's and the template's `bound()`
  is a `long`, and `MAX_LEVEL`'s bound is the option.
- The ceiling: every Java format with a `maxLength` answers `maxLengthCeiling()`, the largest
  `maxLength` its builder takes. ltr8-uuid has no such format.

In the other languages the bound and the limit hook's index changed where a port did not hold
them, on their `main`, in no release. ltr8-datetime's bound: ltr8-io/ltr8-datetime-typescript#27,
ltr8-io/ltr8-datetime-python#20 and ltr8-io/ltr8-datetime-go#20; the Rust held it already.
ltr8-internet's bound: ltr8-io/ltr8-internet-typescript#36, ltr8-io/ltr8-internet-python#22 and
ltr8-io/ltr8-internet-go#22; the Rust held it already. ltr8-number's limit hook's index:
ltr8-io/ltr8-number-typescript#28 and ltr8-io/ltr8-number-python#27; the Go and the Rust held it
already. The rule of the null held already in the TypeScript and the Python of all eight libraries,
each a `TypeError`, found by running each. The Go and the Rust tell a value from a refusal by their
types. The Rust of ltr8-datetime carries a bound held in the value's own type as that type,
`DateTimeBound` and `SpanBound`: the format's option, and nothing of the text. The notes allow it,
as the manager's reading (`docs/limits.md`, What a port answers). The ceiling is answered by the
Java alone: the TypeScript, the Python, the Go and the Rust answer none, and whether they are to
is the owner's.

The shared Python suite reader's hold that a refusal carries nothing of the input flagged, once a
count of seconds' bound was in the error, a window of three characters of the input inside the
bound's own spelling (`epoch-seconds-options.single.17`). The manager decided to change the reader,
in ltr8-io/ltr8-datetime-python#20. An occurrence wholly within the spelling of a figure the reader
expects of the refusal, where the error carries it, is the library's own. Where the reader finds
such spans, a whole text is no longer excused for being equal to a figure. The assessment found no
leak the old reader caught that gets past the new one. The two shared files, `tests/hub/suite.py`
and `tests/hub/test_reader.py`, were then copied byte for byte into the other eight Python ports,
tests alone, each suite's line the same before and after: ltr8-io/ltr8-uuid-python#21,
ltr8-io/ltr8-bytes-python#19, ltr8-io/ltr8-http-python#21, ltr8-io/ltr8-internet-python#24,
ltr8-io/ltr8-number-python#29, ltr8-io/ltr8-jsonpointer-python#19,
ltr8-io/ltr8-unicode-identifier-python#21 and ltr8-io/ltr8-unicode-units-python#11. All eight are
merged. The shared Go reader has the same collision: it reads a text of an even count of six or
more digits as base16 octets. The Go of ltr8-datetime sets four texts aside in its own adapter.
The shared Go reader is not changed, and whether it is to change is the owner's.

The documents of the review's sections C and B are on the `main` of the eight Java ports, documents
alone, each port's `javap -p -c` the same before and after: ltr8-io/ltr8-datetime-java#30,
ltr8-io/ltr8-http-java#36, ltr8-io/ltr8-number-java#43, ltr8-io/ltr8-internet-java#38,
ltr8-io/ltr8-bytes-java#29, ltr8-io/ltr8-uuid-java#31, ltr8-io/ltr8-jsonpointer-java#28 and
ltr8-io/ltr8-unicode-identifier-java#55. No Java port holds a benchmark harness, nor did one in its
history, nor the TSON repository at the import. So each README names the build its speed figures are
of, and says that no format has been timed. Tests hold the figures of allocation. Each README's
table of what the formats replace moved to its `CHANGELOG.md`. Every finding of section B was
verified at `main`, and each is left or documented, but two that are the owner's: ltr8-number-java's
`Rational` and `Complex` take null parts, for which the manager recommends a null check, and
ltr8-internet-java's `MacAddress` is a public class with no public member.

The eight hubs' documents state what each port's `main` holds of the four rules, documents alone:
ltr8-io/ltr8-jsonpointer#66, ltr8-io/ltr8-unicode-identifier#109, ltr8-io/ltr8-internet#102,
ltr8-io/ltr8-http#73, ltr8-io/ltr8-bytes#74, ltr8-io/ltr8-uuid#71, ltr8-io/ltr8-number#109 and
ltr8-io/ltr8-datetime#74. ltr8-number's state the limit `WIDTH` as well.

Found on the way, and not settled:

- ltr8-number's limit `WIDTH` is its Java's, its Go's and its Rust's: a read to a 32-bit float
  through a float format of binary64, of the bound 32 and the index of the number's first
  character. The TypeScript and the Python have no such read. Every other limit is judged before
  the bounds in every port that has the read: `RANGE`, of the 64-bit reads of all five, the Java's
  narrower reads and the TypeScript's `readSafeInteger`, and a decimal's `EXPONENT`, of all five.
  So is `WIDTH` in the Java and the Rust. The Go judges its `WIDTH` after the bounds: under a `max`
  of 0.05, `0.1` is `WIDTH` in the Java and the Rust, and the constraint `MAX` in the Go. The suite
  states the order for `RANGE` and `EXPONENT`, and for `WIDTH` in no case. The hub's
  `docs/surface.md` and `docs/differences.md` state `WIDTH`, and the suite's list of limits does
  not. Whether the Go is to judge it first is the owner's; the manager recommends it
  (`docs/limits.md`).
- The contract's "What a refusal carries" (`docs/case-format.md`) lists the reason, the index, the
  constraint and a length's count, and not the bound, which "A refusal's figures" covers; and "A
  refusal's figures" names no default for a whole-number bound a case does not set. An eighth
  amendment would state both. It is not written, and is to be settled.
- ltr8-bytes' `docs/surface.md` says the absent index of `LENGTH` "awaits a ruling of its own",
  where `docs/project-model.md`, Where a refusal points, names it a reason of no place.
  ltr8-number's `docs/surface.md` has rows outside the refusals that describe the Go and the Rust by
  their parsers. Each is to be settled at its hub.

The owner, on 2026-12-31: "yes.. go ahed.  then follow it up with section C,B documentations follow
ups. Also prepare any release version bumps." Forty draft pull requests are prepared, one a port, of
the eight libraries in five languages. Each is on a branch `release/<version>`, titled
`Release <version>`: 1.1.0, and 1.2.0 for ltr8-unicode-identifier. Each sets the version where its
language keeps one, and heads its `CHANGELOG.md` section with the day as the literal `YYYY-MM-DD`.
None is merged, no version is on any `main`, no tag is made and nothing is published. A release
waits for the owner's word.

- Java: ltr8-io/ltr8-uuid-java#32, ltr8-io/ltr8-bytes-java#30, ltr8-io/ltr8-datetime-java#31,
  ltr8-io/ltr8-http-java#37, ltr8-io/ltr8-internet-java#39, ltr8-io/ltr8-number-java#44,
  ltr8-io/ltr8-jsonpointer-java#29 and ltr8-io/ltr8-unicode-identifier-java#56.
- TypeScript: ltr8-io/ltr8-uuid-typescript#24, ltr8-io/ltr8-bytes-typescript#23,
  ltr8-io/ltr8-datetime-typescript#28, ltr8-io/ltr8-http-typescript#28,
  ltr8-io/ltr8-internet-typescript#37, ltr8-io/ltr8-number-typescript#29,
  ltr8-io/ltr8-jsonpointer-typescript#23 and ltr8-io/ltr8-unicode-identifier-typescript#41.
- Python: ltr8-io/ltr8-uuid-python#20, ltr8-io/ltr8-bytes-python#18,
  ltr8-io/ltr8-datetime-python#21, ltr8-io/ltr8-http-python#20, ltr8-io/ltr8-internet-python#23,
  ltr8-io/ltr8-number-python#28, ltr8-io/ltr8-jsonpointer-python#18 and
  ltr8-io/ltr8-unicode-identifier-python#20.
- Go: ltr8-io/ltr8-uuid-go#21, ltr8-io/ltr8-bytes-go#17, ltr8-io/ltr8-datetime-go#21,
  ltr8-io/ltr8-http-go#19, ltr8-io/ltr8-internet-go#23, ltr8-io/ltr8-number-go#24,
  ltr8-io/ltr8-jsonpointer-go#19 and ltr8-io/ltr8-unicode-identifier-go#21.
- Rust: ltr8-io/ltr8-uuid-rust#18, ltr8-io/ltr8-bytes-rust#16, ltr8-io/ltr8-datetime-rust#19,
  ltr8-io/ltr8-http-rust#18, ltr8-io/ltr8-internet-rust#24, ltr8-io/ltr8-number-rust#20,
  ltr8-io/ltr8-jsonpointer-rust#15 and ltr8-io/ltr8-unicode-identifier-rust#16.

What preparing them found:

- No port depends on an ltr8 library at a version that is not released, so no order of release is
  forced. ltr8-internet depends on ltr8-unicode-identifier 1.1 in every language. Whether its 1.1.0
  is to require ltr8-unicode-identifier 1.2.0 is the owner's.
- Every port's pin is behind its hub's `main`, in `conformance/`, by `conformance/cases/README.md`
  and `conformance/tools/ltr8cases.py` alone: no case file differs.
- Each release section was read for a caller of the last release, and corrected on its release
  branch, in the changelog alone: an entry of the tests alone, a port described by another port, a
  sentence the version makes false, what breaks put first, and an entry that compared with a state
  of `main` that no release held. The comparisons kept were checked by running the last release's
  artifact from its registry. The rule is the manager's (`docs/port-setup.md`, `CHANGELOG.md`).
  ltr8-http-java released no 1.0.1, so its section compares with 1.0.0.
- At 1.0.0 the seven hubs of the release of 2026-12-17 were tagged `v1.0.0` first, each port then
  pinned its suite to the tagged commit, and the ports were released. `docs/project-model.md` (A
  change, from issue to release) and `docs/hub-setup.md` say a hub is tagged when every port has
  released. The order at the next minor release is the owner's to say.

A hub's table that a port's reader reads is checked by running the ports' suites against the
change before it is merged, though the change is of a document. ltr8-datetime's table of limits
was: the Java, the TypeScript, the Python and the Go passed with the same line as at their pin, and
the Rust failed nine cases of a positive period past the range until ltr8-io/ltr8-datetime-rust#18.

## The notes

| File | What it holds |
|---|---|
| [`docs/project-model.md`](docs/project-model.md) | The shape every project has: hub, ports, names, a parser's options, a format, issues, versions, the flow of a change, the owner's stops, the conventions, the website |
| [`docs/hub-setup.md`](docs/hub-setup.md) | A hub repository file by file, its GitHub settings, labels and milestones, and the two conformance designs |
| [`docs/port-setup.md`](docs/port-setup.md) | A port repository file by file, for Java, TypeScript, Python, Rust and Go: build, CI, release, `CLAUDE.md` and README sections |
| [`docs/inconsistencies.md`](docs/inconsistencies.md) | Where the two projects differ from each other, and what a new project has to choose between |
| [`docs/new-project-checklist.md`](docs/new-project-checklist.md) | The steps to stand up a new project, derived from the two, with the decisions that are the owner's |
| [`docs/length-limits.md`](docs/length-limits.md) | The default maximum length of each type, its upper bound, and the rule that sets them |
| [`docs/limits.md`](docs/limits.md) | A limit, which no option moves, as a kind of refusal of its own beside syntax and constraints: the eleven limits, the shape, the cases |
| [`docs/unicode-identifier-ports.md`](docs/unicode-identifier-ports.md) | What Python, Go and Rust answer for ltr8-unicode-identifier, their Unicode versions, and what the owner decided |
| [`docs/unicode-units-ports.md`](docs/unicode-units-ports.md) | What Python, Go and Rust answer for ltr8-unicode-units, the surface proposed, what each port would replace, and what the owner decided |
| [`docs/new-languages.md`](docs/new-languages.md) | The other libraries in Python, Go and Rust: who writes and reviews them, their order and their types |
| [`docs/case-format.md`](docs/case-format.md) | The case format of the hubs' stated cases, its decisions, its versions, and the current version's contract, which a hub's `conformance/cases/README.md` holds once it is written to it; an older version a hub is still written to is kept in `conformance/versions/`; the shared tools' tests run with `python3 -m unittest` from `conformance/tools/` of a checkout |
| [`conformance/tools/`](conformance/tools/) | The code those hubs share, `ltr8cases.py`, and `sync.py`, which copies it and the contract into each |
| [`templates/LICENSE`](templates/LICENSE) | The one `LICENSE` every repository of every project carries |

The notes describe the repositories at the commits `docs/inconsistencies.md` lists. A hub's own
`CLAUDE.md` is the authority on that project; where a note here and a hub disagree, the hub is
right and the note is corrected.

## What the owner has decided

These hold for every project, new and existing. Where an existing project does not yet hold one,
it is an open issue at that project's hub (`docs/inconsistencies.md`, Raised as issues).

- **No port is the reference.** The standard is. No hub calls a port "the original", and no port
  describes itself as written against another.
- **A port uses its host language's built-in type for the value, where there is one**, preferably
  an immutable one, over defining a new type. The port parses strictly itself, answers with the
  host's type, and adds what the type lacks as functions over it. Where the host has no such
  type, or its type cannot hold the standard's value exactly, the port defines its own. The family
  chooses how the standard is read, and the rule is the same in every port; the host chooses
  whether its type can hold all of it. Where the host's type holds the value but not all that the
  library makes of it, the port may answer with the host's type and lose the rest, so long as the
  hub's `docs/differences.md` states what is lost and how a caller keeps it (the owner, 2026-12-16,
  of the JDK's `OffsetDateTime`, which holds no mark of an unknown offset). The ports agree in their
  answers, not in their types.
- **A library's runtime dependencies are of the ltr8 family alone.** It may depend on another
  ltr8 library, and on nothing outside the family. Rust is the exception: a library there may depend
  on a crate for a value the language has no type for (`docs/number-pilot.md`). For normalization,
  ltr8-unicode-identifier may depend on `golang.org/x/text` in Go and on `unicode-normalization` in
  Rust, whose standard libraries have none (`docs/unicode-identifier-ports.md`).
- **A parser refuses with a typed syntax exception** that carries a stable reason code and an
  index, as ltr8-uuid's does, and nothing returns null. The refusal holds nothing of the input, and
  is safe to log. A check that answers a boolean, with no exception, may be needed beside it:
  ltr8-io/ltr8-uuid#3 is the case for one. A caller's value function may not answer null either.
  Every read through one throws as the host throws for a null: in the Java a
  `NullPointerException`, "the value function answered null", and in the TypeScript and the Python
  a `TypeError`; the Go and the Rust tell a value from a refusal by their own types. So an empty
  `tryReadValue` always means a refusal. It is the manager's recommendation, to which the owner
  answered on 2026-12-31 "yes.. go ahed."
  ([`docs/project-model.md`](docs/project-model.md), A format, The reads).
- **A limit is its own kind of refusal, beside syntax and a constraint.** A constraint is what a
  caller can move by an option, and a limit is what no option moves, so that the value needs
  another type or another reader. Each library has a sealed base for its refusals, and a library
  with a limit a limit kind; every limit and every `max_length` refusal carries its figure as data
  ([`docs/limits.md`](docs/limits.md)).
- **A length refusal carries the count.** Every library's own refusal for a length holds the count
  beside the bound, and the count is absent on every other constraint: the manager's
  recommendation, to which the owner answered on 2026-12-27 "yes.. agree."
  ([`docs/project-model.md`](docs/project-model.md), A format, Refusals). The count is a length's
  alone, and the bound is not: `bound()` is the figure of the option that was broken wherever that
  figure is a whole number ([`docs/limits.md`](docs/limits.md), What a port answers).
- **A boolean option is off when unset, and off is the standard's reading.** `allow_x` admits what
  the standard refuses, and `refuse_x` refuses what it admits. A choice between readings is a named
  value, and a bound or a set keeps the name of what it holds. An option that changes what the
  grammar reads gives a syntax refusal, with a reason and an index; one that judges the value read
  gives a constraint named for it. A bound on a run the grammar reads is refused as syntax, and a
  bound on the text's length or on the value as a constraint (the owner, 2026-12-22, on
  ltr8-io/ltr8-number#72). A host spells the name in its own case: `allowLeadingPoint`,
  `AllowLeadingPoint`, `allow_leading_point`. The five released names that break it, in
  ltr8-internet and ltr8-http, are corrected in 1.1.0 of each, raised as issues at those hubs (the
  owner, 2026-12-22: "I accept the allow_ vs refuse_ naming. I also agree they become syntax
  refusals."). The rule is in [`docs/project-model.md`](docs/project-model.md), Options.
- **Every type of a variable length has a maximum length by default, which a caller can raise to an
  upper bound of eight times it**, by the 80/18/2 rule: the default covers the usual 80%, the next
  18% takes a developer's explicit choice, and the last 2% is work for a parser of one's own. The
  sizes are in [`docs/length-limits.md`](docs/length-limits.md).
- **No class of a Java library implements `Serializable`**, and none uses any other part of Java's
  serialization: it is old, and advised against. An exception inherits it from `Throwable`. Its
  serialized form is no part of what a library promises, and no test holds it. No class declares a
  `serialVersionUID`, each build passes `-Xlint:-serial`, no field is typed for serialization's
  sake, and each library states that its refusals are not meant to be serialized and that no
  serialized form is kept between versions (the owner, 2026-12-16).
- **The ports give the same reason and index for the same text**, and not the same verdict alone,
  since more languages are to follow. A difference on purpose is in the hub's `docs/differences.md`.
  Where a fault is of a whole part of the text and the grammar gives no exact position, the index
  is the part's start (the owner, 2026-12-22; [`docs/project-model.md`](docs/project-model.md),
  Where a refusal points).
- **The index counts from the start of the text, not from `from`, and a negative index means the
  reason names no place.** Such a reason carries -1 where a port's index is an integer that cannot
  be absent, and an absent index otherwise, which a caller passes through unchanged. A write of a
  value refused for a reason a read gives carries that read's index, into the text the write would
  have made, and the index a caller's refusal is handed counts from the start of the text it is
  handed with. The owner said "that seems right." of the sentence on 2026-12-30, and "go ahead." of
  the manager's plan for it (ltr8-io/ltr8-io-standards#112;
  [`docs/project-model.md`](docs/project-model.md), Where a refusal points).
- **What turns on Unicode follows the host's version**, and no version is fixed for the family. Two
  hosts of different versions may part on a code point assigned between them. A library is kept so
  that it moves to each new version of Unicode.
- **All work goes through a pull request.** Nothing is committed to `main` directly, and `main`
  is protected in every repository so that it takes only a pull request whose checks passed.
- **A pull request of code is assessed by an agent that did not write it**, one that sees the
  project and the pull request and nothing else. A pull request of documentation alone needs no
  assessment.
- **The manager merges every pull request**, when its assessment is clean.
- **Only a release waits for the owner's word**: its version, its tag, and its publishing, which is
  the owner's own act. No new version is set anywhere, in a manifest or a document, until the owner
  has agreed that it is ready to be released. A commit to a branch waits for nothing. In Go a tag is
  itself the release, so a Go port is tagged with a minor version only when every port of the
  project is ready, and with a patch when it is ready itself.
- **The ports of a project agree on `MAJOR.MINOR`, and the patch is each port's own.** A minor
  version changes what a caller sees and is released in every port together; a patch fixes one
  port and is released in that port alone (`docs/project-model.md`, Versions).
- **An issue of documentation or configuration is closed as soon as its change is done.** Only an
  issue of code waits for a release. A README, another document or a configuration change is
  closed when it is on `main` in every repository it names.
- **Merged branches are cleaned up after the issue is closed.** The manager deletes the branches
  merged for a closed issue, on GitHub and in the local clones, in the hub and in each port.
- **Every port has a `CHANGELOG.md`**, of what each version changed for its users and the day it was
  released (`docs/port-setup.md`).
- **There is no `/shipit` skill**, in a hub or in a port.
- **Every project uses the same Apache 2.0 `LICENSE`**: [`templates/LICENSE`](templates/LICENSE),
  the same bytes in every repository, committed `100644`. It is apache.org's text without its
  leading blank line, with the appendix's copyright line filled in as
  `Copyright 2026 Litterat Pty Ltd`.
- **A hub is laid out as the ltr8-unicode-identifier hub is**: `docs/` and the `/port-work` and
  `/conformance` skills.

## The direction

The owner has set a direction, whose design is not signed off: "We should think of ltr8-* as core
libraries for any serialization engine, so we're pushing constraint building onto each and making
parsing variations in each serialization engine. So yes, move the remaining grammar in, and keep
parsers configurable." By it, ltr8-uuid was split wrongly where it left the version constraint in
TSON's parser. A shape for a configurable parser is being proposed to the owner from the TSON
Java implementation, and reaches a project through its hub, as a proposal for its surface.

The TSON implementations for Java and TypeScript prepared and confirmed the seven libraries of atoms
and values: ltr8-bytes, ltr8-datetime, ltr8-http, ltr8-internet, ltr8-jsonpointer, ltr8-number and
ltr8-uuid. Each is now in its own repositories. TSON moves to the published artifacts after 1.0.0,
and runs its own tests over each port before one is tagged.

Before 1.0.0 the owner wanted the length limits ([`docs/length-limits.md`](docs/length-limits.md))
in the six libraries that need them, the TypeScript's host names judged by the host's Unicode
(ltr8-io/ltr8-internet#24), and the follow-ups open at the hubs under the milestone 1.0.0. Every
port of the ten libraries was released on 2026-12-17, under this session's management. The hubs'
manager sessions stay stopped, by the owner.

These seven are the projects made under the family dependency rule, the refusal convention and this
direction. The hubs of ltr8-iregex and ltr8-unicode-identifier are not told of them until
ltr8-internet shows how they work out.

## Working here

- The existing hubs and ports are read, never edited, from here, except in work the owner has
  given this session to manage across libraries. Any other change one of them needs is raised as
  an issue at its hub, when the owner says to, for that project's manager.
- Creating a repository, changing a repository's settings, and anything sent to a registry each
  wait for the owner's word, each time.
- What is written here is verified by reading the file or running the command first.
- The house conventions apply: plain voice, short declarative sentences, no marketing, no emoji,
  prose wrapped at 100 columns, tables and URLs excepted.
