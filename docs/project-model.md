# The project model

What ltr8-iregex and ltr8-unicode-identifier have in common. A rule stated here is stated, in
nearly the same words, in both hubs' `CLAUDE.md`. Where the two differ, `inconsistencies.md` says
how.

## The shape

A project is one library in several languages that must behave alike. It is made of:

- **A hub**, a repository of its own that no port owns. It holds the project's issues, its
  conformance suite, its versions and the account across the ports. It holds no implementation.
- **A port a language**, each its own repository with its own build, tests, history, `CLAUDE.md`
  and release steps. A port's repository takes no issues.
- **Its pages on the website**, https://ltr8.io, which another agent builds from the hub and the
  ports' READMEs.

## On the development machine

Since 2026-12-18 the clones are sorted by kind, under one directory:

| Directory | What it holds |
|---|---|
| `hubs/` | Each project's hub, `hubs/<hub>` |
| `java/`, `typescript/`, `python/`, `go/`, `rust/` | Each language's ports, `<language>/<hub>-<language>` |
| `ltr8-io-standards/` | This repository |
| `ltr8-io/` | The website |
| `github/` | The organisation's `.github` repository |

Until then all repositories of a project were sibling directories, and what the hubs and the ports
hold was written for that. None of it has been changed. What it comes to:

- **A port reads its hub from GitHub**, at the commit it pins, and its tests pass with no hub on
  the machine. A fetch script that takes the commit from a sibling `../<hub>` where one holds it
  finds none, and fetches from GitHub: the Java ports' but ltr8-unicode-identifier's and
  ltr8-http-structuredfields', every Python port's, and the TypeScript, Go and Rust of
  ltr8-iregex. The Java of ltr8-http-structuredfields, made after the move, takes the commit from
  `../../hubs/<hub>` where that holds it.
- **So a port reads a hub's commit once it is pushed.** Before that, `LTR8_HUB_<NAME>` names the
  hub's checkout to the reader of a Python, Go or Rust port, but ltr8-iregex's, and of a TypeScript
  port, but ltr8-iregex's and ltr8-unicode-identifier's. The Rust of ltr8-unicode-units reads
  `LTR8_HUB_UNITS` instead (`tests/hub/main.rs`, `scripts/test-planted.sh`), and the Rust of
  ltr8-iregex reads `LTR8_IREGEX_SUITE`, which names a hub's `conformance/cases`
  (`tests/conformance/suite.rs`). In the Go of ltr8-unicode-identifier, `normalization_test.go`
  reads `NormalizationTest.txt` at `../../unicode/<version>/` from the directory
  `LTR8_HUB_UNICODE_IDENTIFIER` names. `scripts/fetch-references.sh` puts it there beside the hub
  it fetches, and the hub does not hold it, so those tests fail where the variable names a clone of
  the hub. No Java port's reader takes a variable.
- **A hub's script that runs the ports looks beside the hub**, and finds none: ltr8-iregex's
  harness, and ltr8-unicode-identifier's drivers and `scripts/check-ucd.sh`. A variable names each
  port's place (`hub-setup.md`, Conformance: two designs).
- **The website's `scripts/sync-readme.mjs` looks beside the website**, or in the one directory
  `LTR8_REPOS` names, which is one language's.
- **The hubs' and the ports' instructions name the sibling directories.** Every hub's `CLAUDE.md`
  but ltr8-http-structuredfields' names its ports `../<hub>-<language>`, and every port's
  `CLAUDE.md` but that project's Java names its hub `../<hub>`. ltr8-http-structuredfields' hub
  and its Java, made after the move, name each other `../../<language>/<hub>-<language>` and
  `../../hubs/<hub>`, and the hub's `/port-work` skill names no sibling.
  ltr8-iregex's `/port-work` skill names `../ltr8-iregex/CLAUDE.md`, and its `/conformance` skill
  `../ltr8-iregex-<language>`. The `/port-work` skill of eight hubs, all but ltr8-iregex's,
  ltr8-unicode-identifier's and ltr8-http-structuredfields', calls the hub "the sibling directory
  `<hub>`", and ltr8-unicode-units' `/conformance` skill names "the sibling checkout of this hub".
  Eight Java READMEs, all but ltr8-datetime's, ltr8-unicode-identifier's and
  ltr8-http-structuredfields', say the suite is copied "from a clone of the hub
  beside this repository, `../<hub>`", and the website publishes them. A brief gives a worker or
  an assessor the absolute directory of the port and of the hub.
