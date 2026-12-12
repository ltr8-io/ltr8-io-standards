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
  seven TypeScript ports from the TSON implementations, in December 2026, and in the Java ports the
  fixes their pull requests wait on.

## The projects

| Project | Standard | Hub directory | Ports | State |
|---|---|---|---|---|
| ltr8-iregex | I-Regexp, RFC 9485 | `../ltr8-iregex` | Java, TypeScript, Python | 1.0.0 released by every port |
| ltr8-unicode-identifier | UAX #31, UAX #15, UTS #39 | `../ltr8-unicode-identifier` | Java, TypeScript | 1.0.0 released by the Java; the TypeScript joins at 1.0.1 |
| ltr8-uuid | UUIDs, RFC 9562 | `../ltr8-uuid` | Java, TypeScript | on GitHub, `main` protected in each; the Java holds a first implementation; on hold while the TSON implementations rewrite the library; nothing released |
| ltr8-bytes | Base encodings, RFC 4648 | `../ltr8-bytes` | Java, TypeScript | on GitHub, `main` protected in each; no implementation; the TSON implementations confirm the library first |
| ltr8-datetime | Dates, times and durations, RFC 3339 | `../ltr8-datetime` | Java, TypeScript | on GitHub, `main` protected in each; no implementation; the TSON implementations confirm the library first |
| ltr8-http | HTTP field values: the media type, RFC 6838, RFC 9110, RFC 6839 | `../ltr8-http` | Java, TypeScript | on GitHub, `main` protected in each; no implementation; the TSON implementations confirm the library first |
| ltr8-internet | Network identifiers: RFC 3986, RFC 3987, RFC 4291, RFC 4632, RFC 9542, IDNA2008, RFC 5322 | `../ltr8-internet` | Java, TypeScript | on GitHub, `main` protected in each; no implementation; the TSON implementations confirm the library first |
| ltr8-number | A number's text: RFC 8259 and wider forms | `../ltr8-number` | Java, TypeScript | on GitHub, `main` protected in each; no implementation; the TSON implementations confirm the library first |
| ltr8-jsonpointer | JSON Pointer, RFC 6901 | `../ltr8-jsonpointer` | Java, TypeScript | on GitHub, `main` protected in each; no implementation; the TSON implementations confirm the library first |

The standards of the six with no implementation are the owner's to confirm: five are those of the
TSON Java module each is seeded from, and ltr8-jsonpointer has no such module yet. The hub of the
second project is `ltr8-unicode-identifier`, singular. A port's directory is `../<hub>-<language>`.
The website is `../ltr8-io`, which another agent keeps from the hubs.

## The notes

| File | What it holds |
|---|---|
| [`docs/project-model.md`](docs/project-model.md) | The shape every project has: hub, ports, names, issues, versions, the flow of a change, the owner's stops, the conventions, the website |
| [`docs/hub-setup.md`](docs/hub-setup.md) | A hub repository file by file, its GitHub settings, labels and milestones, and the two conformance designs |
| [`docs/port-setup.md`](docs/port-setup.md) | A port repository file by file, for Java, TypeScript and Python: build, CI, release, `CLAUDE.md` and README sections |
| [`docs/inconsistencies.md`](docs/inconsistencies.md) | Where the two projects differ from each other, and what a new project has to choose between |
| [`docs/new-project-checklist.md`](docs/new-project-checklist.md) | The steps to stand up a new project, derived from the two, with the decisions that are the owner's |
| [`docs/length-limits.md`](docs/length-limits.md) | The default maximum length of each type, what it counts, and what each hub has still to settle |
| [`docs/case-format.md`](docs/case-format.md) | The case format of the seven hubs' stated cases, its decisions, and the contract each hub's `conformance/cases/README.md` holds |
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
  type, or its type cannot hold the standard's value exactly, the port defines its own. The ports
  agree in their answers, not in their types.
- **A library's runtime dependencies are of the ltr8 family alone.** It may depend on another
  ltr8 library, and on nothing outside the family.
- **A parser refuses with a typed syntax exception** that carries a stable reason code and an
  index, as ltr8-uuid's does, and nothing returns null. A check that answers a boolean, with no
  exception, may be needed beside it: ltr8-io/ltr8-uuid#3 is the case for one.
- **Every type of a variable length has a maximum length by default, which a caller can override.**
  The defaults are in [`docs/length-limits.md`](docs/length-limits.md).
- **The ports give the same reason and index for the same text**, and not the same verdict alone,
  since more languages are to follow. A difference on purpose is in the hub's `docs/differences.md`.
- **What turns on Unicode follows the host's version**, and no version is fixed for the family. Two
  hosts of different versions may part on a code point assigned between them. A library is kept so
  that it moves to each new version of Unicode.
- **All work goes through a pull request.** Nothing is committed to `main` directly, and `main`
  is protected in every repository so that it takes only a pull request whose checks passed.
- **A pull request of code is assessed by an agent that did not write it**, one that sees the
  project and the pull request and nothing else. A pull request of documentation alone needs no
  assessment.
- **The manager merges every pull request**, when its assessment is clean.
- **Only a release waits for the owner's word**: its tag, and its publishing, which is the
  owner's own act. A commit to a branch waits for nothing.
- **An issue of documentation or configuration is closed as soon as its change is done.** Only an
  issue of code waits for a release. A README, another document or a configuration change is
  closed when it is on `main` in every repository it names.
- **Merged branches are cleaned up after the issue is closed.** The manager deletes the branches
  merged for a closed issue, on GitHub and in the local clones, in the hub and in each port.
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

The TSON implementations for Java and TypeScript prepare and confirm every library of atoms and
values first: ltr8-bytes, ltr8-datetime, ltr8-http, ltr8-internet, ltr8-jsonpointer, ltr8-number
and ltr8-uuid. A library moves to its own repositories once they have confirmed it. Until then:

- every hub's manager session is stopped, by the owner;
- ltr8-uuid is on hold while the TSON implementations rewrite it;
- the other six are a hub and a Java and a TypeScript port each, on GitHub and configured as
  ltr8-uuid's are, with no implementation.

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
