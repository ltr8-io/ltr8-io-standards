# The versions kept

Each directory here is a version of the case format older than the current one, which a hub is
still written to. It holds that version's contract, `contract.md`, from its first marker to its
last, and its `ltr8cases.py`, each byte for byte as it was when the next version was made. Nothing
here is changed: a fix to an older version is no fix, and a hub that needs one moves to the
current version.

`../tools/sync.py` reads the line of a hub's `conformance/cases/README.md` that states its version,
and gives the hub that version's contract and code: the current version's from
`../../docs/case-format.md` and `../tools/ltr8cases.py`, an older one's from here. A version's
directory goes in the pull request that moves the last hub written to it. `sync.py --check` prints
the version each hub is written to.

Version 2 is kept since version 3, of ltr8-io/ltr8-io-standards#102.