- **The ports of one language are still siblings of each other**, and nothing on disk depends on
  it: no `go.mod` has a `replace`, no `Cargo.toml` a `path` dependency on another port, no
  `package.json` a `file:` dependency, and no Gradle build an `includeBuild`.
- **`LTR8_HUBS` names the directory of hubs, and has two readers.** `conformance/tools/sync.py`
  here reads it, and `../hubs` where it is not set. The tests of eight TypeScript ports, all but
  ltr8-iregex's and ltr8-unicode-identifier's, read `$LTR8_HUBS/<hub>` where it is set, in place
  of the pinned `.references/hubs/<hub>` (`test/hub/suite.ts`). They then read the clone's working
  tree at whatever commit it is, and their counts, asserted at the pinned commit, can fail. So it
  is set for the one command that needs it, and not exported.

## Names

`<project>` is the family name without `ltr8-`: `iregex`, `unicode-identifier`.

| Thing | Pattern | iregex | unicode-identifier |
|---|---|---|---|
| Hub repository | `ltr8-io/ltr8-<project>` | `ltr8-io/ltr8-iregex` | `ltr8-io/ltr8-unicode-identifier` |
| Port repository | `ltr8-io/ltr8-<project>-<language>` | `ltr8-iregex-java` | `ltr8-unicode-identifier-java` |
| Language suffix | `java`, `typescript`, `python` | all three | `java`, `typescript` |
| Maven coordinates | `io.ltr8:ltr8-<project>` | `io.ltr8:ltr8-iregex` | `io.ltr8:ltr8-unicode-identifier` |
| Java module and package | `io.ltr8.<project>`, a hyphen becoming a dot | `io.ltr8.iregex` | `io.ltr8.unicode.identifier` |
| Gradle `rootProject.name` | `ltr8-<project>` | `ltr8-iregex` | `ltr8-unicode-identifier` |
| npm package | `@ltr8/<project>` | `@ltr8/iregex` | `@ltr8/unicode-identifier` |
| PyPI project | `ltr8-<project>` | `ltr8-iregex` | none yet |
| Python import | `ltr8.<project>`, `ltr8` a namespace package | `ltr8.iregex` | none yet |
| Website | `ltr8.io/<project>`, `ltr8.io/<project>/<language>` | `/iregex/java` | `/unicode-identifier/java` |
| Licence | Apache-2.0 | | |
| Copyright line | `Copyright (c) 2026, Litterat Pty Ltd.` | | |

## What every library is

Both projects hold these, each in its own words:

- **It depends on nothing outside the ltr8 family.** Both depend on nothing but their platform,
  with no runtime dependency in any port. The owner's rule is wider: a library may depend at
  runtime on another ltr8 library, as ltr8-internet needs ltr8-unicode-identifier for IDNA2008,
  and on nothing else. The exceptions are in this repository's `CLAUDE.md`.
- **It answers as its host does.** Unicode data comes from the runtime (the JDK, the JavaScript
  engine, the Python interpreter), so choosing a runtime chooses the Unicode version. A table is
  carried only for what the host does not answer.
