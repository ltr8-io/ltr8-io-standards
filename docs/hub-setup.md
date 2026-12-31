# A hub repository

How `ltr8-iregex` and `ltr8-unicode-identifier` are set up, file by file and setting by setting.

## Files

| File | iregex | unicode-identifier | Notes |
|---|---|---|---|
| `CLAUDE.md` | yes | yes | How the project is managed. Sections below |
| `README.md` | yes | yes | The account across the ports. Sections below |
| `CONTRIBUTING.md` | yes | yes | The rule for third parties, in full |
| `LICENSE` | yes | yes | Apache-2.0. Two variants exist, and neither is the one decided: `templates/LICENSE` here |
| `NOTICE` | yes | yes | The project name, the copyright line, then third-party terms |
| `.editorconfig` | yes | yes | UTF-8, LF, final newline, two spaces; four for the suite's language; Markdown keeps trailing whitespace |
| `.gitignore` | yes | yes | `.DS_Store`, `.claude/settings.local.json`, the suite's output and caches |
| `.github/ISSUE_TEMPLATE/config.yml` | yes | yes | `blank_issues_enabled: true`, identical in both |
| `.github/ISSUE_TEMPLATE/report.yml` | yes | yes | The form for a wrong answer or a disagreement |
| `conformance/` | yes | yes | The suite. The two designs differ: see below |
| `docs/` | no | yes | `surface.md`, `differences.md`, `adding-a-port.md`, `adding-a-unicode-version.md`, `releasing.md` |
| `.claude/skills/` | no | yes | `conformance`, `port-work`, `shipit` |
| `scripts/` | no | yes | `check-ucd.sh` |
| `ucd/` | no | yes | Shared data files, byte for byte, with `SOURCES.txt` and `license.txt` |
| `.github/workflows/ci.yml` | yes | no | iregex runs its suite against each port's `main`, on the oldest runtimes and the newest |

Neither hub has a build file at its root, or any implementation.

## `CLAUDE.md`

Both open with what the hub is, that the project is managed from it, that `README.md` is the
account a visitor reads and `CONTRIBUTING.md` the rule for third parties, and the paragraph on the
website: the documentation is published at https://ltr8.io, another agent tracks the repository,
and the manager does not edit the website.

| Section | iregex | unicode-identifier |
|---|---|---|
| The table of ports: port, directory, repository, package | in the opening | The ports |
| What is here and what is in a port | in prose | What is here, and what is not (a table) |
| How the manager works | How the manager works | The rules, and Working here |
| Issues, with the table of labels | Issues | Issues |
| A change, from issue to release | same title | same title |
| Versions, ending with where things stand | Versions | Versions |
| Adding a port | Adding a port, eleven steps | `docs/adding-a-port.md` |
| Conformance: what it is, how to run it, the last full run | Conformance | `conformance/README.md`, and the `/conformance` skill |
| Contributions | Contributions | Contributions |
| Commands | none | Commands |
| Conventions | Conventions | Conventions |

The Issues, A change, Versions and Contributions sections are the same text in both but for the
project's name and its conformance vocabulary. They are the template.

## `README.md`

| Section | iregex | unicode-identifier |
|---|---|---|
| Opening: what the standard is, what the project is, that this is the hub, the ltr8.io line | yes | yes, with a list of what the hub holds |
| The ports: a table | Language, Repository, Package, Released, Minimum runtime | Port, Repository, Package, Runs on, Unicode versions carried |
| Versions: the rule, then where things stand | yes | yes, with a second table: released, and what is on `main` for the next |
| Conformance: what is compared, the last run with each port's commit | Conformance | The comparison |
| The project's principles | none | No port is the reference; What every port holds |
| Reporting a problem | yes | yes |
| Contributing | yes | yes |
| Origin: written for TSON, knows nothing of it | yes | yes |
| Licence: the copyright line, then Apache-2.0 | yes | yes, with the data files' licence |

## `CONTRIBUTING.md`

The same five sections in both, in the same words but for the vocabulary: What to file (a wrong
answer, a disagreement, wrong documentation, a proposal), What a report should hold, What happens
to it, Pull requests (not accepted, and why), Licence.

## The issue form

`report.yml` is named "A wrong answer or a disagreement" in both. Its fields:

