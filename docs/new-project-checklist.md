# Standing up a new project

The steps the two projects went through, in the order that worked, as a checklist for any other. It
is derived from the two. ltr8-uuid is the first project stood up from it, as far as step 20.
ltr8-bytes, ltr8-datetime, ltr8-http, ltr8-internet and ltr8-number are copied from it, the hub as
it stood before its answers were settled and the two ports at their first commits, as far as step 20
without steps 14 to 16: on GitHub, configured as ltr8-uuid's are, with no first issues and no
implementation. They state the family dependency rule, the rule of the value's type and the refusal
convention, in the hub and in each port, which ltr8-uuid's do not all state: one of the five is the
set of files to copy for the next, at its first commits, and ltr8-jsonpointer is copied from
ltr8-bytes so, to the same step. In a new Java port, `scripts/check-line-length.sh` takes
`--files` until the first commit, since its default compares with `HEAD`. Creating a repository,
changing a repository's settings and anything sent to a registry wait for the owner's word.

`<project>` is the family name without `ltr8-`. `project-model.md` has the name of everything
derived from it.

## The owner's decisions, before anything is made

1. **The standards**, by number. A project is named for what it implements: its README's first
   paragraph, its repository descriptions and its website entry all cite them. For the five
   with no implementation they are those of the TSON Java module each is seeded from, until the TSON
   implementations confirm the library.
2. **The slug.** It becomes the repository family, the Maven artifact, the Java package, the npm
   and PyPI names and the URL. It must not collide with a language or a locale on the website.
   A hyphen becomes a dot in the Java package and the Python import.
3. **The languages**, and which comes first.
4. **Where the code comes from.** Both existing libraries were modules of a TSON implementation,
   moved out with their history. The TSON Java implementation has a module for each library of
   atoms and values, `ltr8-<project>` (package `io.ltr8.<project>`): bytes, datetime, http,
   internet, number and uuid. The TSON implementations for Java and TypeScript prepare and
   confirm each there first, and it moves out once they have. A project with no such seed
   starts from the standard.
5. **No port is the reference.** Decided: the standards are. The first port written is a port
   among the ports.
6. **What the ports share beyond the suite.** Data files that belong to a standards body go in
   the hub, byte for byte, and each port pins a commit (`hub-setup.md`, Shared data).
7. **What the host answers.** Both libraries take from the runtime what the runtime knows:
   Unicode data. A date-and-time or a URI library has the same question about time zones, the
   calendar, IDNA tables. It is each port's first design decision. The value's type is part of
   it, and decided: a port uses its host's built-in type where there is one, preferably
   immutable, and defines its own where there is none or the host's cannot hold the standard's
   value exactly (`project-model.md`). Decided too: a library depends at runtime on ltr8
   libraries alone, and a parser refuses with a typed syntax exception that carries a reason
   code and an index.
8. **The first project version.** Both began at 1.0.0.

## The hub

9. The directory `../hubs/ltr8-<project>`, with `git init` on `main`.
10. The files (`hub-setup.md`, Files):
    - `LICENSE`, a copy of `templates/LICENSE` here, committed `100644`; `NOTICE`,
      `.editorconfig`, `.gitignore`.
    - `README.md`, with the sections of `hub-setup.md`.
    - `CONTRIBUTING.md`, the template with the project's vocabulary.
    - `CLAUDE.md`: the opening, the table of ports, and the Issues, A change, Versions and
      Contributions sections as the existing hubs have them.
    - `.github/ISSUE_TEMPLATE/config.yml` and `report.yml`, the fields renamed for what this
      library is asked.
    - `.claude/skills/`: `port-work` and `conformance`, from the unicode-identifier hub, with the
      project's names. No `shipit`.
    - In `CLAUDE.md`, the rule of a change: all work goes through a pull request, a pull request
      of code is assessed by an agent that did not write it and sees the project and the pull
      request alone, documentation needs no assessment, the manager merges when the assessment
      is clean, and only a release waits for the owner's word.
    - `docs/`: `differences.md`, `adding-a-port.md`, `releasing.md`, and `surface.md` once there
      are names.
    - `conformance/`: its `README.md` first, stating what is asked, how a port's adapter is
      invoked and what it writes, and the exit statuses.