- **It refuses rather than guesses**, and never delegates to a laxer platform facility (the
  iregex ports never call the host's regular expressions to match).
- **A parser refuses with a typed syntax exception**, which carries a stable reason code and an
  index, and nothing returns null. It is ltr8-uuid's convention (its hub's `docs/answers.md`),
  which the owner has adopted for every library. A check that answers a boolean, with no
  exception and no message to discard, may be needed beside it: ltr8-io/ltr8-uuid#3 proposes one
  for a caller that only asks whether text is valid.
- **The value is the host's built-in type, where there is one**, preferably an immutable one, and
  the port defines no new type beside it: the Java port of ltr8-uuid answers with
  `java.util.UUID` and adds a class of static members, `Uuids`. Where the host has none, as
  JavaScript has no UUID type, or its type cannot hold the standard's value exactly, as
  `java.net.URI` implements RFC 2396 and not RFC 3986, the port defines its own. Where the host's
  type holds the value but not all that the library makes of it, as the JDK's `OffsetDateTime`
  holds no mark that a time's local offset is not known, the port may answer with the host's type
  and lose the rest, so long as the hub's `docs/differences.md` states what is lost and how a
  caller keeps it. The family chooses how the standard is read; the host chooses whether its type
  can hold all of it (the owner, 2026-12-16). The ports agree in their answers, not in their types.
- **It knows nothing of TSON.** Each was written inside a TSON implementation and moved out with
  its history; an imported commit carries an `Imported-from:` trailer. That holds for sources,
  tests and API documentation. A port's README links back to TSON in its Origin section, which
  the owner wants in every library.
- **Oldest supported runtime**: Java 21, Node 24 (and current browsers), Python 3.11.

## Where a refusal points

A refusal's index is where the text goes wrong, counted in the caller's own text, and the ports
give the same index for the same text. It is one of two places:

- **Where the grammar gives an exact position, that position**: the first character the grammar
  does not admit, or the end of the text where more was wanted. ltr8-number refuses `1.x` at 2,
  the `x`, and `1.` at 2, its end. A bound on a run the grammar reads is refused at the first
  character past it (Options).
- **Where the fault is of a whole part of the text, and of no one character, the part's start.**
  ltr8-datetime refuses `1900-02-29` for `DAY` at 8, the day's first digit, since 1900 has no 29
  February. ltr8-number refuses a value an `int64` cannot hold for its limit `RANGE` at the
  number's first character, and ltr8-unicode-identifier refuses more than 30 marks in a row at the
  run's first mark.

The second is the owner's preference, of 2026-12-22: "do parsers reject at start or end for things
that are rejected. I think the preference should be at the start where the exact position is not
specific." The owner said it of a denominator of zeros under `allow_leading_zeros`, which
ltr8-io/ltr8-number#71 proposes: `1/00` is refused at 2, the denominator's first zero, and not at
4, where the run of zeros ends. That is where `1/0` is refused today with no switch set. The
quotation is the owner's; the rule above is this session's statement of it in general terms.

What counts as a whole part in a library is its hub's to say, in its `docs/surface.md` and its
cases: a field, a label, a component, a run, or the whole text.

A refusal that names no position stays without one, and the preference gives it none: a
constraint, which names its option and no index; a limit with no index, as ltr8-number's
`exponent`; and a reason its hub states with no index, as ltr8-bytes' `LENGTH` and
ltr8-internet's `NAME_TOO_LONG`.

## Options

A parser's options are named, and refuse, by one rule in every library. The owner accepted it on
2026-12-22, from this session's recommendation: "I accept the allow_ vs refuse_ naming. I also
agree they become syntax refusals." The quotation is the owner's. The rest of this section is the
recommendation's, in this session's words, and so is the reading that "they" are the options that
change what the grammar reads, the five to be renamed among them. The rule of a bound on a run the
grammar reads is by a further ruling of the same day (The kind of refusal).

- **A boolean option is off when unset, and off is the standard's reading**, as the library reads
  the standard.
- **`allow_x` admits something the standard refuses, and `refuse_x` refuses something the standard
  admits.**