| Field | Type | iregex | unicode-identifier |
|---|---|---|---|
| Ports | multi-select dropdown, required | one option a port, as `Java (io.ltr8:ltr8-iregex)` | the same |
| Versions | textarea, required | port and runtime | port, runtime and its Unicode version |
| The input | textarea, rendered as text | The pattern (required), The input | The text (required), The question (required) |
| What should happen, and why | textarea, required | yes | yes |
| What happened | textarea, required | yes | yes |

A new port adds its option to the dropdown. A proposal or a report of wrong documentation is a
blank issue.

## GitHub settings

Read from the API.

| Setting | Both hubs |
|---|---|
| Visibility | public |
| Licence | Apache-2.0 |
| Default branch | `main` |
| Issues | on |
| Pull-request creation | collaborators only |
| Discussions | off |
| Wiki, Projects | on (the defaults, unused) |
| Merge commits, squash, rebase | all allowed; the convention is a merge commit |
| Delete branch on merge | off: a merged branch is deleted by the manager, once its issue is closed |
| Homepage, topics | unset |
| Branch protection, rulesets | none in the two first hubs. `ltr8-uuid` protects `main`: a pull request required, administrators held to it |
| Actions secrets, environments | none |

Descriptions:

- `ltr8-iregex`: "I-Regexp (RFC 9485): the project hub for the ltr8-iregex ports. Issues,
  conformance and versions for every language"
- `ltr8-unicode-identifier`: "Unicode identifiers and their security, one library in several
  languages: the shared Unicode data files, the conformance comparison of the ports, and the
  account across them"

## Labels

The eleven hubs have the same ten labels, colours included, and no others.

| Label | Colour | Description |
|---|---|---|
| `port: java` | `#B07219` | Affects the Java port |
| `port: typescript` | `#3178C6` | Affects the TypeScript port |
| `port: python` | `#3776AB` | Affects the Python port |
| `port: go` | `#00ADD8` | Affects the Go port |
| `port: rust` | `#DEA584` | Affects the Rust port |
| `all ports` | `#5319E7` | Affects every port |
| `conformance` | `#0E8A16` | The conformance suite or a disagreement between ports |
| `hub` | `#6A737D` | The hub itself: its documents, its process |
| `new port` | `#FBCA04` | A port to another language |
| `awaiting release` | `#E99695` | Implemented on main of every port it names; closes at the release |

A port's label colour is its language's colour on GitHub. A hub has a `port:` label for each of
the five languages, whether or not it has that port yet.

`awaiting release` was added to every hub on 2026-12-30, on the owner's words: "There are a few
issues open but it isn't clear which ones are implemented and waiting on release. Can a tag be
added that is visible on the issues list?" An issue of code carries it once its change is on
`main` of the hub and of every port it names, and keeps it until the release that holds the
change, when the issue is closed. The manager sets it when the last port's change is merged, and
takes it off if a port's change is reverted. An issue of documentation or configuration never
carries it, since it is closed when its change is done.

## Milestones and tags

- A milestone a minor or major version, titled `MAJOR.MINOR.0`. An issue that a patch of one port
  fixes sits in no milestone, and closes when that port releases the patch. A milestone made before
  the rule of 2026-12-16 keeps its name. iregex has `1.0.0` (closed) and `1.0.1` (open);
  unicode-identifier has `1.0.1` (open).
- The hub is tagged `vMAJOR.MINOR.0` when every port has released a minor or major version. A
  port's patch moves no hub tag. `ltr8-iregex` has
  `v1.0.0`. `ltr8-unicode-identifier` has no tag: its hub was made after the Java's 1.0.0.
- At 1.0.0 the seven hubs of the release of 2026-12-17 were tagged `v1.0.0` first, on 2026-12-16 in
  UTC, each port then pinned its suite to the tagged commit, and the ports were released on
  2026-12-17. The order at the next minor release is the owner's to say.
- Neither hub has a GitHub release.

## Conformance: two designs

Both hubs keep the suite under `conformance/`, both run it from the ports' working trees as they
stand, and both record a run with the commit of each port compared. The designs differ.

