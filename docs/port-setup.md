# A port repository

How the ports are set up. Two Java ports, two TypeScript ports and two Python ports are described
here, and each pair is built from one template: the build files differ only where the library needs
it.

`ltr8-number-rust` is the first Rust port and `ltr8-number-go` the first Go port, and the section of
each is what the next one takes from it.

## Files every port has

| File | Notes |
|---|---|
| `CLAUDE.md` | The port's build, conventions, invariants and release. Sections below |
| `README.md` | The account a consumer reads, and the page the website publishes |
| `CONTRIBUTING.md` | Three short paragraphs pointing to the hub. Template below |
| `CHANGELOG.md` | What each version changed, and the day it was released. Below |
| `LICENSE` | Apache-2.0 |
| `NOTICE` | The package's name as its ecosystem spells it, the copyright line, then the terms of anything quoted or derived |
| `.gitignore` | Build output, tool caches, `.DS_Store`, `.idea/`, `.claude/settings.local.json`, and `.references/` where data is fetched |
| `.github/workflows/ci.yml` | One job, on the oldest runtime admitted and the newest released line |

Some ports also have `.editorconfig` (TypeScript and Python), `.github/workflows/release.yml`
(TypeScript and Python), `.claude/skills/shipit/SKILL.md` (both Java ports and the
unicode-identifier TypeScript), `LICENSE-unicode.txt` (both unicode-identifier ports), and
`scripts/fetch-references.sh` (both unicode-identifier ports).

No port has an issue template: its issues are off.

## `CLAUDE.md`

| Section | What it holds |
|---|---|
| Title | The package's name and the standard: `# ltr8-iregex — RFC 9485 I-Regexp` |
| Opening | What the library is, file by file, in three lines. That it depends on nothing, or on which ltr8 libraries, and what it must never delegate to |
| The README line | "`README.md` is the account a consumer reads." Outstanding work is the hub's issues |
| The port paragraph | That this is a port managed from its hub, `../ltr8-<project>`. That path is of the layout before 2026-12-18 and leads nowhere now (`project-model.md`, On the development machine). A change starts from a hub issue, referenced and never closed. Issues are off here and third parties cannot open pull requests. The version is the project's, in lockstep |
| Provenance | Which commits were imported from a TSON implementation, the `Imported-from:` trailer, and whose issue numbers an old message names. For a port written against another, the `git describe` of each reference |
| Build | The commands. In TypeScript and Python: "This list is the CI job, in order." |
| Shipping a change | The `/shipit` skill and the two stops. Present where the port has the skill |
| Releasing | That a published version is permanent, then the numbered steps, ending at the owner's act |
| Conventions | The language's rules, and the shared ones: a comment says why, a behaviour is pinned by an exact test, no literal control character |
| Invariants | "Each is easy to break silently; the test that holds it is named." One bullet an invariant, each ending with its test |
| Where this differs from the … | In a port written against another: each deliberate difference in a line |

## `README.md`

The iregex ports share one set of sections, in one order:

1. The opening: what the library is, what the standard is, what it is not, and that it is a port
   of the project whose hub is linked.
2. Requirements, with the install line.
3. A first look.
4. The public types (Java) or The public surface (TypeScript, Python).
5. Conformance to RFC 9485.
6. Unicode general categories; The Unicode version moves with the host; Supplying the categories.
7. Rules a newcomer meets.
8. Building.
9. Issues and contributions.
10. Origin.
11. Licence.

The unicode-identifier ports have A first look, Requirements, A tour by task, Rules a newcomer
meets, Unicode version, Building, Issues and contributions, Origin (Java), Licence. The
TypeScript adds It answers as its host does, The public surface, and Where this differs from the
Java.

A port of a library with a type of a variable length also documents its default maximum lengths,
their upper bounds, and how to raise the one to the other, as
[`length-limits.md`](length-limits.md) says.

The three closing sections are the template:

- **Issues and contributions**: that this is a port of the project and where its hub is; that the
  same `MAJOR.MINOR` means the same behaviour in each port, and the patch is the port's own; the
  ltr8.io line; that a problem is reported at the hub's issues; that pull requests are not accepted
  and why; a link to the hub's `CONTRIBUTING.md`.
- **Origin**: written for TSON, developed inside a TSON implementation, moved out with its
  history because it knows nothing of TSON and is useful without it.
- **Licence**: `Copyright (c) 2026, [Litterat Pty Ltd](https://litterat.io).`, then
  `Apache License 2.0; see [LICENSE](LICENSE).`, then the terms of anything quoted or derived.

## `CONTRIBUTING.md`

The same in every port but for the names:

```markdown
# Contributing

This repository is the <Language> port of the ltr8-<project> project, and contributions to it come
through the project's hub, [ltr8-io/ltr8-<project>](https://github.com/ltr8-io/ltr8-<project>).

A problem with this library is reported at the hub's
[issues](https://github.com/ltr8-io/ltr8-<project>/issues); this repository takes no issues. Pull
requests are not accepted here: the ports must stay in conformance, so a change is made by the
project across every port at once, from an issue at the hub, which a pull request to one port
cannot do.

The policy in full is the hub's
[CONTRIBUTING.md](https://github.com/ltr8-io/ltr8-<project>/blob/main/CONTRIBUTING.md).
```

## `NOTICE`

The first line is the package's name: `ltr8-iregex` in the Java and the Python, `@ltr8/iregex` in
the TypeScript. The second is `Copyright (c) 2026, Litterat Pty Ltd.` Then, where the source quotes
or derives from a standard's text or data, that body's copyright and terms: the IETF Trust's for
the ABNF productions of RFC 9485, Unicode's for tables derived from its data files. A package that
carries Unicode-derived tables ships `LICENSE-unicode.txt` beside its licence.

## `CHANGELOG.md`

One in each port, for the people who use the library. No repository had one before December 2026.

- A section a version, the newest first, headed by the version and its day: `## 1.0.1 - 2026-11-30`.
  What no release holds yet is at the top, under `## Unreleased`. It names no version, since the
  owner agrees a version when it is ready to be released.
- The day is the one the registry published the version on.
- An entry says what a user of the library sees: what was added, what changed, what was fixed. It
  names its hub issue. A change to the tests, the build or the documents alone has no entry.
- An entry is written for a user of the last release, so it compares with that release alone. What
  a release adds is stated as how it behaves, with the thing it adds, and is no break. Nothing
  compares with a state of `main` that no release held. A comparison with the last release is
  checked by running that release's artifact from its registry. This is the manager's reading, of
  2026-12-31, of the rule above.
- **What breaks comes first**, with what the user has to do about it, such as compiling again.
- A port with nothing to change still releases a minor or major version, and its section says so.
  A patch of another port has no section in it.
- A pull request that changes what a user sees adds its entry. The one that sets the version to the
  release gives the section its version and day, and the day is corrected where the registry's is
  another.

```markdown
# Changelog

What each version of `<package>` changed. Its `MAJOR.MINOR` is the project's, the same in every
port; its patch is this port's own.

## Unreleased

- **Compile again.** ...
- Added: ...

## 1.0.0 - YYYY-MM-DD

The first release.
```

## GitHub settings

| Setting | Every port |
|---|---|
| Visibility | public |
| Licence | Apache-2.0 |
| Default branch | `main` |
| Issues | off |
| Pull-request creation | collaborators only |
| Discussions | off |
| Merge commits, squash, rebase | all allowed; the convention is a merge commit |
| Delete branch on merge | off |
| Homepage, topics | unset |
| Actions secrets | none |