- **A choice between readings is a named value, not a boolean.** The default is one of its values.
- **A bound or a set keeps the name of what it holds**: `min_length`, `max_length`, `min_port`,
  `schemes`, `types`. So does a bound on a run the grammar reads, as `max_integer_digits`,
  proposed in ltr8-io/ltr8-number#72.
- **A host spells the name in its own case.** ltr8-number's `allow_leading_point` is
  `allowLeadingPoint` in the Java and the TypeScript, `AllowLeadingPoint` in the Go, and
  `allow_leading_point` in the Python and the Rust.

| Kind | Where unset | Example | Its refusal |
|---|---|---|---|
| `allow_x` | off: the standard's grammar | ltr8-number's `allow_leading_point`, which admits `.5` | syntax, where it is off |
| `refuse_x` | off: the standard's reading | ltr8-number's `refuse_overflow`, which refuses a float that rounds to an infinity | a constraint named for it, since it judges the value read |
| A reading | its default value | ltr8-datetime's `z_reading`, `rfc9557` by default or `rfc3339`; the encoding of ltr8-bytes, a `BytesEncoding` | none of its own: `z_reading` refuses no text |
| A bound on a run the grammar reads | none | ltr8-number's `max_integer_digits`, `max_decimal_integer_digits` and `max_fraction_digits`, proposed in ltr8-io/ltr8-number#72 | syntax, with a reason and an index at the first character past the bound |
| A bound on what was read | none, or a default | `max_length`; ltr8-internet's `min_port` and `max_port`; ltr8-number's `min` and `max` | a constraint named for it |
| A set | everything admitted | ltr8-internet's `schemes`; ltr8-http's `types` and `suffixes` | a constraint named for it |

**Why off is the standard.** A caller's configuration then shows only where it departs from the
standard, and an option left out is never a departure. A host's plain boolean serves, since its
zero value is off. A switch that is on where unset does not: the Go declares it a `*bool`, nil
where unset, as ltr8-internet's `AllowRelative` is ("True where unset"), and the Rust holds it as
an `Option<bool>` in the parser and its builder.

**The kind of refusal.** An option that changes which characters the grammar reads gives a syntax
refusal, with a reason and an index, in either direction: `allow_x` where it is off, and `refuse_x`
where it is on. Under such an option the text is not of the format the caller asked for. An option
that judges the value once it is read gives a constraint named for the option, as `refuse_overflow`
does. A set gives a constraint. A limit is what no option moves (`limits.md`).

A bound is of either kind, by what it bounds. A bound on a run the grammar reads, a count of the
characters or digits of a part of the text, decides how far the grammar reads. It gives a syntax
refusal, with a reason and an index at the first character past the bound, as an option that
changes what the grammar reads does. A bound that judges what was read gives a constraint named for
it: the whole text's length, `min_length` and `max_length` (`length-limits.md`), and a bound on the
value, as ltr8-number's `min` and `max` and ltr8-internet's `min_port` are.

The owner ruled on such a bound on 2026-12-22, answering points 2 and 3 of ltr8-io/ltr8-number#72.
Point 2 asked whether such a bound is refused as syntax, with a reason and an index, or as a
constraint; point 3, whether its reason is ltr8-number's `CHARACTER` or a new one. The owner: "2.
agree syntax. 3. agree character." The paragraph above is this session's wording of point 2. Point
3 is ltr8-number's own ruling, for its own bounds: the three proposed in that issue refuse with its
`CHARACTER`, and no new reason. Another library names the reason for such a bound as its hub
settles. Point 9 of the same issue, also agreed, is the other side: the writer proposed there
refuses a value past its `max_integer_digits` as a constraint of that name, with its figure and no
index, since a write has no text to index.

**The five names that break it.** Five options of ltr8-internet and ltr8-http were released at
1.0.0 on where unset, under `allow_`, and are refused today as a constraint of their own name. They
are corrected in 1.1.0 of each library, raised as issues at those hubs, and their refusals become
syntax refusals.