11. The repository `ltr8-io/ltr8-<project>`: public, Apache-2.0, issues on, pull-request creation
    restricted to collaborators, wiki and projects off, a description on the hubs' pattern, and
    `main` protected so that it takes only a pull request whose checks passed. The first commit
    is pushed before the protection is set. A hub with no CI job requires the pull request alone.
12. The labels: delete GitHub's defaults, create the seven with their colours
    (`hub-setup.md`, Labels), a `port:` label a language.
13. The milestone for the first project version.
14. The first issues: one `new port` issue a port.

## Each port

15. The design, before any code (`ltr8-unicode-identifier/docs/adding-a-port.md`): what the host
    answers, the names in the language's idiom, what the port will not have and why.
16. The brief, and then the library and its tests by separate agents working from it.
17. The directory `../<language>/ltr8-<project>-<language>`, with `git init` on `main`, from the
    language's template (`port-setup.md`): the build files, `ci.yml`, `release.yml` where the
    registry has trusted publishing, the scripts, `LICENSE` from `templates/LICENSE` here,
    `NOTICE`, `CONTRIBUTING.md`, `CHANGELOG.md`. No `shipit` skill: the
    checks before a pull request are a section of the port's `CLAUDE.md`. A port with no source
    builds: the Java has no `module-info.java` until its first type, since a module cannot export
    an empty package, and the TypeScript exports nothing and tests that it does. Every workflow
    runs on `ubuntu-26.04`, and the Java has an `.editorconfig`.
18. `README.md` with the siblings' sections, the closing three among them. `CLAUDE.md` with its
    sections, each invariant naming its test.
19. The repository `ltr8-io/ltr8-<project>-<language>`: public, Apache-2.0, issues off,
    pull-request creation restricted to collaborators, wiki and projects off, `main` protected,
    the description `<Standard> for <Language>: <what it does>`. Package metadata names the hub's
    issues.
20. CI green on the oldest runtime admitted and on the newest released line. The protection of
    `main` is set after that first run, which gives the names of the checks it requires: `Java 21`
    and `Java 27`, `Node 24` and `Node 26`. It requires a pull request with no approving review,
    holds administrators to the same rule, and allows no force push and no deletion.
21. The port's adapter in the hub's `conformance/`, and a run that passes against every other
    port, with each deliberate difference written down.

## The registries

Each is the owner's own account and act.

22. **Maven Central**: the `io.ltr8` namespace is verified. A release is a signed bundle uploaded
    and held, then published by the owner in the Central Portal.
23. **npm**: the `@ltr8` scope exists. The first version of a new package is staged by the owner,
    signed in; after it, `npm trust github` makes `release.yml` the trusted publisher, allowed to
    stage alone.
24. **PyPI**: a pending trusted publisher on the owner's account, naming the repository, the
    workflow `release.yml` and the environment `pypi`. In the repository, the `pypi` environment
    with the owner as required reviewer and a deployment policy of the tags `v*`. A pending
    publisher reserves no name.
25. A release candidate through each, approved by the owner, before the release that aligns.

## Joining

26. The release of the first version, `MAJOR.MINOR.0`, in every port, each by its own Releasing
    section.
27. The hub: each port's row in `README.md` and in `CLAUDE.md`, its option in the issue form, its
    label. The hub tagged `vX.Y.Z`.
28. The website, which is its agent's to change: the project in `src/data/registry.ts`, an
    overview, and each README synced. What the hub must have ready is a README whose table of
    ports is true.
29. Here: the project's row in `CLAUDE.md`.

## For the session that manages the new hub

A new hub gets a manager session of its own, opened in its directory. It needs from this
directory nothing but its own `CLAUDE.md`, which is why step 10 writes that file whole rather
than pointing here.