Descriptions follow one pattern: `<Standard> for <Language>: <what it does>`. For example
"I-Regexp (RFC 9485) for Python: parse a pattern and match whole strings in linear time".

Of the two first projects, `ltr8-iregex-java` alone protects `main`: the status checks `Java 21`
and `Java 27` are required, and a pull request is required with no approving review.
`ltr8-iregex-python` alone has an environment, `pypi`, with the owner as required reviewer and a
deployment policy of the tags `v*`. Both ports of ltr8-uuid protect `main`, with their CI jobs
required and administrators held to the rule.

## What a first implementation is checked for

Independent reviews of the first ports in Go, Rust and Python found these, in one or in several. A
writer checks each before the pull request, in any language.

- **The cost of a step is bounded, and not the number of steps alone.** Give the library the largest
  text its default options admit, against a short input, and divide the time by the input's length.
  Compare the result with another port's. A pattern of 1,003 bytes took ltr8-iregex's Go 855 ms a
  character and its Java 0.9 ms, and every test passed, since they counted steps.
- **A test is seen to fail.** For each rule that `CLAUDE.md` says a test holds, break the rule in
  the code and run the test. A test that something never happens needs an input where it could.
- **A suite that is missing fails, and a test holds that.** The check is an inner function that
  answers the directory or an error, and the test asserts the error. ltr8-uuid's Go passed with its
  check turned into a skip.
- **A whole answer is compared.** "Contains", "shorter than" and "at most" let faults through. So
  does a test of memory that looks at its growth and not at its size.
- **Every message is compared whole**, one test for each kind of refusal and each constraint, over a
  range that starts past 0 and with a character beyond ASCII in each place that is quoted.
  ltr8-uuid's Python and Rust each passed their tests with a message that held the refused text.
- **No test reads a clock.** A rule that a read looks no further than a place is held by giving the
  inner function no more of the text, or by a count of what was looked at. A bound of half a second
  passed a scan of ten million characters.
- **A count in one unit never sizes a walk in another.** ltr8-bytes's Java counted a length in
  characters and walked the octets by it, and base16 of the one octet 80 read past the end. Where a
  read takes octets, ask every entry point of octets that are no UTF-8, with the fault as the last
  octet, alone in its array and as a range of a larger one.
- **A table in the code is held by an input for each of its rows.** ltr8-jsonpointer's Rust passed
  its tests, and the suite, with every character refused that the octet E3 leads, which are the kana
  among others. Where a port judges UTF-8 itself, a test compares it with the host's over every
  character, and over every leading octet from 80 with every second octet.
- **What is timed is the call alone**, over many turns, and its answer is formatted after the clock
  stops. ltr8-bytes's Rust gave 250 ns for a refusal that takes 4.
- **A benchmark checks the answer that it times**, reason and index too, before its clock starts.
  ltr8-bytes's Go gave 29 ms for a text refused at its last character. The text was refused for its
  length, and the one it named takes 123 ms.
- **What a refusal costs is measured at its worst**, which is a fault in the last character, and
  said beside what a read costs. Figures are measured again after the last change to the code.
- **Breaks are planted in a commit or in a copy.** A script that restores files from git wipes work
  that is not committed, and a break left behind goes into the next commit. Look at the difference
  of the source before each commit, and give each run of a break a limit of time.
- **A rule of several messages, options or types is broken once for each.** An option given twice is
  tested with two lists that are valid and differ.
- **The messages of an option's refusal are compared whole too**, and a list that a caller gives is
  compared after the call, unsorted and of two or more.
- **The test of the surface holds kinds and not names alone**: that a type is no alias, the exact
  members of each record, and that an error is the type itself and is not wrapped in another.
- **A message is the family's, to the letter**, where the hub's documents say that it is. One that
  shortens a text cuts it between characters.
- **A rule that the cases show and the contract does not state is reported to the hub.** It is not
  fitted to the cases and left so.
- **The hub's differential corpora are run**, where the hub has them, against another port.
- **A difference is told to the hub before the review**, so that its entry exists when the review
  looks for it.
- **The least is public.** A function can be added after 1.0.0 and not removed.
- **The package's own documentation is read against what is exported.** It is what a caller sees
  first, and ltr8-uuid's Python said that it answers a version that it leaves to the host.
- **Where the host has a near answer, the README says why the library's differs**, and names the
  host's lax reads that a caller may take for ours.
- **What the host lacks is run, not remembered.** The Go's README said that `unicode` has no table
  of `Cn`, and it has.
- **What judges an accepted text is said**, the port or the host. Where the host's decoder does, the
  differential tests hold it on each version, since a later one may be laxer.
- **The suite's reader is held to four things**: the number of files, the number of cases run and
  skipped by family, that those run are those passed and those failed, and a planted wrong answer of
  each kind, which it has to fail. It refuses an option or a member that it does not know, where the
  contract says so. The planted answers go through the function that runs the suite, and not one
  below it. They cover each member that a case can state, and the last of a list as well as the
  first. Each is planted in a case where nothing else would refuse it.
- **A break that a test does not catch is looked at twice.** The compiler takes out a loop whose
  result is not used, and the break was then never there.
- **Memory that differs from one input to the next is looked into**, and not written down as a
  figure. A block of zeros that kept a little more than others was a fault of 200 MiB.
- **A test needs no hook in the library.** A variable that shipped code holds for a test alone is
  taken out, and the rule is tested from outside.
- **Work that plants breaks has a directory named for its port**, and no common name as `mut`. Two
  writers shared one, and one lost its results.
- **A figure in the README is measured**, what a parsed value keeps in memory among them.
- **Only a message is safe to log**, and never the refusal. One that carries the value it refused
  carries the text, in what a debugger or a log of the whole object prints too.
- **Lines of `CLAUDE.md`, `NOTICE` and the workflow** are within 100 columns too.
- **The README's cost is of the dearest text, and that text is looked for.** Three ports gave a
  figure as the worst that was not, one by ten times. Many members with names of one character, in
  descending order, is one such text. Escapes repeated, in place of one run of plain characters, is
  another, and so is a text of the one character that the port itself has to escape. The names
  are drawn from every character the grammar admits there: a port that drew them from `[a-z0-9]`
  gave 29 times the octets, where all 51 of `tchar` folded give 32.7. The search is a script that
  tries each shape, of names and values of one to three characters, and counts on either side of
  each growth of the host's containers, and asserts that nothing it tries is dearer: values of two
  characters past 1,365 parameters, where a dictionary doubles, gave 34 times in Python.
- **Two parsers made of the same options, once resolved, are equal**, where a language compares
  parsers, and equal parsers answer every text alike. A list of names is held folded, without
  repeats and sorted, and an option given at its default as one left out, so that `["b", "a"]`,
  `["A", "a", "b"]` and a default given or left out make one parser. Two parsers may still admit
  the same texts and be unequal: a least length of 3 refuses nothing that a media type can be, and
  makes another parser.
- **A float of 32 bits read through one of 64 is rounded twice**, and where it overflows moves: by
  2^74 below the halfway point, in one port. A sentence about where a bound falls is checked by
  exact arithmetic on each read.
- **Allocations are counted on refused texts too**, one of each reason and each constraint, and the
  bytes are asserted with the count.