| Library | Released name | Where it is `false`, it refuses | Corrected name |
|---|---|---|---|
| ltr8-internet | `allow_idn`, of a host name and of a host and port | a name holding an A-label or a U-label | `refuse_idn` |
| ltr8-internet | `allow_relative`, of a URI and an IRI reference | a reference with no scheme | `refuse_relative` |
| ltr8-internet | `allow_fragment`, of a URI and an IRI reference | a reference with a fragment | `refuse_fragment` |
| ltr8-internet | `allow_no_port`, of a host and port | a text with no port | for the ltr8-internet hub's issue to settle |
| ltr8-http | `allow_parameters`, of a media type | a media type with a parameter | `refuse_parameters` |

The other booleans released already hold the rule: ltr8-number's five switches of its grammar and
`allow_integral_decimals`, its `refuse_overflow`, and ltr8-internet's `allow_dot_atom_domain` and
`allow_internationalized`.

**A new option** is named and refuses by this rule. Its hub's suite has cases with the option set
and with it unset, and the hub's README states its default. A caller sees it, so it is a minor
version, released in every port together (Versions).

## What the hub holds, and what a port holds

| The hub | A port |
|---|---|
| The issues, for every port, with labels and milestones | None: issues are switched off |
| `conformance/`: the suite that defines "the ports agree" | Its own tests |
| The project version, and the table of what each port has released | Its release steps and its registry |
| `README.md`: the account across the ports | `README.md`: the account a consumer reads |
| `CONTRIBUTING.md`: the rule for third parties, in full | A `CONTRIBUTING.md` that points to the hub's |
| `CLAUDE.md`: how the project is managed | `CLAUDE.md`: its build, conventions, invariants and release |
| Shared data, where there is any (`ucd/`) | Tables generated from that data, at a pinned commit |

A session in a hub loads the hub's `CLAUDE.md`, not a port's. A port's own `CLAUDE.md` governs
work in the port, and the hub's does not restate it.

## Issues

- Issues live in the hub only. A report about any port, or the project, is filed at
  `https://github.com/ltr8-io/ltr8-<project>/issues`.
- A hub issue is labelled with the ports it affects, sits in the milestone of the minor or major
  version that will ship it, or in none where a patch of one port fixes it, and links the pull
  request that fixes it in each port.
- Labels: `port: <language>` for each port, `all ports`, `conformance`, `hub`, `new port`.
  `all ports` stands in place of the per-port labels and includes a port added meanwhile.
- A port's commits and pull requests name the hub issue as `Refs ltr8-io/ltr8-<project>#N`,
  never with a closing keyword. `Closes` or `Fixes` would close it at the merge.
- An issue of documentation or configuration closes as soon as its change is done: on `main` in
  every repository it names, whatever its labels. Only an issue of code waits for a release.
- An issue of code that names ports closes when its fix is released in every port it names. An
  issue that names no port (`hub`, `conformance`) closes when the change is on the hub's `main`.
  A `new port` issue closes when the port has released the project version.
- The outstanding work is the open issues. No repository keeps a backlog file.

## Versions

- The ports agree on `MAJOR.MINOR`, and the patch is each port's own, by the owner's ruling of
  2026-12-16. Every port at `1.0.x` has the same surface and gives the answers of the conformance
  suite at `1.0`, and a conformance run passed between the commits released. The project version
  is that `MAJOR.MINOR`.
- A minor version changes what a caller sees: a feature, a member of a closed set, or an answer the
  suite asks for. It is released in every port together, and a port with nothing to change still
  releases the number. A major version is released the same way.
- A patch is one port's: a fix to a defect against the suite, to the cost, or to the build, or what
  its language alone needs for its packaging and that breaks no dependent, such as a Cargo feature
  that is on by default. It changes nothing of the surface and no answer the suite asks for. It is
  released in that port alone, and moves no other port's number.
