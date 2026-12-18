# Where the two projects differ

The two projects follow one model and were set up separately, so they differ in places.
Some differences are the library's own and belong. The rest are choices a new project has to make
one way or the other, and candidates for alignment in the existing two.

Nothing in the existing repositories has been changed from here. The hubs and ports are their
managers', and the differences worth settling are raised as issues at each hub: see Raised as
issues, below. The last column of each table is this session's reading at the time of the review.

## What was reviewed

| Repository | Commit | State |
|---|---|---|
| `ltr8-iregex` | `e4b633b` | `main`; untracked `conformance/cases/` and `conformance/tools/` |
| `ltr8-iregex-java` | `d261f98` | `main`, clean |
| `ltr8-iregex-typescript` | `fedbc93` | `main`, clean |
| `ltr8-iregex-python` | `361c8e5` | `main`, clean |
| `ltr8-unicode-identifier` | `7a897d5` | `main`, clean |
| `ltr8-unicode-identifier-java` | `aa4bc3c` | `main`, clean |
| `ltr8-unicode-identifier-typescript` | `4835422` | branch `the-npm-that-stages`, one commit ahead of `main` at `5402a26` |
| `ltr8-io` | `d979fbe` | `main` |

GitHub's settings, labels, milestones, tags and environments were read from the API.

Both projects have moved since. The iregex hub has committed its suite of cases and a CI workflow
(`0aaab93`), and the unicode-identifier TypeScript has merged its npm guard (`bb8c780`).

## Raised as issues

| What | iregex | unicode-identifier | Rows below |
|---|---|---|---|
| No port is the reference | #6 | holds it already | H1, P13 |
| The hub is laid out as the sibling's: `docs/`, `/port-work`, `/conformance` | #12 | is the template | H2, H3, H11, H12 |
| All work through a pull request, code assessed by an agent that did not write it, merged by the manager; `main` protected; only a release on the owner's word; merged branches deleted once their issue is closed; an issue of documentation or configuration closed as soon as it is done; `/shipit` removed | #7 | #15 | H4, P1, P2 |
| One `LICENSE` in every repository, the same in every project: `templates/LICENSE` here, which no repository carries yet | #8 | #16 | H9 |
| The TypeScript's release workflow states the npm it needs | #9 | #5, merged | P4 |
| The Java's POM names the hub's issues | #10 | has it | P5 |
| CI runner, `.editorconfig`, `.gitignore`, wiki and Projects | #11 | #18 | H10, H13, P6, P8, P11, P14 |
| GitHub's default labels deleted | has none | #17 | H7 |

The iregex hub has closed every issue of this table, #6 to #12, its manager reporting each change
on `main` in the hub and the ports. The rows below still describe that project at the commits
above, before those changes.