- **A refusal keeps nothing of the text by any way round**, the exception or the error that caused
  it among them.
- **What a document says was read was read.** A port does not say that it was written from a
  standard that its writer did not open. An answer that the contract gives and the standard does not
  is said to be the library's, as ltr8-datetime's refusal of a leap second is, and a form is
  credited to the standard that has it.
- **The oldest version that the package admits is run**, and not the newest patch of its line alone.
  ltr8-jsonpointer's Python failed 30 of its tests on 3.11.4 and none on 3.11.18. For Python the job
  `Python 3.11` runs 3.11.0 on `ubuntu-24.04`, since `actions/setup-python` offers `ubuntu-26.04`
  nothing older than 3.11.15.
- **A defence against a text made to be slow is the host's, where it has one**, and the README says
  no more of it than its documentation does. Go's is `hash/maphash`.
- **A test over every short text counts those that are accepted.** One over an alphabet that could
  not begin a hexadecimal number compared 9.6 million texts, accepted none, and held nothing.
- **A test that holds "at most" lets a smaller figure go stale.** A size that the README states is
  asserted equal, but for what a call allocates. By the owner's ruling of 2026-12-16 an allocation
  test fails only when a call allocates more than its figure, never less, so that a host whose
  runtime allocates less passes: the figure is a ceiling, and a call that allocates nothing is held
  to exactly zero.
- **A test that reads a clock is gated**, by an environment variable such as `LTR8_COST`, and run
  by hand. Without it the test asserts what is exact, as a ceiling of bytes, and reads no clock.
  ltr8-internet's Go failed a bound of 2,000 ns an octet under a busy machine.
- **A child process that a test starts asserts that it ran**, as a guard page's child does, by a
  line it writes. One that failed to start passed as one that read nothing.
- **A copy that a break is planted in has fresh times on its files**, so that the build sees the
  change. A copy that kept the times of the source built the source.
- **The suite is fetched before the tests run**, by the port's own script, in CI and by hand. A test
  that skips where the suite is missing hides that it never ran.
- **A table in the code is narrowed to what the host can hold.** A Go `string` holds no lone
  surrogate, so a table row for one is dead, and a test of every row then fails to reach it.
- **A rule of comparison pins both of its sides.** A test that an answer equals the host's holds
  nothing if a break changes both.
- **No value a caller can reach is shared and mutable.** An exported Go `var` can be assigned, and
  then every caller's `errors.Is` is false: ltr8-unicode-units' Go made its error a constant.
- **Text cut for a normalizer is cut where nothing composes backward.** Go's `golang.org/x/text`
  passed a mark after an octet from F0 to F7 that begins no character, and answered `IsNormalized`
  true; ltr8-unicode-identifier's Go now normalizes each run of UTF-8 for itself.
- **The host's own answer is used where it is faster**, as the hub's `docs/surface.md` says. The
  library's own scan answers why a text is refused, and a test holds how far the host reads past
  the fault.
- **A `compile_fail` doctest has a twin that compiles**, the same code but for the one line, so that
  it fails for the reason it names and not for another.
- **A case's id is never renumbered.** A case added in a group takes the next free number, after the
  last, and a script compares every id of the ports' pin with the new head.

## Java

Identical in both Java ports but for names and the unicode-identifier's table generator.