- A Go port is tagged with a minor or major version only when every port of the project is ready to
  release it, and with a patch when it is ready itself. In Go the tag is the release, and it cannot
  be taken back.
- The conformance suite at project version `MAJOR.MINOR` is the hub at the tag `vMAJOR.MINOR.0`.
  The hub's own patch stays 0: a fix to the suite that changes no answer needs no release, and one
  that changes an answer is a minor version.
- A prerelease is a port's own and claims no alignment. Its spelling is its ecosystem's:
  `1.0.1-SNAPSHOT` in Maven, `1.0.1-rc.0` on npm, `1.0.1rc1` and `1.0.1.dev0` on PyPI.
- A minor version may add a member to a closed set: an encoding, a reason, a constraint or a
  limit, by the owner's ruling of 2026-12-15. The addition is agreed for all five languages at the
  hub and released in every port together, and a patch never adds, removes or renames a member (the
  owner, 2026-12-27: "closed for patch releases and open otherwise"). Every port says so where it
  lists the set, so that a caller who matches every member keeps a default arm. Rust marks such an
  enum `#[non_exhaustive]`.
- A new port joins at the current project version, at a patch of its own, once it passes the
  suite: `.0`, or the next its registry admits where that number is taken. ltr8-unicode-identifier's
  TypeScript joined `1.0` as 1.0.1, which npm holds.
- The hub's `README.md` table is the record of what each port has released.

## A change, from issue to release

1. The hub issue: the defect or the goal, with its reproduction, labelled, in its milestone.
2. Where the defect is one of behaviour, the case that shows it, added to the conformance suite
   and to each port's own tests.
3. A pull request in each port affected, made by that port's own `CLAUDE.md` and build. Each names
   the hub issue, and the hub issue links each.
4. All ports green, and the conformance run passing. Each pull request merges on the owner's word
   for that pull request, as a merge commit (`gh pr merge <n> --merge`).
5. The release: of a minor or major version in every port, and of a patch in the port it fixes,
   each by its own Releasing section, on the owner's word for that version of that port.
6. The hub's README names the version each port has released. The hub is tagged `vMAJOR.MINOR.0`
   when every port has released a minor or major version; a patch moves no hub tag.

A change of prose alone in a port (its README, its `CLAUDE.md`, a comment) needs no hub issue,
does not move the project version, and commits to `main` when the owner says to commit. A change
to the hub's own documents commits to the hub's `main` on the owner's word.

## The owner's stops