Not raised: H5 and H6 (the conformance designs, which the iregex hub is reworking under its #1),
H8, P7, P9, P10 and P12, which follow from history or from the library. P3, the Java's release by
hand, is raised by the unicode-identifier manager as its #19.

## The hubs

| # | What | iregex | unicode-identifier | Reading |
|---|---|---|---|---|
| H1 | Is a port the reference? | The Java is "the original"; the TypeScript and the Python are "written against" it, and a new port reads "both references" | "No port is the reference": the standards settle a difference | The largest difference of principle. The website's rules say neither hub names a reference. A new project should take the unicode-identifier rule |
| H2 | Skills in the hub | none; six bullets in `CLAUDE.md` | `/shipit`, `/port-work`, `/conformance` | The skills are the more complete form. A new hub should have all three |
| H3 | `docs/` | none; Adding a port is in `CLAUDE.md`, intended differences in the harness's README | five documents | `differences.md`, `adding-a-port.md` and `releasing.md` are general. `surface.md` is useful to any project with more than one port |
| H4 | How a hub change lands | commits to `main` on the owner's word | prose to `main`; `conformance/`, `ucd/`, `scripts/` and skills by `/shipit`, through a pull request | The second is stricter and has the stops written down |
| H5 | Conformance design | Python harness, generated corpus, pairwise, `ALLOWANCES` | Bash and Node, committed corpus, drivers, rules naming `differences.md` | Each fits its library. What a new project should share is the contract: one entry point, an adapter a port, a written list of deliberate differences, an exit status that tells "differ" from "not compared" |
| H6 | Exit status of the suite | `1` on disagreement | `0`, `1`, and `2` for no comparison made | The three-way status keeps a failed build from reading as agreement |
| H7 | Labels | the seven | the seven, and GitHub's nine defaults | Remove the defaults in a new hub |
| H8 | Hub tag | `v1.0.0` | none | Follows from history. A new hub is tagged at its first aligned release |
| H9 | `LICENSE` text | appendix filled in: `Copyright 2026 Litterat Pty Ltd`; mode 644 | appendix left as the template, `[yyyy] [name of copyright owner]`; mode 755 | Two files are in use across the eight repositories. Pick one; the filled-in, non-executable one is in four of them |
| H10 | `.gitignore` | has `.idea/` | lacks it | Trivial |
| H11 | `CLAUDE.md` section order | Ports, How the manager works, Issues, A change, Versions, Adding a port, Conformance, Contributions, Conventions | Ports, What is here, The rules, Issues, A change, Versions, Contributions, Commands, Working here, Conventions | Same content, different cut. A new hub needs one order |
| H12 | README's ports table | Language, Repository, Package, Released, Minimum runtime | Port, Repository, Package, Runs on, Unicode versions carried; a second table for versions | The website reads these. One set of column names would help its agent |
| H13 | Wiki | on | on | Unused in both. Off in `ltr8-unicode-identifier-java` alone |

## The ports

| # | What | Where it differs | Reading |
|---|---|---|---|
| P1 | `/shipit` skill and a Shipping a change section | Present in both Java ports and the unicode-identifier TypeScript. Absent in `ltr8-iregex-typescript` and `ltr8-iregex-python` | Every port should have it: the hub's `/port-work` brief tells a worker to read it |
| P2 | Branch protection on `main` | `ltr8-iregex-java` requires its two CI checks and a pull request. No other repository protects `main` | Decide once. The flow already assumes a pull request and green CI |
| P3 | Release automation | TypeScript and Python release from a tag through a workflow and a trusted publisher. Java releases by hand, with a Central Portal token in the environment of the shell | Maven Central has no trusted publishing, so the Java differs by necessity. It is the one release that handles a credential |
| P4 | The npm version guard | The unicode-identifier TypeScript's release workflow refuses an npm older than 11.15.0, on a branch not yet merged. The iregex TypeScript's has no such step | The same defect exists in both; only one hub has the issue (unicode-identifier #5) |
| P5 | `issueManagement` in the POM | In the unicode-identifier Java, naming the hub's issues. Not in the iregex Java | The npm and PyPI ports both name the hub's issues. The iregex Java's POM should too |
| P6 | `.editorconfig` | In the TypeScript and Python ports. In neither Java port | The Java ports wrap at 125 and indent by four; an `.editorconfig` would say so |
| P7 | Line length | 125 in Java, 100 everywhere else | Deliberate, and stated in each `CLAUDE.md` |
| P8 | CI runner | `ubuntu-26.04` in the Java ports; `ubuntu-latest` in the others | Pinned is the more reproducible. Pick one |
| P9 | CI matrix | Oldest and newest in four ports; the unicode-identifier TypeScript adds `24.3.0`, the oldest Unicode version it carries | The library's own need |
| P10 | Version on `main` between releases | Java `-SNAPSHOT`, iregex TypeScript `-rc.0`, Python `.dev0`; the unicode-identifier TypeScript holds `1.0.1` itself | The last is a port about to make its first release |
| P11 | `.gitignore` | The unicode-identifier TypeScript lacks `.DS_Store` and `.idea/` | Trivial |
| P12 | README sections | The iregex ports share one order. The unicode-identifier ports share another, and the Java puts A first look before Requirements | The closing three sections are the same everywhere. The rest follows the library |
| P13 | How a port describes the others | iregex ports: "the counterpart of the Java library". unicode-identifier: "another port" | Follows H1 |
| P14 | Unused repository features | Wiki and Projects are on in most | Switch off what is not used when a repository is created |

## What the two already share exactly

These are safe to copy into a new project without a decision:

- The Issues, A change from issue to release, Versions and Contributions sections of a hub's
  `CLAUDE.md`.
- `CONTRIBUTING.md`, in the hub and in a port.
- `.github/ISSUE_TEMPLATE/config.yml`, and the shape of `report.yml`.
- The seven labels with their colours and descriptions.
- A port's `CONTRIBUTING.md`, the closing three sections of its README, and the port paragraph of
  its `CLAUDE.md`.
- Java: `build.gradle.kts` but for names, the wrapper, `scripts/check-line-length.sh`,
  `scripts/upload-central-bundle.sh`, `ci.yml`, the `/shipit` skill.
- TypeScript: `tsconfig.json`, `tsconfig.build.json`, `test/tsconfig.json`, `tsup.config.ts`,
  `vitest.config.ts`, `.prettierrc`, `.nvmrc`, `.editorconfig`, the scripts of `package.json`,
  `ci.yml` and `release.yml` but for the library's own steps, `scripts/smoke.sh` but for its
  check.
- Python: `pyproject.toml` but for names, `ci.yml`, `release.yml`, `scripts/smoke.sh` but for its
  check.
- GitHub settings of a port: public, Apache-2.0, issues off, pull-request creation restricted to
  collaborators.

## Open in the existing projects

Not differences between the two, but things a new project inherits:

- No hub runs its conformance suite in CI. It runs on the development machine, against the ports'
  working trees, which variables name (`project-model.md`, On the development machine).
- No project has expected answers from outside its own ports.