| | |
|---|---|
| Build | Gradle, Kotlin DSL, wrapper 9.9.3; plugins `java-library`, `maven-publish`, `signing` and no other |
| Baseline | `options.release.set(21)` on every compile, so any JDK from 21 builds the same classes |
| Lint | `-Xlint:all`, `-Xlint:-module`, `-Xlint:-serial`, since no class is serialized and none declares a `serialVersionUID`; Javadoc under `Xdoclint:all,-missing` |
| Tests | JUnit Jupiter, through the BOM `org.junit:junit-bom:6.0.3`; the only dependency |
| Module | `module-info.java`, exporting one package |
| Jars | The library, sources and Javadoc; each carries `LICENSE` and `NOTICE` in `META-INF` |
| Group, version | `io.ltr8`; `X.Y.Z-SNAPSHOT` on `main` between releases. A port before its first release sets no `version`, so Gradle's `unspecified` stands, and `centralBundle` refuses it as it refuses a snapshot: ltr8-http-structuredfields-java |
| POM | Name, description, URL (the port's page on the website, `https://ltr8.io/<project>/java`), the Apache licence, the developer block, `scm` on the repository. The unicode-identifier's also has `issueManagement` naming the hub's issues |
| Line length | 125 characters, comments and code: `scripts/check-line-length.sh` reports the lines a working tree adds |
| Scripts | `scripts/check-line-length.sh`, `scripts/upload-central-bundle.sh`, the same file in both ports |

**CI** (`ci.yml`): on a push to `main` and on every pull request, `permissions: contents: read`,
on `ubuntu-26.04`, a matrix of Java `21` and `27` with `fail-fast: false`, the jobs named
`Java 21` and `Java 27`. Steps: `actions/checkout@v7`, `actions/setup-java@v6` (Temurin),
`gradle/actions/setup-gradle@v6`, `./gradlew build`, `./gradlew publishToMavenLocal`. The
unicode-identifier fetches the data files first and checks that the committed tables are the
generator's.

**Release**: by hand, from the tag, with no workflow.

1. A change sets `version` to the release, and its merge commit is tagged `v<version>`.
2. `./gradlew centralBundle` makes one signed zip laid out as a Maven repository. It refuses a
   snapshot. The signer is the `gpg` on the path, or a key passed in
   `ORG_GRADLE_PROJECT_signingKey`.
3. `scripts/upload-central-bundle.sh <zip>` uploads it with `curl`, as `USER_MANAGED`, with a
   Central Portal user token in `CENTRAL_TOKEN_USERNAME` and `CENTRAL_TOKEN_PASSWORD`. Maven
   Central validates the bundle and holds it.
4. The owner publishes the held deployment in the Central Portal.
5. A change sets `version` to the next snapshot, and the README names the version released.

**Building against an unreleased ltr8 library.** ltr8-http-structuredfields-java imports what
ltr8-number, ltr8-datetime and ltr8-bytes hold on their Java ports' `main` and no release holds
yet. It is this port's way, and not yet a rule:

- `DEPENDENCY_PINS` names each port's repository and a commit of its `main`, one a line.
- `scripts/fetch-deps.sh` puts each at its commit in `.deps/<repository>/`, and the commit in
  `.deps/<repository>.pin`. It takes the commit by `git archive` from the clone beside the port,
  where the clones are sorted by kind, when that holds it, and never from a working tree; otherwise
  from GitHub, with no token. `.deps/` is ignored by git, and CI runs the script before the build.
- `settings.gradle.kts` refuses a `.deps/` at another commit, and joins each by `includeBuild`.
  Gradle builds each one's jar and puts it in place of the module `build.gradle.kts` names with no
  version. `versionMapping` writes the version it resolved to into the POM. Nothing is published.
- A released ltr8 library is named by its version as usual: ltr8-unicode-units 1.0.0.
- The port cannot be released while a pin stands. Once the three are released, the pins and the
  script go, and the build names their versions.

## TypeScript

The two TypeScript ports share `tsconfig.json`, `tsconfig.build.json`, `test/tsconfig.json`,
`tsup.config.ts`, `vitest.config.ts`, `.prettierrc` and `.nvmrc` byte for byte.

| | |
|---|---|
| Package | `"type": "module"`, `"sideEffects": false`, `engines.node: ">=24"`, `publishConfig.access: "public"` |
| Exports | `.` with `import` and `require`, each with its types; `./package.json`; `main`, `module` and `types` beside them |
| Files published | `dist`, `NOTICE`, and `LICENSE-unicode.txt` where there is one |
| `bugs.url` | The hub's issues |
| `homepage`, `repository` | `homepage` the port's page on the website, `https://ltr8.io/<project>/typescript`; `repository` the port's own repository |
| Build | `tsup`: ESM and CommonJS with declarations, source maps, target `es2023`. `prepack` builds, so an archive never holds a stale `dist/` |
| Compiler | `strict`, `exactOptionalPropertyTypes`, `noUncheckedIndexedAccess`, `verbatimModuleSyntax`, and `"types": []` so no Node or DOM global reaches `src/` |
| Tests | `vitest`, `test/**/*.test.ts`, with a `surface.test.ts` listing the exports exactly |
| Lint and format | `eslint` with `typescript-eslint` strict and stylistic, type-checked; `prettier`, 100 columns, single quotes |
| Package checks | `publint` and `attw --pack . --profile node16` |
| Smoke | `scripts/smoke.sh`: packs, installs into a throwaway project, checks it installed nothing else, loads it as ESM and CommonJS, and checks the licence files are in the archive. A port that depends on another ltr8 library checks that it installed that and nothing else |
| Dev dependencies | Pinned exactly, but for `publint` and `@arethetypeswrong/cli` |
| Version on `main` | In `package.json` and `package-lock.json` alike. iregex holds a prerelease, `1.0.1-rc.0`; unicode-identifier holds `1.0.1`, the version it joins at |

**CI** (`ci.yml`): on a push to `main` and on every pull request, `contents: read`, on
`ubuntu-latest`, a matrix of Node with `fail-fast: false`: `24` and `26` for iregex; `24.3.0`,
`24` and `26` for unicode-identifier, since a Node major does not pin the Unicode version. Steps,
in the order `CLAUDE.md`'s Build lists them: `npm ci`, typecheck, lint, format check, test, build,
`check:package`, smoke.

**Release** (`release.yml`): on a pushed tag `v*`, with `id-token: write`.

1. A change sets the version (`npm version <version> --no-git-tag-version`), and its commit on
   `main` is tagged `v<version>`.
2. The workflow refuses a tag that is not `v` and the version in `package.json`, or whose commit
   is not on `main`. It runs the steps of the CI job on Node 24, with no cache, and ends with
   `npm stage publish --access public --provenance --tag <latest|next>`.
3. The owner reviews what npm holds (`npm stage list`, `npm stage download`) and approves it
   (`npm stage approve`), under their second factor.

The workflow is the package's trusted publisher on npm, allowed to stage and nothing more
(`npm trust github <package> --file release.yml --repo <repository> --allow-stage-publish`). A
package that does not exist yet has no trusted publisher, so the owner stages its first version
signed in. `npm stage` needs npm 11.15.0 or later.

## Python

Two ports, `ltr8-iregex-python` and `ltr8-number-python`. The second, the last of
[`number-pilot.md`](number-pilot.md), is the one that the next takes from.

| | |
|---|---|
| Build backend | `hatchling>=1.27`; the wheel packages `src/ltr8` |
| Layout | `src/ltr8/<project>/`, `ltr8` a namespace package with no `__init__.py`. Every module but `__init__.py` is private, prefixed `_`. `py.typed` marks it typed |
| Metadata | `requires-python = ">=3.11"`, `license = "Apache-2.0"`, `license-files = ["LICENSE", "NOTICE"]`, `dependencies = []`, classifiers for 3.11 to 3.15 |
| URLs | `Homepage` the port's page on the website, `https://ltr8.io/<project>/python`; `Repository` the port's; `Issues` the hub's; `Author` the company's site |
| Authors | `authors = [{ name = "David Ryan", email = "oobles@users.noreply.github.com" }]`, by the owner's word of 2026-12-15, as every registry that takes an author is given it |
| Dev tools | The `dev` dependency group, each pinned exactly: `pytest`, `ruff`, `mypy`, `build`, `twine` |
| Lint and format | `ruff check`, `ruff format --check`, 100 columns, target `py311` |
| Types | `mypy --strict` over `src` and `tests` |
| Tests | `pytest`, with `src` on the path, strict markers and config |
| Smoke | `scripts/smoke.sh`: installs the built wheel into a fresh environment with no index, checks it installed nothing else, imports it from outside the checkout, and checks `py.typed`, the licence files and the licence expression, and that the wheel holds no file outside `ltr8/<project>/` |
| Version on `main` | A development version, `1.0.1.dev0`, in `pyproject.toml`. Until the owner agrees a first one it is `0.0.0.dev0`, with the classifier `Private :: Do Not Upload`, for which PyPI refuses the package |

**CI** (`ci.yml`): on a push to `main` and on every pull request, `contents: read`, a matrix of two
jobs with `fail-fast: false`: one of the oldest Python the package admits, and `Python 3.15`, the
newest of its line on `ubuntu-26.04`. A port that depends on nothing admits 3.11, and its job is
`Python 3.11`, which is 3.11.0 on `ubuntu-24.04`. A port that depends on ltr8-unicode-identifier
admits 3.12 as that library does, and its job is `Python 3.12`. The ports made before 15 December
2026 run the newest 3.11 until each is moved. Steps, in the order
`CLAUDE.md`'s Build lists them: upgrade pip and install the `dev` group, `ruff check`,
`ruff format --check`, `mypy`, `scripts/fetch-suite.sh`, `pytest`, `python tests/pure_decimal.py`
where the library uses `decimal`, `python -m build`, `twine check --strict dist/*`, smoke.

**What to copy** from `ltr8-number-python`:

| File | What it needs |
|---|---|
| `tests/suite_reader.py`, `tests/test_suite_reader.py` | Nothing. They read a hub's cases by the contract and know nothing of numbers. The port writes its own `test_conformance_suite.py`, which asks the library each case |
| `tests/test_readme.py` | Its least count of examples, and the length limits that the README states. It runs the examples and holds each to the answer in its comment |
| `tests/pure_decimal.py` | Nothing. Below |
| `src/ltr8/number/_utf8_length.py` | Nothing. It holds a text to a length in UTF-8, and encodes none longer than the limit |
| `tests/test_surface.py` | The names. `test_every_type_hint_resolves` goes through any surface, and ends with a few types of this one |
| `pyproject.toml`, the workflows, `scripts/fetch-suite.sh`, `scripts/smoke.sh` | The project's name, and in the smoke test its few reads |

**What a writer has to do**, where Python lets a fault pass in silence:

- **Run the tests a second time with the `decimal` written in Python**, where the library uses
  `decimal`. A Python can lack the one in C: the runner's 3.15.2 does, and no Python on the
  writer's machine did. `tests/pure_decimal.py` runs every test so.
- **Read and write a long integer in parts of 640 digits.** A process can lower the limit on
  `int(text)` and `str(int)` to that, by `sys.set_int_max_str_digits`. `Decimal` is no way round
  it, since the one in Python calls both.
- **Run the whole suite again under a `decimal` context of one digit that traps every signal, with
  that limit at its least.** The constructor of a `Decimal` takes no context, and arithmetic does.
- **Write a digit as `[0-9]`.** `\d`, `str.isdigit`, `int`, `float` and `Decimal` take the digits of
  every script. Test one after the first character, as `1\u0661`: no case of ltr8-number's suite
  fails a port that writes `\d`.
- **Make a repeated group possessive**, as the next item writes it. `re` otherwise keeps a way back
  for each turn: one number of 8 million characters held about 500 MB. A possessive run gives
  nothing back, so what follows it must not begin with what it takes.
- **Let nothing in the body of a possessive group fail at or after a repeat.** CPython 3.11.0 to
  3.11.4 has a fault in `re`: where the body fails there, the group does not go back. So
  `(?:_[0-9]++)*+` takes the first `_` of `1__`, and reads `1_.5` as a number, and
  `(?:[a-z]++|%[0-9A-F]{2})*+` takes the `%` of `%//`. Write the first one out,
  `(?:_[0-9][0-9]*+)*+`, and the two digits in place of `{2}`. A look-ahead that holds a repeat
  fails in the same way. A test holds each pattern to a plain one over every short text that reaches
  the fault, and is seen to fail on 3.11.4 with the wrong form.
- **Raise outside the `except` block** where the first exception holds the text, as a
  `UnicodeDecodeError` does. `from None` hides it and leaves it in `__context__`.
- **Read a part of a larger text by `pos` and `endpos`**, as `re.Pattern.match` does, and never by a
  slice, which copies the rest of the document at each read.
- **Read a subclass of `str` by `str`'s own methods**, taken once as a plain `str`, or by
  `str.__getitem__` and `str.__len__`. A subclass such as `markupsafe.Markup` otherwise has its own
  text in a message, and one whose `__len__` lies makes a boolean read raise. A test reads a
  subclass that overrides all that it can.
- **Say what a read holds in memory as a multiple of the octets**, for a whole text and for a part,
  measured. A part is copied once, and a text that will be refused is not copied to ask if it is
  ASCII.
- **Write the hints of a public class as types**, with no `from __future__ import annotations` in
  its module. `__init__.py` sets `__module__` to the package, so that a class is shown and pickled
  by the name a caller imports. What reads its hints then looks for their names in the package, and
  pydantic failed on a class whose hints were names. A test resolves every hint of the surface.
- **Hold the wheel to `ltr8/<project>/`.** An `ltr8/__init__.py` in one library hides every other.

**The surface**, where a choice is Python's and not the library's:

- The text is positional only, `parse(text, /, pos=0, endpos=sys.maxsize)`, and so is the one
  argument of any other function. Its name is then no promise. Every option is by keyword.
- A constraint is its option's name in upper case, `MAX_LENGTH`, as the reasons are written. Their
  types, `Reason` and `Constraint`, are public, so that a caller can annotate what they keep.
- An exception passes every argument of its constructor to `super().__init__`, or it does not
  pickle. No attribute of it holds the text.
- An `index` is an `int` for every refusal of a text that has a position, and the type is `int`
  where every reason has one, so that no typed caller tests for a `None` that no read gives. A
  reason that names no position, as ltr8-http's `NO_SLASH`, has `None`, and the type is
  `int | None`: -1 is an index in Python, and `text[-1]` is the last character. Where there is no
  text, as for a token to write, the error is a plain `ValueError`.
- An option is made a plain `int` before it is compared, since a subclass may compare as it likes.
- Two equal values answer alike. What a later answer depends on, such as the limit a form was read
  under, is a public field, in the equality and in the `repr`.
- A class that the library alone makes raises a `TypeError` that says so, for any arguments, and
  so does its `__init_subclass__`: `@final` binds only a type checker, and a subclass could
  otherwise override what a judgement reads, or make a value with no read.
- An operator on a caller's `str` runs the caller's method: `"+" in name` calls a subclass's
  `__contains__`. The plain `str` is taken first, and judged.
- A parser holds its options as plain values of its own, and not the caller's objects. An `IntEnum`
  or a `str` enum is otherwise in its `repr` and its pickle.
- A library whose name is a module of the standard library's shows its names imported, `from
  ltr8.uuid import parse_uuid`, since `from ltr8 import uuid` hides the other.
- `int` is not given a long run of zeros. Python 3.14 and 3.15 keep the memory made for the digits
  with the small number that they come to: 300 reads of 1 MiB of base32's zeros, with an `int` kept
  after each, held 200 MiB. A digit before the block, or the zeros left off, prevents it. The test
  keeps an `int` after each read and measures what is held, on 3.15 too.
- What only a `str` subclass needs is behind `type(text) is not str`, so that a plain `str` does not
  pay for it.

**Release** (`release.yml`): on a pushed tag `v*`, in two jobs.

1. A change sets `version` in `pyproject.toml`, in PEP 440's spelling, and its commit on `main` is
   tagged `v<version>`.
2. The `build` job refuses a tag that is not `v` and the version, or whose commit is not on
   `main`, runs the steps of the CI job on Python 3.11, and uploads `dist/` as an artifact.
3. The `publish` job holds `id-token: write` and runs nothing but the download and
   `pypa/gh-action-pypi-publish@release/v1`. It waits at the `pypi` environment for the owner's
   approval.

The trusted publisher is set on PyPI: owner `ltr8-io`, the repository, the workflow `release.yml`,
the environment `pypi`. Before the first upload it is a pending publisher on the owner's account,
which reserves no name. An account holds at most three pending publishers at a time, so first
releases go three at a time (2026-12-17). The environment `pypi`, with the owner as its required
reviewer and the tags `v*` alone admitted, is made before the first tag: a tag pushed with no such
environment has GitHub make an unprotected one, and the upload waits for nobody.

## Rust

One port, `ltr8-number-rust`, the pilot of [`number-pilot.md`](number-pilot.md). It has every file
of Files every port has, with the three closing sections of the README. Nothing in its build is the
library's own but its dependency and the cases it counts.

| File | Notes |
|---|---|
| `Cargo.toml` | The whole build. There is no build script, no workspace and no feature |
| `Cargo.lock` | Committed, so that a dependency's new version breaks no build here. Those who use the library resolve their own |
| `src/lib.rs` | The library's documentation and its exports. Every other module is private |
| `tests/hub/` | `suite.rs` reads a hub's cases and knows nothing of numbers, so another port copies it. It reads no case of octets yet. `main.rs` asks the library each case |
| `tests/` | A file for each kind of claim: the grammar, the values, the refusals |
| `scripts/fetch-references.sh` | Fetches the hub's suite at a pinned commit, as in Fetching shared data |
| `scripts/test-lowest.sh` | Runs the tests on the oldest dependencies that `Cargo.toml` admits, and puts `Cargo.lock` back |
| `.gitignore` | `/target/` and `.references/`, beside what every port has |

| | |
|---|---|
| Baseline | `edition = "2024"` and `rust-version = "1.85"`, the first Rust with that edition |
| Names | `ltr8-<project>` on crates.io, `ltr8_<project>` in code |
| Standard library | `#![no_std]`, with `alloc` |
| Lints | In `Cargo.toml`: `unsafe_code = "forbid"` and `missing_docs = "deny"`. `clippy` at its defaults, every warning an error |
| Format | `rustfmt` at its defaults, 100 columns. It wraps no comment, so the length of one is checked by hand |
| Dependencies | `bigdecimal` alone, with its default features off, for the two values Rust has no type for. A library that needs no such value has none |
| A dependency's version | The oldest that works, `"0.4.7"` and not `"0.4"`, which admits versions that do not compile |
| Dev dependencies | `serde_json`, which reads the suite |
| Files packaged | `include` names `src/`, `CHANGELOG.md`, `LICENSE`, `NOTICE` and `README.md`. The tests stay out, since they need the suite |
| Issues | `Cargo.toml` has no field for them, so the README alone names the hub's |
| Authors | `authors = ["David Ryan <oobles@users.noreply.github.com>"]`, by the owner's word of 2026-12-15 |
| Home page | `homepage = "https://ltr8.io/<project>/rust"`, the port's page on the website; `repository` the port's; no `documentation`, so that crates.io links docs.rs |
| Version on `main` | `0.0.0`, with `publish = false`, until the owner agrees one |

**The checks**, which the port's `CLAUDE.md` lists as its Build, in the order of the CI job:

```bash
./scripts/fetch-references.sh
cargo fmt --check
cargo clippy --locked --all-targets -- -D warnings
cargo test --locked
RUSTDOCFLAGS="-D warnings" cargo doc --locked --no-deps
cargo build --locked --target thumbv7m-none-eabi
./scripts/test-lowest.sh
```

- **The README's examples run as tests.** `src/lib.rs` includes the file under `#[cfg(doctest)]`.
- **The suite's counts are asserted**, by format and in all, so that a moved pin shows what it
  brings. A suite that is not fetched fails the tests.
- **A stated index past the end of its text is an error of the suite**, and the reader says so. One
  that clamped it hid a fault planted in the suite. `ltr8cases.py plant` finds such a reader.
- **`LTR8_HUB_NUMBER` names another checkout of the hub**, so that the port is tested on a change to
  the suite before the pin moves.
- **`thumbv7m-none-eabi` has no standard library**, so a build for it shows that the crate needs
  none.
- **`test-lowest.sh` names each version** with `cargo update --precise`. A dependency may itself
  admit versions that do not compile, as `bigdecimal` does of `num-bigint`, and the script then
  takes the oldest that does.
- **The newest dependency is tested too, on stable.** One may need a newer Rust than 1.85, and the
  lock then holds an older one. The README gives a caller of an older edition the `cargo update
  --precise` that serves.
- **An example of the README has no hidden line.** rustdoc hides one that begins with `# `, and
  GitHub and crates.io print it.

**The surface**, where a choice is Rust's and not the library's:

- A read gives a `Result`, and the caller names the type: `parser.parse::<i64>(text)`. The trait of
  the types is sealed, with a message of our own for a type that is not one, through
  `#[diagnostic::on_unimplemented]`. No signature names a dependency's type, so that another can
  join.
- A text is `&T` where `T: AsRef<[u8]> + ?Sized`. An index counts bytes.
- An error, its variants and any enum that may gain a member are `#[non_exhaustive]`.
- A grammar can be a constant, since its builder is `const`. A parser with bounds cannot, since a
  `BigDecimal` allocates.
- The dependency whose types a caller meets is exported with the library.
- An error that holds another either shows it through `Display` or returns it from `source()`. One
  that does both is printed twice by whatever walks the chain.
- Every public type has `Debug`, builders too, and the lint `missing_debug_implementations` holds
  it.
- A type that is read from a text has `FromStr`.
- `Display` of a type that is a text goes through `f.pad`, so that a width and a precision act on it
  as on a `String`. To change it after 1.0.0 changes what callers print.
- A text that is kept holds no more than its size. One whose length is known first is made in one
  allocation of it. One collected from an iterator grows by doubling, and keeps up to twice what it
  needs, so it is shrunk with `shrink_to_fit` before it is kept: running the iterator twice, to
  measure and then to fill, doubled the time of the dearest question. A test counts the
  allocations: `unsafe_code` is then `deny` in the manifest, the test's file allows it, and
  `src/lib.rs` has `#![forbid(unsafe_code)]`, which a test looks for.
- `AsRef<str>` is left out where a function takes a list of `AsRef<str>`, since a whole value would
  then pass for one member.
- `UnwindSafe` and `RefUnwindSafe` are decided, and tested. A field of `dyn Trait` takes both away
  in silence.
- A function that a caller passes is taken as `impl Fn`, and not by a trait of the library's own
  with a blanket implementation for `Fn`. Such a trait rules out `Box<dyn Trait>` and `&Trait` for
  good.
- Where equality goes by something shared, the documentation says when two values are equal, and
  tests hold two that are and two that are not.
- Where `builder()` is `const`, every setter is, or a parser with options cannot be a `static`. A
  list is taken as `&[T]`. A test holds such a `static`.
- `#[non_exhaustive]` on an enum and on its variants are two promises. A `compile_fail` doctest
  holds the second.
- A constant that lists the members of an enum is a `&[Self]` and no array, whose length is in its
  type. An array undoes the enum's `#[non_exhaustive]`.
- Every setter is asked in a `static`, and every public type of the traits that it promises, since a
  derive that is lost breaks callers and fails no test.
- A port declares that it lacks `lone_surrogates`.
- Where a parser borrows its lists, the README shows how one is kept in a `static`, and how one made
  when the program runs is kept.
- An iterator that the library gives is `FusedIterator` where it is one, and a test asserts it.
- The test that there is no dependency refuses any table whose header holds `dependencies`, but for
  `[dev-dependencies]`, and compares the block of `Cargo.lock` whole. One that looks under
  `[dependencies]` alone passes `[dependencies.serde]`.
- An unsigned type of a field is said in the documentation where a caller would take one from it, as
  a year of 0.

**CI** (`ci.yml`): on a push to `main` and on every pull request, `contents: read`, on
`ubuntu-26.04`, a matrix of Rust `1.85` and `stable` with `fail-fast: false`, the jobs named
`Rust 1.85` and `Rust stable`. `actions/checkout@v7` is the only action. The toolchain comes from
the runner's `rustup`, with `clippy`, `rustfmt` and the target, and `RUSTUP_TOOLCHAIN` selects it.
Every step runs on both, since `clippy` and the standard library each differ on the oldest. `stable`
moves by itself, so a new release of Rust can fail the lint with no change of ours.

**Release**: none has been made, there is no `release.yml`, and none of this is tried. What one
needs, by the documents of Cargo and crates.io:

1. **crates.io holds nothing for a review.** `cargo publish` makes a version public at once, and a
   version is permanent: a yank stops new dependents and deletes nothing. The owner's approval has
   to come before it, where npm and Maven Central have it after. `cargo package` writes the archive
   to `target/package/`, and `cargo package --list` names its files, for that review.
2. **The first version is the owner's to publish by hand**, with a token of their own. crates.io has
   no pending publisher, as PyPI has, so trusted publishing starts from the second. Nothing but
   publishing takes a name. crates.io limits how many new crates an account publishes in a short
   time, and answers `429 Too Many Requests` with the time to try again: eight first releases in
   an hour met it on 2026-12-17. A tag made before the refusal stays, and the crate is published
   from it once the time has passed.
3. **A trusted publisher after that**, set by the owner in the crate's settings on crates.io: owner
   `ltr8-io`, the repository, the workflow `release.yml`, and an environment.
4. **`release.yml`, on a pushed tag `v*`, in two jobs, as the Python's.** The first refuses a tag
   that is not `v` and the version, or whose commit is not on `main`, and runs the steps of the CI
   job. The second waits at the environment for the owner, with the owner as required reviewer and
   the tags `v*` alone admitted. It holds `id-token: write`, takes a token of 30 minutes from
   `rust-lang/crates-io-auth-action@v1`, and runs `cargo publish --locked`.
5. **The change that sets the version** sets it in `Cargo.toml` and `Cargo.lock`, removes
   `publish = false`, gives the changelog's section its version and day, and gives the README its
   install line. Its commit on `main` is tagged.
6. **`homepage`** is the port's page on the website, `https://ltr8.io/<project>/rust`, by the
   owner's ruling of 2026-12-15 (Home page, above).

## Go

One port, `ltr8-number-go`, the second of [`number-pilot.md`](number-pilot.md). It has every file of
Files every port has, with the three closing sections of the README.

| File | Notes |
|---|---|
| `go.mod` | The module's path and the oldest Go, `go 1.26.0`. It is the whole build |
| `go.sum` | None, since there is no dependency. A port that has one commits it |
| `doc.go` | The package's documentation. The sources are in the repository's root, a file for each part, since the import path is the repository's address |
| `suite_test.go` | Reads a hub's cases by the contract and knows nothing of numbers, so another port copies it. `hub_test.go` beside it asks the library each case |
| `*_test.go` | A file for each kind of claim, all in the package `number_test`, which sees the public surface alone |
| `example_test.go` | The examples, which run as tests and are shown on pkg.go.dev |
| `scripts/fetch-references.sh` | Fetches the hub's suite at a pinned commit, as in Fetching shared data |
| `.gitignore` | `*.test`, `*.prof` and `.references/`, beside what every port has |
| `NOTICE` | Its first line is the repository's name, `ltr8-<project>-go` |

| | |
|---|---|
| Names | The module is `ltr8.io/<project>`, which the library's page at https://ltr8.io/<project> resolves to the repository by a `go-import` tag, and the package `<project>`. Where the package's name is not the path's last element, the README shows the import with its name |
| Baseline | Go 1.26.0. Go supports its two newest releases |
| Dependencies | None, for the tests too. `testing`, `encoding/json` and `math/big` serve |
| Lints | `go vet`, every finding an error. No `unsafe` in the library |
| Format | `gofmt`. It wraps no line, so the length of a comment is checked by hand |
| Documentation | A doc comment on each exported name. pkg.go.dev shows them |
| Issues | `go.mod` has no field for them, so the README alone names the hub's |
| Home page | `go.mod` has no field for it, so the README names the port's page, `https://ltr8.io/<project>/go` |
| Version on `main` | None. No file holds one: the version of a module is its tag |

**The checks**, which the port's `CLAUDE.md` lists as its Build, in the order of the CI job:

```bash
./scripts/fetch-references.sh
test -z "$(gofmt -l .)"
go mod tidy -diff
go vet ./...
go test ./...
go test -run '^$' -fuzz FuzzRead -fuzztime 30s -fuzzminimizetime 10x .
GOARCH=386 go test ./...
```

- **The README's examples run as tests.** A test finds each of them in `example_test.go`.
- **The suite's counts are asserted**, by format and in all. A suite that is not fetched fails the
  tests. So does `go test all` in a program that uses the library, since it runs a dependency's
  tests and the suite is not in the module.
- **`LTR8_HUB_NUMBER` names another checkout of the hub**, as in the Rust.
- **`-fuzzminimizetime 10x` is needed.** By default Go may spend a minute on shortening one text. A
  run of 30 seconds in CI then asked 3,000 texts, and with it over a million.
- **A text that fuzzing finds at fault** is written to `testdata/fuzz/`, and is committed with the
  fix.
- **`GOARCH=386` is for an `int` of 32 bits.** It runs on x86 alone, and so in CI and not on a Mac
  of Apple's own processor.
- **The race detector is not run.** Nothing in the library runs at once or changes after it is made.
  With it the tests took two minutes in place of six seconds. A library that keeps a cache needs it.

**The traps** that the next port meets:

- `encoding/json` takes a key of any case for a field of a struct, and reads the escape of a lone
  surrogate as U+FFFD. The suite's reader looks for both.
- A Go string holds any bytes, so a port declares no capability lacking. A lone surrogate is the
  three bytes that UTF-8 would give it.
- `math.NaN()` is not the hub's NaN. The hub's is the bits `7ff8000000000000`.
- A text given to `big.Int.SetString` or `strings.Compare` has to be on the heap, and so a caller's
  `string(b)` of a short number is allocated. A copy made before the first, where it is used, and
  `cmp.Compare` in place of the second leave the caller's on the stack. `go build -gcflags=-m` shows
  which parameters leak, and `testing.AllocsPerRun` holds it.
- That a text over the limit is not read is held by memory that faults. `guard_test.go` of
  ltr8-bytes-go maps pages, makes all but the last few bytes unreadable with `syscall.Mprotect`, and
  turns the fault into a panic with `debug.SetPanicOnFault`. The text over that memory is made with
  `unsafe.String`, in the test alone, and the library needs no hook.
- `go test` without `-v` does not show a skip. A test that nothing else stands in for fails where it
  cannot run.
- A value made of a part of a text keeps the whole document in memory. `strings.Clone` frees it.
- `json.Unmarshal` gives a field U+FFFD for a lone surrogate or a byte that is no UTF-8, which may
  be a valid text with another meaning. `Rows.Scan` puts any text into a type that is a string. The
  README says that the text itself is given to `Parse`.
- A large array in a function is in the frame of every caller that the compiler inlines it into.
  ltr8-http's Go was one unit of cost from a frame of 18 KB for every read. Such a function is
  `//go:noinline`, with the reason.
- An `int64` that is an index is compared with the length before it is converted to an `int`, which
  may have 32 bits.

**The surface**, where a choice is Go's and not the library's:

- A read gives a value and an `error`. The error is a pointer to a type that `errors.As` finds, and
  beside it the value is the zero value.
- Options are a struct, whose 0 is one not set. Where 0 is a value of its own, as a bound is, the
  field is a pointer.
- The zero value of a type is of use. The zero grammar is the plainest one.
  Where a type has no value to fall back on, as ltr8-bytes's `Encoding` has not, its zero value
  panics where it is used, and the documentation says so.
- A type that is a number and stands for a name has `String()`. Without it `fmt.Println` prints the
  number, and to add it after a release changes what callers print.
- An option whose 0 is a limit that a caller may set is a pointer, and one whose 0 is the default is
  a plain number.
- A scan is called by a `switch` and not through a function in a field, or the text escapes and
  `Valid(string(b))` allocates.
- Where the zero value of a parser admits everything, a caller who ignores the error of its
  constructor has no option at all. The doc comment and the README say so, and a test holds that the
  value beside the error is the zero one.
- A README of a type that the standard library has names every lax read of it, `encoding/json` and
  `Rows.Scan` of `database/sql` among them, after a reading of their source.
- A text is a `string`, and a caller who holds bytes writes `string(b)`. A read of a text of any
  length, as a scan is, has a method for bytes too.
- A type whose values may behave alike and differ inside has a first field `_ [0]func()`, so that
  `==` does not compile. To add it after a release breaks a caller.
- A `*big.Int` is never shared with a caller, since either can change it.
- **A struct with no exported field has `MarshalText` and `UnmarshalText`**, or `encoding/json`
  writes it as `{}` with no error, and to add them after a release changes what callers write. The
  first refuses a zero value that is no value. The second reads to the default length, as a read
  with no option does, and is judged before it copies anything; a value written longer is read
  again by a parser of a larger maximum. `encoding/json/v2` answers otherwise than v1: a JSON null
  sets the zero value and calls no method, text that is no UTF-8 is refused before the method sees
  it, and the method's error is wrapped in a `*json.SemanticError`, which `errors.As` finds through.
- A position that is none is -1, and the documentation says when.
- A port declares what its hub's `docs/differences.md` says of a length of 0.
- A nil pointer to a type of the library panics where it is used, as the standard library's do. One
  that answers hides an error that its caller ignored.
- A function of a caller's that breaks its own contract is a bug, and the library panics with a type
  of its own, documented. It gives no second method that answers an `error` in its place.

**CI** (`ci.yml`): on a push to `main` and on every pull request, `contents: read`, on
`ubuntu-26.04`, a matrix with `fail-fast: false` of two jobs named `Go 1.26` and `Go 1.27`. The
first installs 1.26.0 exactly, the oldest that `go.mod` admits, and the second the newest 1.27.
`actions/checkout@v7` and `actions/setup-go@v7` are the only actions. `GOTOOLCHAIN: local` holds Go
to the version installed, where it would otherwise fetch another that `go.mod` asks for. The cache
is off, since a `go.sum` keys it. Every step runs on both.

**Release**: none has been made, and none of this is tried. What one needs, by Go's documents,
[Publishing a module](https://go.dev/doc/modules/publishing), the
[modules reference](https://go.dev/ref/mod) and the
[module mirror's page](https://proxy.golang.org/):

1. **A tag is the release.** There is no registry, no upload and no account, and nothing holds a
   version for a review. Once a tag `vX.Y.Z` is on GitHub, anyone can build with it. The owner's
   approval comes before the tag, and pushing the tag is the owner's own act. A tag of a prerelease,
   `vX.Y.Z-rc.N`, is as public and as lasting. No tag is made until every port of the project is
   ready to release that version.
2. **The module proxy keeps for good what it is asked for.** Go's default is to fetch through
   `proxy.golang.org`, which keeps a copy wherever it can, so that no build breaks. It takes no
   request to remove one, and the copy may stay though the tag or the repository is deleted.
   `sum.golang.org` records the hash of each version, so a tag that is moved gives those who use it
   a security error. A tag is never moved or used again.
3. **A commit with no tag can be kept too.** Asked for a module with no version, the proxy makes one
   up for the newest commit of `main`, a pseudo-version, and keeps that.
4. **So before the first tag nobody runs these** for a module of ours, nor has a tool or an agent
   run them:
   - `go get`, `go install`, `go run`, `go mod download` or `go list -m` of its path;
   - `go mod tidy` in another module that imports it, without the `replace` below;
   - its page on pkg.go.dev, which has a button to ask for it, or any address of `proxy.golang.org`
     or `sum.golang.org` that holds its path.

   The checks above are safe: in the module's own directory, Go asks nobody for it. To try the
   library from another program, that program's `go.mod` has the two lines below, and Go reads the
   directory alone. `GOPRIVATE=github.com/ltr8-io/*,ltr8.io/*` in the environment keeps Go from the
   proxy and the checksum database for every module of ours, and is a guard against a slip. It is in
   every port's CI and `CLAUDE.md` until the port's first release.

   ```
   require ltr8.io/<project> v0.0.0
   replace ltr8.io/<project> => ../ltr8-<project>-go
   ```

   A port that depends on another before either is released requires it at a pseudo-version of
   its `main`, with no `replace`. Under `GOPRIVATE` Go reads ltr8.io's `go-import` tag and clones
   the repository, and asks neither the proxy nor the checksum database.

5. **The change before the tag** gives the changelog's section its version and day, and takes from
   the README that nothing is released, with the `go get` line in its place. No file of the build
   changes. What is wrong in it cannot be mended after the tag, the day among it. CI is green for
   its commit on `main`, matched by SHA, and that is the commit tagged.
6. **A workflow on the tag comes too late** to refuse it, since the tag is already public. So there
   is no `release.yml`. A ruleset on GitHub can keep the tags `v*` to the owner, and from being
   moved or deleted.
7. **After the tag, the proxy is asked once**, which lists the version and brings it to pkg.go.dev:
   `GOPROXY=proxy.golang.org go list -m ltr8.io/<project>@vX.Y.Z`. pkg.go.dev
   shows the documentation of a module whose `LICENSE` it knows, and Apache-2.0 is one. Once the
   port and every ltr8 module it requires are released, `GOPRIVATE` comes out of its CI and its
   `CLAUDE.md`, and CI fetches as a user's build does, through the proxy and the checksum database.
   The ten ports took it out on 2026-12-17, each `go.sum` first checked against sum.golang.org.
8. **A bad version is retracted**, and not removed: a `retract` in the `go.mod` of a later version
   tells Go to pass it over. That takes a new version, which is the project's, in every port.
9. **A major version from 2 is in the import path**, `ltr8.io/<project>/v2`, and in `go.mod`
   ([`number-pilot.md`](number-pilot.md), decision 6).
10. **A port that depends on another ltr8 library** is released after it, since a `replace` counts
    in the module that is built and not in one it uses.

## The `/shipit` skill

The owner has decided that this skill is removed from every repository
(ltr8-io/ltr8-iregex#7, ltr8-io/ltr8-unicode-identifier#15). A new port has none. Its checks, the
`Refs` rule and the matching of a CI run to the head commit need a place in the port's
`CLAUDE.md`.

`.claude/skills/shipit/SKILL.md`, in both Java ports and the unicode-identifier TypeScript. It is
the flow for code work; a change of prose alone skips it. Its four parts are the same in each:

1. **Before the commit**: the port's own checks. The build and tests on the oldest runtime and
   the newest; a fix's test shown to fail without the fix; line length (Java); comments say why;
   the README says what the library now does; `CLAUDE.md`'s invariants still name their tests;
   generated files regenerate clean; a sweep of the hub's open issues.
2. **Issue, branch, commit, pull request**: the hub issue, a branch off `main`, one commit ending
   `Refs ltr8-io/ltr8-<project>#N` and the co-author line, `git push -u`, `gh pr create`.
3. **CI, verified against HEAD**: the run is matched to the head commit's SHA, since
   `gh pr checks --watch` can return the previous commit's run. Then stop.
4. **On the word to merge**: `gh pr merge <n> --merge`. The hub issue stays open.

## Fetching shared data

Both unicode-identifier ports have `scripts/fetch-references.sh`, the same script but for its
comments and the name of its pin. It clones the hub into the gitignored `.references/`, with a
sparse checkout of the one directory wanted, at one commit given as a full SHA. The pin is stated
in the script and nowhere else. A run that finds the commit checked out fetches nothing, and
`--force` fetches from scratch. The build fetches nothing itself: CI runs the script first, the
generated tables are committed, and CI fails where a committed table is not what the generator
writes.

**No archive is piped into `tar`.** macOS's stops reading at the end of the archive, the command
that writes it is then ended by SIGPIPE, and `pipefail` fails the fetch, 17 times in 1,000 under
load. It also unpacks a `.tar.gz` that lacks its last octets, and answers 0. A script writes the
archive to a file, tests one from GitHub with `gzip -t`, and unpacks from the file.