| | iregex | unicode-identifier |
|---|---|---|
| Entry point | `python3 conformance/differential/run.py` (`--full` for the whole corpus) | `conformance/run.sh [ports]` |
| Written in | Python, standard library only, with its own `ruff.toml` | Bash, with Node for the corpus and the comparison |
| Corpus | generated on each run from a fixed seed (`generate.py`, `derive.py`) | `corpus.txt`, committed, written by `corpus.mjs`; `declarations.json` |
| Adding a case | in the generator | in `corpus.mjs`, at the end, since a text's number is its line |
| A port's adapter | a runner beside the others: `run_python.py`, `run_typescript.mjs`, `run_java.java` | `drivers/<port>/run.sh` with a driver program: `build`, `version`, `<mode>` |
| Contract | "The runner contract": JSON lines in, JSON lines out, sharded | "A driver": line formats held by the comparison itself |
| How ports are built | the harness compiles each from source into its own output directory | each driver runs the port's own build |
| What is compared | each pair of ports, every answer | every port's output, on hosts of one Unicode version |
| Deliberate differences | `compare.ALLOWANCES`, listed in the harness's README | rules in `compare.mjs`, each naming an entry of `docs/differences.md` |
| Exit | `1` on any disagreement | `0` agree, `1` differ, `2` no comparison could be made |
| Hosts | extra runs on other interpreters and JDKs (`--also-python`, `--also-jdk`) | one run a Unicode version, hosts chosen by `JAVA_HOME` and the Node on the path |
| Check of the suite itself | `mutation_check.py`: 24 planted defects, 23 caught | a planted difference is shown to be reported |
| Output | `conformance/differential/out/`, ignored | `conformance/out/`, ignored |
| In CI | yes: the checker, the cases against each port's `main`, and the harness's small run | no (hub issue #8) |

iregex also has a suite of stated cases, beside the harness: `conformance/cases/` holds JSON files
of patterns, inputs and verdicts that every port must answer as stated, with a `README.md` that is
the contract a port's reader is written to, and `conformance/tools/` keeps it (`check.py`,
`run_ports.py`). No port reads the suite in its own tests yet (hub issue #1). unicode-identifier
has no expected answers from outside its ports, and its comparison does not run in CI (hub issues
#9 and #8).

Environment variables name a port's location where it is not the sibling directory, as none is
since 2026-12-18 (`project-model.md`, On the development machine): `IREGEX_PYTHON_SRC`,
`IREGEX_TYPESCRIPT`, `IREGEX_JAVA`, `IREGEX_RUST`, `IREGEX_GO`; `JAVA_PORT`, `TYPESCRIPT_PORT`,
`PYTHON_PORT`, `GO_PORT`, `RUST_PORT`.

## The hub's skills (unicode-identifier only)

| Skill | What it is |
|---|---|
| `/shipit` | The flow for a change to what the ports share: checks before the commit, then issue, branch, commit, pull request, CI verified against the head commit, and a merge on the owner's word. Every port's `/shipit` is this flow with the port's own checks |
| `/port-work` | The brief that gives a port's work to a worker and takes it back: the eight parts of a brief, the two stops, and what the manager checks before telling the owner |
| `/conformance` | Running the comparison, reducing a difference, settling it by the standard, recording it, and writing down a difference that is deliberate |

iregex has no skills in its hub. Its `CLAUDE.md` section "How the manager works" carries the same
practice in six bullets. The owner has decided that `/shipit` goes from every repository and that
every hub has the other two (`CLAUDE.md` here, What the owner has decided).

## The hub's documents (unicode-identifier only)

| File | What it holds |
|---|---|
| `docs/surface.md` | Each question's name in each language: the map of the public surface across ports |
| `docs/differences.md` | Where the ports differ on purpose. An entry that changes an answer has a rule in the comparison naming it |
| `docs/adding-a-port.md` | What a new port decides before any code, what its repository holds, and how it joins |
| `docs/adding-a-unicode-version.md` | What changes in the hub and then in each port |
| `docs/releasing.md` | The project version, the rules every port keeps, and what happens before, at and after a release |

## Shared data (unicode-identifier only)

`ucd/<version>/` holds the Unicode data files exactly as unicode.org serves them, and
`ucd/SOURCES.txt` has a row a file with its URL. A port carries no copy: its
`scripts/fetch-references.sh` sparse-checks out `ucd/` alone, at a commit pinned by full SHA, into
a gitignored `.references/`. `scripts/check-ucd.sh` in the hub holds the files to `SOURCES.txt`
and each port's pin to a commit of the hub's `main`. This is the pattern for any project whose
ports are generated from data that belongs to a standards body.