These hold in every repository of both projects, as each `CLAUDE.md` is written. The owner has
since decided otherwise (ltr8-io/ltr8-iregex#7, ltr8-io/ltr8-unicode-identifier#15):

- All work goes through a pull request, and `main` is protected so that it takes nothing else.
- A pull request of code is assessed by an agent that did not write it, and that sees the project
  and the pull request alone. A pull request of documentation alone needs no assessment.
- The manager merges every pull request, when its assessment is clean.
- Only a release waits for the owner's word. A commit to a branch waits for nothing.
- Merged branches are cleaned up after the issue is closed: the manager deletes the branches
  merged for it, on GitHub and in the local clones, in the hub and in each port. An issue of
  code that names ports closes at the release, so a port's branch outlives its merge until then.

That replaces, in the list below, the word before each commit, the merge on the owner's word, the
stop at the open pull request and the direct commit of prose. What the list says of publishing,
credentials and third parties stands.

- A commit, a merge, a tag, a publish and a change of a repository's settings each wait for the
  owner's word, each time. Approval of one is not approval of the next, and the word for one port
  is not the word for another.
- Two stops are built into every flow: before each commit, and at the open pull request. Green CI
  is the moment to report and stop, never the signal to merge.
- Publishing to a registry is the owner's own act: a held Central deployment published, an npm
  stage approved, a PyPI deployment approved. What an agent does ends at a version the registry
  holds and shows to nobody.
- A published version is permanent, on every registry.
- No credential is stored in a repository. No repository has an Actions secret.
- Pull requests from third parties are not accepted, in the hub or in any port. GitHub's setting
  that restricts pull-request creation to collaborators enforces it.

## How a manager works

- The manager reads, designs, and writes one brief for each piece of work, then gives the
  implementation to a worker agent. The brief is all the worker knows: where to work, what to
  read first (the port's `CLAUDE.md`, in full), the goal, what is ruled out, the scope, the
  checks, the stop, and what to report.
- One worker a port at a time. Several ports at once is one worker each.
- What comes back is a claim. The manager reads the diff line by line and verifies the result by
  running it before reporting to the owner.
- A fix's test is shown to fail without the fix.
- An independent check follows a port or a change of behaviour: a conformance run against another
  port, and in iregex a mutation check of the tests.
- What is true is verified by running it before it is written down: a version from the registry
  or the build file, a link by following it, a figure from a run.

## Conventions

- **A comment says why, never what.** Present tense, current contract: no dates, no "used to",
  no "no longer". An edit deletes the comments it makes untrue. The public surface is the one
  place a comment says what.
- Plain voice: short declarative sentences, no marketing, no emoji.
- Prose wraps at 100 columns; tables and URLs may run longer. The Java ports wrap at 125.
- No literal control character in any file, nor a BOM, NEL, LS or PS, nor a lone surrogate: an
  escape where one must be shown. Data files that are another body's are the one exception.
- Every repository carries the copyright line in its `NOTICE` and in its README's Licence section,
  where the company's name links to https://litterat.io. Every README says the documentation is
  published at https://ltr8.io.
- Nothing names a person, a credential, or a machine's own paths. The relative paths to other
  repositories that the hubs and the ports hold are the one exception, and are of the layout
  before 2026-12-18 (On the development machine).
- A behaviour is pinned by a test that asserts results exactly. Each invariant in a port's
  `CLAUDE.md` names the test that holds it.
- A commit's subject is a sentence saying what is now so: "The port points to the hub", "Every
  port has released 1.0.0". Its body says what changed, why, and what was run to verify it, with
  counts. It ends with the issue reference, then the co-author line.
- Branches are named for the change in words: `point-to-the-hub`, `release-1.0.0`,
  `after-1.0.0`. A pull request merges as a merge commit, which keeps the branch in history, and
  the branch itself is deleted once its issue is closed.

## The website

`../ltr8-io` is the ltr8.io site: Astro, static, on Cloudflare. Its `AGENTS.md` is its rules. What
a project's setup must give it:

- **A registry entry** in `src/data/registry.ts`: the project's slug, name, title, hub URL,
  licence, its standards (id, title, URL), and an implementation a port with its language,
  status (`released`, `prerelease`, `development`, `planned`), version, release day, package,
  module, runtime and a first-look sample. A project is `published` or `upcoming`.
- **An overview**, `src/content/projects/<project>/en/overview.md`, written by hand in the site.
- **Each port's README**, copied in by `node scripts/sync-readme.mjs <project> <language> [ref]`,
  which reads through git at `../ltr8-<project>-<language>`, or in the directory `LTR8_REPOS`
  names. The synced file is never edited: the README is fixed and synced again. So a port's README
  is its published documentation.
- **Slugs that do not collide.** Projects, languages and locales share the first URL segment, and
  the build refuses a clash. A new project's slug must not be a language's or a locale's.
- **A page's address without a trailing slash**: `https://ltr8.io/<project>` and
  `https://ltr8.io/<project>/<language>`. The site serves that path and redirects the one with a
  slash to it, so a manifest's home page, a README and every other document give it bare. An
  address already released with the slash still answers, through the redirect.

The hub's README is the site's authority on what every port does and where the ports stand. The
site says the ports are compared, never that one follows another. A hub manager does not edit the
website: what the site should say is written in the hub, and the site's agent picks it up from the
hub's `main`.
