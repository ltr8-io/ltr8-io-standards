# The case format

The suite of stated cases that the hubs of ltr8-bytes, ltr8-datetime, ltr8-http,
ltr8-http-structuredfields, ltr8-internet, ltr8-jsonpointer, ltr8-number, ltr8-unicode-identifier,
ltr8-unicode-units and ltr8-uuid hold in `conformance/cases/`, and the tools that keep it.
ltr8-iregex's suite (`../hubs/ltr8-iregex/conformance/cases/README.md`) is the model; its design is
the one this format generalises from one question, a pattern's verdict, to many formats, each read,
written or both.

A case states a text or a value, the question asked of it, and the answer: the value read, the
text written, or the refusal, its reason and index or its constraint. A refusal holds nothing of
the input (Judging a case). A refusal's words, the shape of a port's surface, what it allocates
and how fast it runs are each port's own, and no case states them.

## Where it lives

- The contract is the section between the markers below. Each hub's
  `conformance/cases/README.md` holds the contract of the version it is written to byte for byte,
  between the same markers, followed by the hub's own sections: its formats, its options, its
  values, its reasons, its families. A reader's author needs that README and nothing else.
- The shared code is [`../conformance/tools/ltr8cases.py`](../conformance/tools/ltr8cases.py): the
  layout of a file, the checks of the contract, the check of a README's line stating the version, of
  the contract between its markers and of its tables of families, of capabilities, of choices, of
  limits and ceilings, of the writer's reasons, of the writer's options and of the bounds of a run
  of digits, and the planted faults. Each hub holds a copy of its version's at
  `conformance/tools/ltr8cases.py`, byte for byte, so that its tools run with no other repository
  beside it, in CI among others. A hub's own `write_cases.py` makes its families and its `check.py`
  names its formats; neither is shared. The shared code carries the digest of its version's
  contract, so that a hub's own `check.py` holds the contract in its README as `sync.py --check`
  does here, and its tests hold the digest to the contract below.
- [`../conformance/tools/sync.py`](../conformance/tools/sync.py) writes the copy and the contract
  into each hub found in `../hubs`, or in the directory `LTR8_HUBS` names, and with `--check`
  writes nothing and exits 1 where one differs. It gives each hub the version its README states,
  on its line before the contract. The current version is the contract below and the shared code.
  An older version that a hub is still written to is kept in
  [`../conformance/versions/`](../conformance/versions/), a directory a version, holding its
  `contract.md` and its `ltr8cases.py` byte for byte as they were. A hub moves to the current
  version when its README's line says so and `sync.py` writes it, and a version's directory goes
  when no hub is written to it. `sync.py` reads a hub's working tree, so a clone behind its `main`
  differs. A run that finds no hub fails. Eight TypeScript ports' tests read `LTR8_HUBS` too, so
  it is set for the one command and not exported (`project-model.md`, On the development
  machine). A change to the contract or the shared code is made here and synced, never in a hub,
  and an older version kept is never changed.
- A hub that moves to a version changes its `check.py`, and its `write_cases.py` where the cases
  change, in the same pull request, to that version's `Spec` and `Format`. A `check.py` that passes
  `Format` a field the version does not have stops with a message that names the field and what it
  became, as `writer_options`, which version 3 calls `plain_write_options`.

## The decisions

The unit an index counts, the unit a length counts and where the shared code lives are decided,
and so is each that names ltr8-io/ltr8-io-standards#102, the owner's ruling of 2026-12-27 on
version 3, but where its row says it is a reading of the ruling for the owner to confirm, and each
that names ltr8-io/ltr8-io-standards#112, the rule of a refusal's index, of which the owner said
"that seems right." on 2026-12-30. Each other is the owner's to confirm. The alternative to each is
named.

| Decision | Taken | Alternative |
|---|---|---|
| The unit an index counts | Code points of the text; octets where the input is octets | UTF-8 octets, native to Go and Rust; UTF-16 units, native to Java and JavaScript; or every index stated in two units |
| The unit a length counts | Code points, unless the hub's README says otherwise for a format | The port's native unit, which makes a text beyond ASCII answer differently by port |
| The unit an option's length counts | For an option that bounds a value, the value's own, which the hub's README names for the option (octets for ltr8-bytes' `length`, `min_length` and `max_length`); for an option that bounds the text, its code points, a lone surrogate one and each maximal subpart of ill-formed octets one, by the owner's ruling of 2026-12-15 | The port's own unit, which refuses a text beyond ASCII in one port and reads it in another; or code points, of which one costs up to four octets |
| The reads and writes a case is asked of | With no `options`, every read and write the port has for the format, the plain ones and a parser made with no option; with `options`, the parser made with them alone (ltr8-io/ltr8-io-standards#102). So a port's plain writes agree with its format of no option: ltr8-datetime's pilot found its Java's plain writes of a count of seconds past the default range writing it, where its format of no option refuses it, and those writes are to change (ltr8-io/ltr8-datetime#62) | Every case asked of the plain reads and writes too, which take no options |
| A refused set of options | A verdict alone, `{"options": true}` | A reason for each way options admit nothing, which ports name in their own idiom |
| A key held twice | Caught by the hub's checker; a reader is not asked to catch it | Every reader catches it, which a JSON parser that keeps the last key cannot |
| Reason names | The hub's names, upper case with `_`, as the Java module's enums spell them | Lower case with `-`, as option names are |
| Option names | Lower case with `_`, one key a parser's option, in an object beside the input | A format name per combination of options |
| A refusal with no position | `index` absent in a case; a port's refusal carries -1 where its index is an integer that cannot be absent, and an absent index otherwise, which a caller passes through unchanged (Indexes and lengths; ltr8-io/ltr8-io-standards#112) | `-1` in a case, which a port whose index is unsigned cannot give |
| Where a refusal's index counts from | The start of the text, and not the start of a range of it that is read or written; a write of a text is refused as its read, and a write of a value refused for a reason a read gives as the read of the text it would have made, with that read's index into that text; a writer's reason, which a case states with no index, carries one in a port's refusal only where the hub's README says what it names, into the value the write was given; the index a caller's refusal is handed counts from the start of the text it is handed with, so that where a write of a range hands it the range's text the index is into that text, while the library's own refusal, which carries the caller's whole text, counts from that text's start. The rule of 2026-12-30 (`project-model.md`, Where a refusal points; ltr8-io/ltr8-io-standards#112) | An index from the start of a range read, which a caller must add the range's start to; a caller's refusal handed the range's text with an index into the larger text, which points past or before what it is handed; or, of a write of a value, no index, which leaves a caller handed the text the write would have made no place in it |
| An octet string | Lower-case base16, the empty string for no octets | An array of integers, longer to read and to diff |
| A number beyond 2^53 - 1 | A string, in the form the hub states | A JSON number, which JavaScript's parser rounds |
| Where the shared code lives | Here, copied into each hub byte for byte and checked by `sync.py` | Each hub expects the sibling directory, which CI does not have; or pins a commit of a repository with no remote |
| A family resting on the library's own choice | Named `choice-…`, its row naming the document that makes the choice | Mixed into the families of the standard's answers |
| A case on which a port and the standard differ | Out of the suite, in `../disputed/`, until the owner rules | In the suite with the standard's answer, failing that port |
| A writer's refusal | A `value` case of the format, its reason or constraint held as a read's is, naming no index, though a port's refusal for a reason of a read carries one (A write's index); a port whose write carries no reason declares `write_reasons` (ltr8-io/ltr8-io-standards#102) | The verdict alone, the port's error its own, as version 2 has it; or a writing format of its own, so that each format's reason names an index or none |
| A writer's reason | A reason the README's table of the writer's reasons lists, and nothing else: a reason a write gives for a value no read of the format gives. A name is a read's reason and a writer's only where it is the same fault, and it then takes a row and marks its capability. ltr8-datetime's `MAGNITUDE` and `MONTHS_RANGE` are each a read's reason, of a text past the library's range, and a writer's, of a value past it that no read gives, the same fault: each takes a row, and its `value` cases mark its capability, as version 2's rows of them do. A read's reason that a write gives for a value some read gives, as `DIGIT` under a bound on a run of digits, takes no row and marks none. The manager's reading of points 3 and 9, for the owner to confirm (ltr8-io/ltr8-io-standards#102) | A writer's reason defined as one no read gives for that fault, which leaves a name a read and a write both give to each hub's guess, and the capability counts with it |
| The kind of a write's refusal | A writer's reason, a row of the README's `## The writer's reasons`, gives the port's refusal for a value it cannot write, whether a read has a reason of that name or not; a reason of a read that is no row of that table gives the read's kind, the syntax refusal or the limit refusal where the README lists it as a limit; a constraint gives the constraint refusal, or the limit refusal where it is listed as one. So a limit is a refusal of a read alone, and a write that meets what a read calls a limit states it as a writer's reason of the same name: ltr8-datetime's `MAGNITUDE` and `MONTHS_RANGE`, limits of a read, are given by a write as the Java gives them, its refusal for a value it cannot write. The manager's reading of point 3, for the owner to confirm (ltr8-io/ltr8-io-standards#102) | The read's kind for every reason of that name, which fails a port whose write gives its own refusal for a value it cannot write, as the Java's does for `MAGNITUDE` and `MONTHS_RANGE`; or a kind of its own for every write's refusal, which parts a write from the read whose text it would write |
| The options of a write | The read's: a `value` case may hold `options` in every hub, asked of the parser made with them, and `written` beside `accepted` is the write under the case's options; a port whose write takes none declares `write_options`, which a `value` holding an option outside the README's list of the writer's options marks. The list holds only options the README listed as a writer's at version 2, as point 9 says, and its form is fixed so that the checker holds `check.py` to it. The list's bounds and its form are the manager's reading of points 1 and 9, for the owner to confirm (ltr8-io/ltr8-io-standards#102) | Each hub declaring, format by format, which options its writer takes, as version 2 has it, though a format's write takes every option its read takes; or a list that may grow past version 2's, which point 9 does not give |
| The rule of a write | A write is bounded and judged as its read is; the one exception is a bound that judges the spelling, a length or a run of digits, which the text read keeps and the text written breaks, and the write is refused for it (ltr8-io/ltr8-io-standards#102) | A write not bounded by the format's length, which puts out a text its own read refuses |
| The order of a write's judgement | A writer's reason first, before the lengths and every option: a value the form cannot spell has no text to judge, and a value past the library's range is refused for it whatever its text's length. The Java judges it first in every case the pilot ran: `MAGNITUDE` under a `max_length` of 5 and a `min_length` of 30, `MONTHS_RANGE` under lengths and under `max`, `YEAR` under `min` and `max`, `FRACTION` under a length, `max_digits` and `max` (ltr8-io/ltr8-datetime#62). Then the read's, a length first: a write refuses as the read of the text it would write is refused. So the write again of a value read refused for a constraint refuses with that constraint, or for a length the case sets, which the text written breaks, and the reader compares no `count` for such a length. ltr8-datetime's `choice-length-limit.duration.first.3`, `choice-length-limit.period.first.3` and `epoch-seconds-length.first.5` are such: `PT00006S`, refused for `max` under a `min_length` of 8, is written `PT6S`, of 4 code points. The reading first took a length held by its default too, and was narrowed: every ltr8-datetime format has a default `max_length`, so a port that refused every such write for `max_length` would have passed them all. A case whose value, written again, breaks a length held by its default is no case of the suite (A value written again past a default length). The manager's reading of point 2, which governs, for the owner to confirm (ltr8-io/ltr8-io-standards#102) | The case's constraint alone, which a write that judges its text's length first cannot give, and which the Java's runner already does not ask; or a length held by its default too, which passes a port that refuses every such write for it; or a writer's reason in the read's order, by which a duration past the range, whose text has 26 code points, is refused for `max_length` |
| A write's index | A `value` case names none and the reader compares none, since a refused write states no text: this sets aside the index into the spelled text that point 5 mentions, as point 3 says a value names none, the manager's reading, for the owner to confirm (ltr8-io/ltr8-io-standards#102). A port's write refused for a reason of a read carries that read's index, into the text the write would have written, by the rule of 2026-12-30 (Where a refusal's index counts from; ltr8-io/ltr8-io-standards#112). A port's refusal for a writer's reason carries an index only where the hub's README says what it names, into the value the write was given, as ltr8-http's `QUOTED_CHARACTER` names the value's first character no quoted string can hold, and none otherwise (ltr8-io/ltr8-io-standards#115). Each port's own tests hold it | An index into the text the write would have written, stated in the case, which no case can state, since a refused write states no text; or a port's write that may carry an index or none, as the row said before, which a caller cannot rely on |
| A write of a text | Stated by a rule over the `input` cases, with no case of its own (ltr8-io/ltr8-io-standards#102) | Cases with a key of their own, each repeating an `input` case and its answer |
| A value refused for a constraint on the value read | Written again under all the case's options, and refused for the same constraint, or for a length by the order of a write, by a rule over the cases. The length is the manager's reading of point 2, for the owner to confirm (The order of a write's judgement) (ltr8-io/ltr8-io-standards#102) | A `value` case for each, about 2,000 restating the read cases |
| A write by parts | Each port's own, and no case states it (ltr8-io/ltr8-io-standards#102) | Cases in a shape of their own, though parts differ by port and host type as a read's value function does |
| A refusal's figures | `count` in a refusal for a length, of a read and of a write; every other figure by rule, from the option, its default or the list of limits (ltr8-io/ltr8-io-standards#102). Every library's own refusal for a length carries the count beside the bound. The owner's words, to the manager's recommendation "Carry it: every library's own length refusal should hold the count, alongside the bound it already holds": "yes.. agree." A port whose refusal does not carry it yet declares `count` | Every figure a key, `count` and `bound`, and a size's `bits` and `signed`, each restating what the case or the README holds |
| A refused write, and the many writes of a port | A refused write writes nothing, and every write and check of a case gives its one answer, as rules a reader holds (ltr8-io/ltr8-io-standards#102) | Each port's own tests, so that each language states them again |
| A port that cannot yet give part of an answer | A capability of an answer, `write_reasons` or `count`, which skips no case and leaves that part uncompared. A port may declare one whatever the suite marks, since rules ask refused writes and counts of cases that mark neither, and every README has a row of each, at 0 where no case marks it. A declaration whatever the suite marks, and the rows at 0, are the manager's reading of point 9, for the owner to confirm (ltr8-io/ltr8-io-standards#102) | A capability that skips the cases, which would skip every read case refused for a length; or one declared only where a case marks it, which a port of a suite with no refused `value` could never declare |
| What ltr8-number's move settles | A length of two units, a `max_length` that holds the text's code points and, of a read that makes a value of more digits than its text, the value's digits written out, as ltr8-number's of `integer` does: a refusal for it holds no count where the text is within the bound and the value written out broke it; a port's refusal there carries the absent figure of its language, and a reader holds that it is absent. The owner's words: "agree with no count when the value written out broke it". The rest follows from the rules already there: where the text breaks the bound, the refusal holds the text's code points; a write of a text refuses as the read does; a write's refusal of a value holds the count of the text it would have written; and a read whose text is within the bound is refused for a constraint on the value, so it is read again with the length at its default, or the figure this README gives the read again, and the write's refusal is taken with a count that breaks the case's bound. A run of digits out of bounds on a write is settled by what the ltr8-number hub found: the Java gives a syntax refusal, reason `CHARACTER`, a read's reason, and no index is compared; the manager's reading, for the owner to confirm. Whether the write again of a value refused for a constraint may refuse for a length held by its default is no longer open: no case of the suite asks it, and such a write is a `value` case of its own (A value written again past a default length). Each README with an option that bounds a run of digits lists it under `## The bounds of a run of digits`, with the reason it gives: the manager's reading of points 2 and 10, for the owner to confirm. The checker holds a length of two units as a length on the text, and its counts as the rule says (ltr8-io/ltr8-io-standards#102) | For a length of two units, the text's code points though below the bound, which no port's refusal gives; or the digits written out, which may pass 2^53 - 1; or one fault for each such format, which left no suite of ltr8-number able to pass |
| Where an older version is kept | In `conformance/versions/N/` here, while a hub is written to it; `sync.py` gives each hub the version its README states. This is how point 10's "synced to every hub only once the pilot hub is ready" is kept while version 3 is merged: no hub is synced to it until its README says so. The manager's reading, for the owner to confirm (ltr8-io/ltr8-io-standards#102) | Every hub moved at once by one sync, which raises each hub's version before its cases are written to it; or version 3 held unmerged until the pilot is ready |
| A rule a parser always holds | A constraint the README lists that no option sets | An option that is always on, with no parser built where it is off |
| A format that answers only whether | `accepted` is `true` or `false`, and no reason | `accepted` is `true` and a refusal names a reason, which a port answering a boolean cannot give |
| A port's allowed difference | A rule in the hub's README naming its entry in `docs/differences.md` | A disputed case for each, or a skipped case |
| A case a port cannot ask | Skipped by a capability the port declares it lacks, which the case's content marks; the hub's README lists its capabilities, and its `docs/differences.md` each port's declarations | A list of case ids each port skips; or no skip, the port failing the case |
| Reading octets | A capability a port may lack | Required of every port, so a port reading strings alone decodes the octets first, and cannot answer an `octets` case's index |
| A change a reader would misread | The format's version, raised; the hub's README states the version its cases are written to, and a reader refuses another | No version, so a reader written to the last format misreads a case silently |
| An option's default | Stated by the hub's README, and what a case that does not name the option is asked under | Every case names the option, so that none states what a plain read answers |
| A text refused for a constraint on the text | The constraint refusal, naming the option and no index; the hub's README says which constraints are on the text, and the judgement of a value is not asked of one | A syntax reason, which calls a text malformed that may be of the format; or a fourth kind of refusal, which changes every reader |
| The version that holds a default and a constraint on the text | 2: a reader of version 2 that knows neither of them reports a fault of each case refused for one, and misreads none | A version of its own, for which the reader of every port of the seven would refuse the whole suite until it was changed |
| A value written again past a default length | A hub writes no case refused for a constraint on the value read whose value, written again under all the case's options, has a text that breaks a length held by its default; where a format has such a value, the hub states that write as a `value` case of its own, refused for that length with its `count`. So a correct port, which refuses that write for the length, fails no case, and a wrong port that refuses every such write for `max_length` still fails each case whose text breaks no default. The hub's generator holds it; the checker cannot, since a refused read states no value. Found by the first port at version 3 (ltr8-io/ltr8-datetime-java#26). The manager's reading of point 2, for the owner to confirm (ltr8-io/ltr8-io-standards#102) | The case's constraint taken whatever the default, which fails a correct port; or a length held by its default taken too, which passes the wrong port |
| A writer's reason beside a text | A fault only where the reason is no reason of a read of the format: a name that is both, as ltr8-datetime's `MAGNITUDE` and `MONTHS_RANGE`, refuses a text as a read's reason. The words of the list of faults said "a writer's reason" alone, and are corrected to the rule of A writer's reason, which the checker already held (ltr8-io/ltr8-datetime-java#26) | The words as they were, which fault a read case refused for `MAGNITUDE` |
| A host type that holds less than the value | A write of such a type, as an instant, which holds no offset, is asked only of the values the type holds exactly, and gives each the case's one answer; a read into one is held to the part of `accepted` the type holds, and the hub's `docs/differences.md` states what is lost, as the owner's rule of a host type has it. Found by the first port at version 3 (ltr8-io/ltr8-datetime-java#26). The manager's reading of points 1 and 8, for the owner to confirm (ltr8-io/ltr8-io-standards#102) | Every write asked of every case, which no type that holds less than the value can answer |
| A reader's own tests | A port's reader proves each comparison it makes by a planted wrong answer of each kind, which it fails: the verdict, the reason, the index, the constraint, the kind, the count, the bound where the port's refusal carries one, the value read, the text written, the check of a write, and a refused write that appends to its sink. A duty of the port's own tests, not of the suite. The first port's runner had four comparisons that could be turned off with every case passing, and compared no bound (ltr8-io/ltr8-datetime-java#26). The Java readers of ltr8-bytes and ltr8-http assessed since could have a comparison turned off, or an entry point swapped for a sibling, with every test passing (ltr8-io/ltr8-bytes-java#25, ltr8-io/ltr8-http-java#30); the tests show the names, the entry points of each case, each entry point alone, a ranged entry point inside a larger text, a caller's refusal, the end a write answers (ltr8-io/ltr8-uuid-java#25), a sink's earlier text kept by an accepted write (ltr8-io/ltr8-bytes-java#25), every loop that advances by an answer of the library ending whatever it answers (ltr8-io/ltr8-http-java#30), and the README's sections checked inside the entry point every test uses. Names held both ways may be read from the source or the documentation's data where a language has no reflection. The manager's reading, for the owner to confirm (ltr8-io/ltr8-io-standards#102) | Each reader trusted to compare what it says it does, which a reader that compares nothing passes |
| A constraint judged of the text before its form | A length in the value's unit counted from the text's size, as ltr8-bytes' lengths in octets, is judged of the text before its form: the text is refused for it whether or not it is of the format, and a text not of the format gives no value, so no value is judged or written again (ltr8-io/ltr8-bytes#60). The manager's reading, for the owner to confirm (ltr8-io/ltr8-io-standards#102) | The value read first, by which 481 of ltr8-bytes' cases refused for a length would be refused as syntax |
| A value's own text | A port's writer of the text of a value the caller already holds, outside a format, as a value's string conversion, takes no format and no option, and is no write the suite asks: it is held to no length, and no `value` case asks it (ltr8-io/ltr8-jsonpointer#54). The manager's reading, for the owner to confirm (ltr8-io/ltr8-io-standards#102) | A write of the suite, which would hold a string conversion to a format's options it does not take |
| A format whose value holds its text as given | Written by the contract's write of a text over every `input` case: the README says so of the format, and not of each case, no case of it holds `written` or `value`, and its `check.py` gives the format neither `writes` nor `written`, as ltr8-internet's `mailbox`, `uri-reference`, `iri-reference` and `uri-template` and ltr8-unicode-identifier's `identifier` do. The manager's reading, for the owner to confirm (ltr8-io/ltr8-io-standards#102) | A `value` case of each, which restates an `input` case and its answer |
| A length left out of the read again | Where the constraint of a case refused for a constraint on the value is itself a length, the read again holds that length at its default, as for any option the case does not set, unless the README says it sets a figure of its own: ltr8-unicode-identifier's sets the format's greatest length, 2,048, which gives 44 of its 68 cases refused for a length a value where the default gives 26; a reader of either fails no case. The read again takes no ceiling, which a spelling out of bounds of `max_length` alone takes (A spelling out of bounds of `max_length`). The manager's reading, for the owner to confirm (ltr8-io/ltr8-io-standards#102) | The greatest length always, which a hub whose read again needs the default could not state |
| A write of a value that skips its judgement | The suite asks a write of a value only of values a read gives or a `value` case states (ltr8-io/ltr8-internet#83). A hub states, for each constraint of a format that writes a value, at least one `value` case refused for it, and the hub's checker holds it, naming the format and the constraint. The write again of a value refused for a constraint on the value reaches such a write too, and a write that skips a judgement only on a path no case reaches is the port's own tests' to hold. The eight hubs whose `main` is written to version 3, and the pull request ltr8-io/ltr8-http-structuredfields#12, already hold such a case for each, or write no value, as ltr8-unicode-units; ltr8-internet's four formats written as their text write no value, and the write of a text reaches them. ltr8-number's draft, ltr8-io/ltr8-number#97, is the one hub the checker faults: its `uint64` has no `value` case refused for `min`, which its write of a value judges. The manager's reading, for the owner to confirm (ltr8-io/ltr8-io-standards#102) | No duty, which left a write that skips a judgement to the cases a hub chose to write, though it cost the merged hubs no case |
| A constraint no write breaks | A hub lists, under `## The constraints no write breaks`, each constraint of a format that writes a value that no write of a value can break, with why. The duty of a `value` case refused for each constraint skips it, and a `value` case refused for one is a fault. ltr8-number's `refuse_overflow` of `binary64` and `binary32` is the first: a finite float's shortest text reads back to the same float, and an infinity is a special value, refused for the reason `INFINITY` or written under `allow_special_values`, so the constraint is judged of a text's rounding, in a read alone. The manager's reading, for the owner to confirm (ltr8-io/ltr8-io-standards#102) | A `value` case of each, which no write can be refused for; or a mark in `check.py` alone, which a reader of the README does not see |
| Which reads hold `written` | The README says, format by format, whether an accepted read holds `written`, and the hub's `check.py` gives the format the same. A format may write values, through `value` cases, while its reads hold none, as ltr8-number's `rational`: a port whose host type reduces a rational and one that keeps the terms as read write two texts for a read of `6/4`, so its write is asked through `value` cases alone. The owner's words: "For languages without Rational I don't think we should be requiring calculation." The manager's reading of what follows from them, for the owner to confirm (ltr8-io/ltr8-io-standards#102) | `written` beside every read of a format that writes, which would hold every port to one host's reduction |
| A bound of a text's exact value | A step that judges the text's exact value, where the value read is rounded, is a spelling out of bounds, which the README names under `## The bounds of a text's exact value`: in ltr8-number's `at-a-bound.binary64.rounded.85`, the text `1.99999999999999988897769753748434595763683319091796875` is a multiple of the case's step and is read, and the value's text `2` is not, so the write of the value read is refused for `multiple_of`. Such a bound has no default. The suite states the read of `written` under the case's options, refused for that bound, and a reader finds it by format, options and text among the cases refused for that bound, so that an accepted case is never its own partner, so that it computes no step and no case gains a key, which a reader of the third would not know. The manager's reading, for the owner to confirm (ltr8-io/ltr8-io-standards#102) | A reader that computes the step, which needs exact arithmetic of each; or a key naming the partner case |
| A spelling out of bounds of `max_length` | The parser that writes `written` holds `max_length` at the format's ceiling, eight times its default, whether the case sets the bound or holds it by its default, and not unset: unset, it holds the default, which `written` may break too. ltr8-number's `choice-length-limit.higher.11` reads a `complex` of 129 code points under a `max_length` of 129 and writes it in 130, and `.19` an `integer` of 129 in 153: the parser with `max_length` left out holds 128, and refuses both. Where `written` is longer than the ceiling, no parser reads it, and the reader asks the refused write alone: `.57`, `.65`, `choice-length-limit.decimal-value.95` and `choice-integer-size.integer.signed-3401.6` write 1,025 or 1,231 code points past a ceiling of 1,024. A bound but `max_length` keeps the rule it had: left out where the case sets it, and the refused write alone where it holds by its default. The ceiling is the spelling's alone: the read again of a value refused for a constraint, and its write again, take none. The manager's reading, for the owner to confirm (ltr8-io/ltr8-io-standards#102) | `max_length` left out, which holds its default and refuses a `written` past it; or the refused write alone, which asks no write of `written` at all |
| The read back of `written` | Wherever a reader asks a parser to write `written`, in the Accepted answer and in a spelling out of bounds, it asks the same parser to read `written`, and holds the value it reads to the value the case's read gave: the same value, as the rule of a write says, and not the same form. ltr8-number's `complex` states `accepted` as a form, a part not written absent and a magnitude as written, and writes both parts always: `choice-complex.strict.3` reads `4i` and writes `0+4i`, whose read is another form of the same two parts, which that README says a read back gives. A hub whose `accepted` is a form says what a read back of it gives. A `value` case is no part of this, since its write may round. The shared tool holds no read of a hub's, and judges none of this. The manager's reading, for the owner to confirm (ltr8-io/ltr8-io-standards#102) | The read back held to the form of `accepted`, which 409 of ltr8-number's 492 accepted `complex` cases that hold `written` break; or no read back asked, which leaves a `written` no parser reads unjudged |
| A `max_length` past its ceiling | Builds no parser: a case that sets one holds no `input`, `octets` or `value`, and is refused its options, and the hub's checker holds it. So no parser reads a text longer than the ceiling of a `max_length` on the text, and none writes one. Every hub's suite holds it already, by the rule of the length limits (`length-limits.md`). The manager's reading, for the owner to confirm (ltr8-io/ltr8-io-standards#102) | Left to each hub's own check of an option's value, which the shared checker does not see |
| The contract in a hub's README | Held by the hub's own `check.py`, by the digest of the version's contract that the shared code carries, and by `sync.py --check` here: an edit to it in a hub fails that hub's own check, in its CI. A marker is a whole line, once: a marker quoted within a line of prose is none, in the check and in `sync.py`. A hub whose contract is of an earlier amendment of the version fails the check, and its manager runs the sync. Found by the assessments of 2026-12-28 | `sync.py --check` alone, which runs only where a clone of every hub is beside it, and in no hub's CI |
| A section or a row given twice, and a table of no row | A fault of the hub's checker: a heading given twice, of each section of the README it reads; a row of a family, a capability, a limit or a ceiling given twice; and a table of no row, which is written as the section's sentence of none, or as no section. A table of no row is a fault in the table of ceilings and under `## The choices`, `## The limits`, `## The writer's reasons`, `## The writer's options`, `## The bounds of a run of digits`, `## The bounds of a text's exact value` and `## The constraints no write breaks`. The tables of families and of capabilities have no such fault of their own, since every file of the suite and both capabilities of an answer have a row there, and a table of none is a fault of a row missing. Found by the assessments of 2026-12-28 | The last one read, which hides a row from the checker that a reader may take |
| A writer's reason no case can state | Its row's last cell begins `no case:` and says why: a value no file of the suite can hold, as ltr8-http-structuredfields' Byte Sequence of more than 134,217,728 octets. No case states it, it marks no capability, no port declares it, and each port's own tests hold it. The mark is for a value a file cannot hold, not for a reason no case was written for. Point 3 is that a write's refusal is stated by the suite; this is the one case the suite cannot state. The manager's reading of point 3, for the owner to confirm (ltr8-io/ltr8-io-standards#102) | A case for each, which no file can hold; or the reason left out of the table, so that nothing names it |
| A reason no value of the suite's shape can reach | No writer's reason of the suite, and no row: a reason a port's write gives only for a host value that the README's shape cannot state, as ltr8-datetime's Java gives `OFFSET_SECONDS` for an offset with seconds, where the shape holds whole minutes, and `DAYS` for a period with days, where the value is its months (ltr8-io/ltr8-datetime#62). The hub's `docs/differences.md` names it, and the port's own tests hold it. A value the shape can state is no such value, however rare, and its reason takes a row and a case. The manager's reading of point 3, for the owner to confirm (ltr8-io/ltr8-io-standards#102) | A row marked `no case:`, which is for a value no file can hold and not for one the shape cannot state; or a wider shape, holding a value no other host may have |
| A value written, judged by the hub's own means | Where a hub's `check.py` gives a format a `write`, its own means of a write of a value under options, the shared checker holds every `value` case of the format to it, both ways: written or refused, for which reason or constraint, which text and which count. Without one it judges no write. The means is the hub's second, beside its generator, and the shared tool only compares. ltr8-datetime's pilot wrote a check of its own, which judged one direction and whose early exit hid the shared checker's faults (ltr8-io/ltr8-datetime#62). The manager's reading, for the owner to confirm (ltr8-io/ltr8-io-standards#102) | Each hub's own check of its values; or the shared checker judging writes itself, which needs every format's rules |
| A limit: a refusal no option moves | Listed in the hub's README under `## The limits`, and refused as any other: by its reason or its constraint, with no key of its own. A limit is a refusal of a read, and a writer's reason that is no read's is none: the manager's reading of point 3, for the owner to confirm (ltr8-io/ltr8-io-standards#102) | A refusal key of its own, which every reader of the seven would refuse the suite for until it was changed |
| A constraint's name | The option's name, which a port's refusal gives in its own casing | A name of the refusal's own, which each port chooses and a reader maps |
| An empty list | The set it holds: a list that admits admits nothing, and builds no parser; one that excludes excludes nothing | The option unset, which makes an empty list and no list one answer |
| A refusal whose index is into a text that the read made of the input, as by normalizing it | Superseded on 2026-12-15 by the owner's rule that a refusal holds nothing of the input: the index is into the caller's own text. The optional `value` of a refusal, which no hub's README declared, is no key of version 3: a refusal holding one is a fault. The manager's reading, for the owner to confirm (ltr8-io/ltr8-io-standards#102) | The index alone, with the reader left to normalize and so to judge the port by its own host; or an index into the input, where often there is no such place |
| A lone surrogate within a value | Any string anywhere in a case is an array of code points exactly when it holds one | Only an `input` or a `written` may hold one, so a value holding one cannot be stated |
| A choice the library makes within a family of the standard's answers | Listed in the hub's README under `## The choices`, with the ids that hold it, which the checker holds to the suite | Every such case moved into a `choice-` family, which splits a family by a clause |

<!-- common: begin -->
## The version

This is version 3 of the case format. The version is raised when a reader written to the last one
would misread a case. The hub's README states the version its cases are written to on a line of
its own, before this contract, reading exactly `The cases are written to version N of the case
format.`, and the hub's checker holds that line to the version it checks. A reader states the
versions it reads. It finds that line first, and a suite with no such line, or of a version it
does not read, is refused as a fault whose message names the version found and the versions the
reader reads; no case of it is judged.

## Discovery

The suite is every regular file in this directory whose name ends in `.json`, matched
case-sensitively, and nothing in its subdirectories. There is no manifest and no order: a reader
lists the directory, reads each such file, and runs every case in it. A file of another name, this
README among them, is no part of the suite. Each of these is a fault: an entry whose name ends in
`.json` that is not a regular file, a directory or a symbolic link among them; a suite of no file;
a suite whose files hold no case.

## A file

A file is ASCII alone: every byte is a printable ASCII character (0x20 to 0x7E) or a line feed
(0x0A), and there is no byte order mark. It is strict JSON (RFC 8259): no object holds a key
twice, no number is `NaN` or `Infinity`, and nothing follows the object but its final line feed.
`null` appears nowhere. A reader's JSON parser may keep the last of a repeated key, so a reader is
not asked to catch one: the hub's own checker does, and a port reads a pinned commit, or a checkout
the hub's checker has passed.

A file is one JSON object with exactly these keys:

- `family`: a string equal to the file's name without `.json`.
- `about`: a string, one sentence ending in `.`, saying what the family aims at.
- `cases`: an array of cases, possibly empty.

The layout of a file is fixed, so that a port's test may read a file, write it back as text of its
own, and compare the two. A file is these lines, each ended by a line feed:

- `{"family": F, "about": A, "cases": [`, where `F` and `A` are the two strings;
- each case, one a line, each line but the last ended by `,` before its line feed;
- `]}`.

Within a line, `, ` separates the members of an object or an array, `: ` follows a key, and there
is no other space outside a string. The keys of a case, and of a refusal, are in the order this
README lists them; the keys of every other object, `options` and each object within a value, are
in ascending order of their names, compared as ASCII. A number is an integer, written in decimal
digits with `-` before a negative one, no leading zero, no fraction and no exponent, and its
magnitude is at most 9007199254740991 (2^53 - 1): a quantity that can be larger is a string, in the
form the hub's README states. In a string, `"` and `\` are written `\"` and `\\`; backspace, form
feed, line feed, carriage return and tab `\b`, `\f`, `\n`, `\r` and `\t`; every other character
below U+0020 or above U+007E `\uXXXX`, in four lower-case hexadecimal digits, a supplementary
character as the two escapes of its UTF-16 surrogate pair; every other character, `/` among them,
as itself. This is what Python's `json.dumps` writes with `ensure_ascii=True` and its default
separators. A reader's JSON parser decodes every escape alike, and judging a case needs none of
this layout.

## A case

A case is a JSON object with these keys, in this order:

- `id`: a string `FAMILY.NAME`, where `FAMILY` is its file's family and `NAME` matches
  `[a-z0-9-]+(\.[a-z0-9-]+)*`. An id is unique in the whole suite and never reused for another
  case. A reader reports a failure by it.
- `format`: a string, the question asked: one of the formats this README's table lists. A format
  reads a text to a value, writes a value as text, or both.
- `options`: absent, or an object of the options the question is asked under, each named and valued
  as this README's table of options says for the format, for its read and its write alike. An
  option the object does not name is unset, and one this README gives a default then holds it.
  Which reads and writes the question is asked of follows from the object (Judging a case). An
  option whose value is a list is the set the list holds, never a way of saying the option is unset.
  A list this README says admits what it holds admits nothing when it is empty, so no parser is made
  with it and the case refuses the options; a list that excludes what it holds excludes nothing when
  it is empty, and the parser is made as the options are written.
- At most one of:
  - `input`: a text value (below), read by the format.
  - `octets`: a string of lower-case base16 digits, the octets read by a format this README says
    reads octets. It is used only where the octets are no UTF-8 of a text; a text's octets are
    stated as its `input`.
  - `value`: a value, in the shape this README gives the format, written by it under the case's
    `options`, or under none where it holds none.
- Then:
  - with `input` or `octets`, exactly one of `refused` and `accepted`, and `written` beside
    `accepted` exactly where this README says, of the format, that an accepted read holds it. A
    format may write values, through `value` cases, while its reads hold none, as where two hosts'
    types write two texts for one value read: one that reduces a rational and one that keeps its
    terms as read;
  - with `value`, exactly one of `refused` and `written`;
  - with none of the three, `refused`, holding `options`: the options build no parser.
- `refused`: an object with exactly one of these, in this order:
  - `reason`, a string, and `index`, an integer of zero or more. With `input` or `octets`, the
    reason is one of the format's reasons of a read in this README, and the port refuses the text
    with its syntax refusal, of that reason, at that index, and `index` is absent exactly where
    this README says the reason names no position. With `value`, the reason is a reason of a read
    of the format or one of its writer's reasons (Judging a case, A writer's reason), the port's
    write refuses the value for it, and `index` is absent: a value has no position, and the case
    states no text the write would have made. Where the reason is a read's, the port's refusal
    still carries its index into that text (Indexes and lengths), which the reader does not
    compare.
  - `constraint`, a string, the name of the option broken, as `options` names it, which the case
    sets or which has a default; or of a rule this README lists for the format: one its parser holds
    every value to, which no option sets. The port refuses with its constraint refusal, naming that
    option or rule, and no index. What breaks it is the value read, from a text of the format,
    unless this README says that the constraint is on the text, or that it is judged of the text
    before its form, as a length in the value's unit counted from the text's size: then the text is
    refused for it whether or not it is of the format, and a text not of the format gives no value.
    With `value`, the port's write refuses the value for it: the value breaks it, or the text the
    write would write breaks a length. A port names a constraint as it names the option or the rule,
    in its own casing: `max_length` is `MAX_LENGTH` or `maxLength`, and nothing else.
  - beside a `constraint` that bounds a length, `min_length`, `max_length` or `length`, and
    beside no other, `count`: an integer of zero or more, the count the bound was held to
    (Indexes and lengths). A read's refusal for a length of two units that the text is within
    holds none.
  - `options`, the value `true`: building a parser with the case's options is refused.
- `accepted`: the value read, in the shape this README gives the format. A format that answers
  only whether a text is of it reads no value: its `accepted` is `true` where the text is of it
  and `false` where it is not, and its `refused` is only ever the options.
- `written`: a text value, the text the format writes for the value under the case's options: the
  value read, for a case with `input` or `octets`, or `value`.

## Text values

A text value is a sequence of Unicode code points. Every string in a case is one: an `input`, a
`written`, and any string within a `value`, an `accepted` or an option. Each is written in one of
two ways:

- a JSON string, whose escapes the reader's JSON parser decodes. A string never holds a lone
  surrogate, escaped or not; a surrogate pair's escapes denote the one supplementary code point
  they encode.
- exactly when the text holds a lone surrogate (a code point from U+D800 to U+DFFF), a JSON array
  of its code points, each an integer from 0 to 1114111 (0x10FFFF). An array never holds a high
  surrogate directly followed by a low one.

"Exactly when" holds both ways: an array that holds no lone surrogate, the empty array among them,
is a fault where a text is, and so is a string that holds a lone surrogate. No shape a hub gives a
value holds an array of integers one of which is from 55296 to 57343 (U+D800 to U+DFFF) but as a
text, so a reader tells a text written as an array by its content. A port whose string type
cannot hold a lone surrogate declares that it lacks the capability `lone_surrogates` (below).

A text that holds a lone surrogate has no octets: no UTF-8 encodes it, and it is never read as
octets. An encoder that writes another character in its place, as JavaScript's `TextEncoder` writes
U+FFFD and Java's `String.getBytes` a question mark, gives the octets of another text, so a reader
that reads a case's `input` as its UTF-8 octets asks no such read of such an input.

## Indexes and lengths

An index counts the code points of the text read from its start, the first being 0, a
supplementary character counting as one; the end of the text is its length. Where the input is
`octets`, or a port reads a case's `input` as its UTF-8 octets, the index counts octets instead:
the octet index of the code-point index `i` is the length of the UTF-8 encoding of the text's
first `i` code points. A port whose own index counts another unit, UTF-16 units in Java and
JavaScript or octets in Go and Rust, converts it before comparing. The conversion is exact: an
index stands before a character or at the end, never inside one. A port's index that falls
outside the text, or inside a character, fails the case; the reader takes for no index only the
port's sign of none, below.

A refusal's index has one rule, in every port. It counts from the start of the text, and not from
the start of a range of it that is read or written: of a read and of a write of a text, the text is
the caller's own. A refusal whose reason names no place carries no index: a port gives -1 where its
index is an integer that cannot be absent, as in Java and Go, and an absent index otherwise, as
`undefined` and `None`. A caller passes it through unchanged and reads no character by it. A write
of a text is refused as the read of that text, with the read's index. A write of a value refused for
a reason a read gives is refused as the read of the text the write would have made: the same reason,
and the same index, into that text. A case states no index for a writer's reason; a port's refusal
for one carries an index only where the hub's README says what it names, into the value the write
was given and counted as every index is, and no index otherwise. The index a caller's refusal is
handed counts from the start of the text it is handed with: where a write of a range hands it the
range's text, the index is into that text, and the library's own refusal, which carries the caller's
whole text, counts from that text's start. A case states the index of a read and of a write of a
text; it states none of a write of a value, since it states no text the write would have made, and
the reader compares none there, so that a port's own tests hold it.

A length a format judges a text by, a whole number of quanta or a maximum, counts code points too,
unless this README says otherwise for the format. Most texts are ASCII, where every unit agrees. A
length an option states of the value counts the value's own unit, which this README names for the
option.

A length an option states of the text counts its code points too, in every port. A lone surrogate
counts one, and so does a surrogate pair. Where the input is `octets`, each well-formed character of
their UTF-8 counts one, and so does each maximal subpart of an ill-formed sequence (the Unicode
Standard, section 3.9), the one U+FFFD a decoder puts in its place: `E2 82` is one, and `ED A0 80`,
the octets of an encoded surrogate, three.

A refusal for a length holds its `count` in the unit of the length it bounds, but as the next
paragraph says of a length of two units. Of a read, it is the code points of the text read, counted
as above, or the value's own unit where this README says the option counts the value. Of a write, it
is the same count of the text the write would have written, or of the value where the option counts
the value. The bound the count was held to is no key of a case (Judging a case, A refusal's
figures).

A length this README says counts the text in one read and the value in another, as a `max_length`
that holds a text's code points and, of a read that makes a value of more digits than its text, the
value's digits written out, is a length of two units. A refusal for one holds its `count` where the
text itself breaks the bound: the text's code points. Where the text is within the bound and the
value written out broke it, the refusal holds no `count`: the case states none, a port's refusal
carries none, which is the absent figure of its language, and a reader holds that it is absent. A
write of a text refuses as the read does. A write's refusal of a value for such a length always
holds one: the code points of the text it would have written. For an accepted text, a text written
and a write, a length of two units is a length on the text. A read whose text breaks the bound is
refused for a constraint on the text, and is not read again. A read whose text is within the bound
is refused for a constraint on the value, which broke it: it is read again and written again
(Judging a case, Refused, with a constraint), the length left out holding its default, or the figure
this README gives the read again, and not its ceiling, and the write's refusal is taken by its
constraint and a count that breaks the case's bound, since the case states none.

## Judging a case

A case with no `options` is asked of every read and every write the port has for the format: its
plain ones, and those of a parser made with no option. A case with `options` is asked of the
parser made with them alone. A parser is what a port makes from options to read the format, and to
write it where the format writes; in a port that has formats, it is the format made from them. The
questions a port may answer for a format are these, and the hub's `docs/surface.md` gives each
port's name for each:

- a read that raises a refusal;
- a read that answers nothing where it refuses, an absent value;
- a read that answers whether the text is of the format;
- a read of octets;
- a read of a range of a larger text, where both a refusal's index and an accepted read's end
  count from the larger text's start;
- the making of a parser from options;
- the judgement of a value by the options, which answers the option or rule it breaks, or none;
- why and where a text is refused, answered without raising;
- a write of a value, of each host type the port writes for the format, into a text and, where the
  port writes octets, into octets;
- a write by parts;
- a write of a text, which writes the text as given;
- the check of a write, which answers whether a value, its parts or a text would be written.

In a language that raises nothing, as Go and Rust, the read that raises a refusal is the one that
returns it as an error. What this contract says of a refusal raised holds of one returned.

A reader asks a case through every one of these its port has. A port that lacks a question
declares nothing for it and skips no case: it may have no read of a range, no refusal answered
without raising, no write by parts, no write of a text, or no check of a write. A port that has
the question but cannot ask a case of it declares a capability (below): one whose write takes no
options declares `write_options`, and skips each `value` that holds an option this README's list
of the writer's options does not. The reader holds each answer to the case:

- **Refused, with a reason.** The raising read raises the port's syntax refusal for the format,
  whose reason is the case's and whose index is the case's, or has none where the case states none.
  The refusal answered without raising gives the same. Every other read refuses. A port that gives
  the format no raising read, only a boolean or an absent value, is held to the verdict alone.
- **Refused, with a constraint.** The raising read raises the port's constraint refusal, naming the
  case's option or rule and carrying the case's `count` where it holds one, and no count where the
  case holds none, of a length of two units, and the refusal answered without raising gives the
  same. Every other read refuses. The judgement of the value names the same too. To have the value,
  the reader reads the text again with the case's options, leaving out each that names a constraint
  on the value. One that names a constraint on the text stays, and so does one that says how a text
  is read. The reader then asks the judgement of that value by all the case's options, and writes
  that value through every write of the parser made with them all, and of no other: no bound is
  lifted for the write again, as a spelling out of bounds lifts one, and nothing it refuses is read
  back. Each write refuses as the rule of
  a write (below) says, in the read's order: the reader takes the case's constraint, with the case's
  `count` where it holds one, and of a length of two units the case holds no count for, with a count
  that breaks the case's bound, or a refusal for a length that the case sets, which the text the
  write would write breaks, and nothing else. For such a length it compares no `count`, since the
  case states no text written. A hub writes no case refused for a constraint on the value read whose
  value, written again under all the case's options, has a text that breaks a length held by its
  default, which the case does not set. Where a format has such a value, the hub states that write
  as a `value` case of its own, refused for that length with its `count`. The hub's checker cannot
  see such a case, since a refused read states no value: the hub's generator holds it. A length this
  README says counts the value is a constraint on the value as any other: its value is read again
  and written again, and the write's `count`, of the same value, is the case's. The reader asks
  neither where the constraint is on the text, as a length that counts the text is, since no value
  is judged and a write chooses its own spelling, nor where no read of the port gives the value, as
  where each holds the rule that is broken, or where the text, read without the constraint, is
  refused. Where a constraint left out is itself a length, its default holds in the read again, as
  for any option the case does not set, and not its ceiling; where this README says the read again
  sets it to a figure of its own, as the format's greatest length, the reader reads again so.
- **Refused, the options.** Making the parser with the case's options is refused. This is a
  verdict alone: a case never states why options admit nothing, and the names a port gives to why
  are its own, in its language's idiom.
- **Accepted.** Every read accepts, and the value read equals `accepted` as this README says for the
  format; the judgement of it by the case's options names nothing. Where the case holds `written`,
  every write of the parser the case is asked of, given the value read, writes exactly that text,
  but where the case is a spelling out of bounds (below). Wherever a reader asks a parser to write
  `written`, here and in a spelling out of bounds, it asks that same parser to read `written`, and
  holds the value it reads to the value the case's read gave, as the rule of a write says: the same
  value. The equality is of the values, as this README states them. Where `accepted` states a form
  and not only a value, as of a part not written or a magnitude as written, the read back is held to
  what this README says a read back of the form gives, and not to the form: a hub whose `accepted`
  is a form states that in its README. A `value` case is no part of this: its write may round. A
  format that answers whether answers `true` or `false` through every read, as `accepted` states.
- **A value.** The reader makes the port's value from `value`, as this README says, and writes it
  through every write of the parser the case is asked of: each writes exactly `written`, or each
  refuses as `refused` states. A refusal with a reason gives that reason; one with a constraint
  names it, with the case's `count` where it holds one. A write's refusal for a reason of a read
  names the index that read gives, into the text the write would have written (Indexes and
  lengths); a case names none, and the reader compares none.

**The rule of a write.** A write of a value appends a text that the same parser reads back as the
same value. It judges the value as that read would judge the text it would write, in the read's
order, a length first, once no writer's reason refuses it: it refuses where that read would refuse
the text, with the refusal the read would give, and it refuses a value the format cannot spell, for
a writer's reason (below). A writer's reason is judged first, before the lengths and every option: a
value the form cannot spell has no text to judge, and a value past the library's range is refused
for it whatever its text's length. So where a value read is refused for a `max`, and the text its
write would write is shorter than the case's `min_length`, the write is refused for `min_length`. A
write past a bound on a run of digits is refused for the reason `## The bounds of a run of digits`
gives, with the read's kind (The kind of a write's refusal), and no index is compared. Its one
exception is a spelling out of bounds. The cases state the rule, and the reader holds it by them and
by the questions below.

**The kind of a write's refusal.** A writer's reason, a row of `## The writer's reasons`, is given
with the port's refusal for a value it cannot write, whose name the hub's `docs/surface.md` gives,
whether a read has a reason of that name or not. A reason of a read that is no row of that table is
given with the port's syntax refusal, of that reason, or with its limit refusal where this README
lists the reason as a limit (A limit). A constraint is given with the port's constraint refusal,
naming it, or with its limit refusal where this README lists it as a limit. No index of a write's
refusal is compared. A write that refuses with another kind than this, or with another reason or
constraint, fails the case, and so does one that refuses where the case states `written`, or writes
where it states a refusal. A port that declares `write_reasons` is held to the verdict alone.

**A spelling out of bounds.** A case may hold a bound that judges a text's spelling, a length, a run
of digits or a text's exact value, by setting it or, but for a text's exact value, by its default,
which the text read keeps and `written` breaks: a duration read from `P1D` under a `max_length` of 3
is written `PT24H`. Then the write of the value read is refused for that bound. For a length, it is
refused with the constraint the bound is named for, and the code points of `written` as its `count`.
For a run of digits, it is refused with the reason this README gives the bound, and no index is
compared. For a text's exact value, it is refused with the constraint the bound is named for, and no
count, where the suite states it so (below). This README names each option of a format that bounds a
run of digits, and the reason a run out of bounds gives, under the heading
`## The bounds of a run of digits`, outside this contract, in a table of `Option`, `Of` and
`Reason`: the option in backquotes, the formats, each in backquotes, and the reason, a reason of a
read, in backquotes. The hub's checker holds the table and the bounds its `check.py` names to each
other. A hub whose formats bound no run of digits has no such section.

The parser that writes `written` is made with the case's options, each bound that `written` breaks
lifted: a `max_length` on the text, which the case sets or which holds by its default, to the
format's ceiling (A limit), since no parser of the format is made with more, and any other bound
that the case sets, a `min_length`, a `length`, a bound on a run of digits or of a text's exact
value, left out. It writes exactly `written`, and reads `written` back as the value read (Accepted).
Where `written` is longer than the ceiling, no parser can be made that reads it; where this README
states no ceiling for the case's options, as where each row of the format in the table of ceilings
names a `with` option the case does not set, the case has no figure to lift `max_length` to; and
where it breaks a bound but `max_length` that holds by its default, the case states no figure to
lift the default to: then the reader asks the refused write alone, and no parser is asked to write
`written` or to read it back. A length that this README says counts the value judges no spelling,
and is no part of this exception: the value read is the value written. The ceiling is this
exception's alone: the read again of a value refused for a constraint, and its write again, take
none (Refused, with a constraint).

A bound may judge a text's exact value where the value read is rounded, as a step does: a text that
is a multiple of the step may be read as a value whose own text is not. This README names each such
option of a format under the heading `## The bounds of a text's exact value`, outside this contract,
in a table of `Option` and `Of`: the option in backquotes, and the formats, each in backquotes. Such
a bound has no default. The hub's checker holds the table and the bounds its `check.py` names to
each other, and faults such a bound that has a default. For an accepted case that sets such a bound
and holds `written`, the parser made with the case's options but that one writes exactly `written`,
and reads it back as the value read (Accepted), and the write under the case's options follows the
rule of a write: it refuses as the read of `written` under those options refuses. The suite states
that read. Where the write is refused, it holds a case of the same format and options whose `input`
is that `written`, and whose `refused` is that bound alone. A reader looks for it by its format, its
options and its text among the cases refused for that bound: the accepted case itself, whose
`written` may be its `input`, is none, and nor is a case of another format or of other options.
Where there is one so refused, the reader expects the write of the value read refused for that
constraint, and compares no count; where there is none, the write writes `written`. A reader
computes no step. Where the hub gives its own `write`, the hub's checker holds that each accepted
case whose value it refuses for such a bound has that case.

**A write of a text.** For every case with `input`, a port that has a write of a text asks it of the
parser the case is asked of. Where the case is accepted, the write appends the input exactly as
given: not `accepted`, and not `written`. Where it is refused, the write refuses as the read does,
with the same reason and index, or the same constraint and `count`, and no count where the case
holds none. A case with `octets` asks no write of a text. A write of a range of a larger text counts
a refusal's index from the larger text's start, as a read of a range does; a caller's refusal handed
the range's text alone is handed the index into that text (Indexes and lengths). Which of this
README's formats a port's write of a text answers for is the hub's `docs/surface.md`'s to say. A
format whose value holds its text as given may be written by this write alone: where this README
says so of the format, and not of each case, no case of the format holds `written` or `value`, and a
port's write of its value is asked as the write of that text.

The suite asks a write of a value only of a value a read gives or a `value` case states. A hub
states, for each constraint of a format that writes a value, that a write of a value can break, at
least one `value` case refused for it, and the hub's checker holds it, so that a write that skips a
judgement of its format fails. The write again of a value refused for a constraint on the value
reaches such a write too. A write that skips a judgement only on a path that no case reaches passes
still, and a port's own tests hold it. This README lists each constraint of a format that writes a
value that no write of a value can break, and why, under the heading
`## The constraints no write breaks`, outside this contract, in a table of `Constraint`, `Of` and a
last cell that says why: the constraint in backquotes, and the formats, each in backquotes. No
`value` case is refused for one, and the hub's checker holds both. A README with none has no such
section.

**A write by parts.** Which parts a write takes, and in which types, is each port's own, as a
read's value function is, and no case states them. A port that has a write by parts asks it of
every case whose value its parts can be made from, a `value` or the value read, and holds it to the
case's answer. Parts that make no value, as a month of 13, are the port's own to refuse.

**One answer.** A refused write writes nothing: the text it appends to holds what it held before,
and a destination of octets the octets it held. Every write a port asks of a case gives the case's
one answer, through a host type, its parts, a destination of octets and the write of a text alike,
and the check of a write answers true exactly where the write succeeds.

**A host type that holds less than the value.** A write of a host type that holds less than the
value, as an instant holds no offset, is asked only of the values that type holds exactly, and of
each of those it gives the case's one answer. A value the type cannot hold exactly is no question of
that write: the reader asks it of the port's other writes. A read into such a type is held to the
part of `accepted` that the type holds. What the type loses, and how a caller keeps it, is in the
hub's `docs/differences.md`, as this README says for the format.

**A reader's own tests.** A port's reader proves each comparison it makes, by its own tests and
not by the suite. For each kind of answer it compares, a test gives it a planted answer of that
kind, wrong, in place of the port's, and the reader fails it: the verdict, the reason, the index,
the constraint, the kind of the refusal, the count, the bound where the port's refusal carries
one, the value read, the text written, the check of a write, and a refused write that appends to
its sink. A comparison that no planted answer fails compares nothing. The tests show, too:

- the name a reader records for each question is taken from the call it makes, and the names are
  held to the format's public surface both ways, by reflection, or where a language has none, by
  reading the source or the documentation's data in a test;
- each case is held to the set of entry points its shape must be asked through, and the suite to a
  tally of them;
- each entry point answering wrongly alone fails the reader;
- a ranged entry point is asked inside a larger text, with text on either side, and planted reading
  from the larger text's start and to its end, under each host type it is asked of;
- a caller's refusal, given where the port takes one, is proved to be the one that refuses;
- the end a write into octets answers is planted wrong, and fails the reader;
- a sink that holds text before an accepted write keeps it, and a write that clears it first fails
  the reader;
- every loop of the reader, and of the port's own tests, that advances by an answer of the library
  ends whatever the library answers, and a test plants each answer that would keep it going: a start
  before the last end, an end not past its start, and an end past the range. A fault of the library
  fails a case by name, and does not hang the run or exhaust its memory;
- the case a reader takes as the partner of a bound of a text's exact value is one refused for that
  bound: an accepted case whose `written` is its `input` is not taken for its own partner, and a
  case of another format or of other options is not taken;
- this README's sections are checked inside the entry point that every test uses.

**A writer's reason** is a reason this README lists under the heading `## The writer's reasons`, and
nothing else makes one. The hub lists there each reason a write gives for a value that no read of
the format gives: a year past 9999 where the form has four digits, a lone surrogate in a token. A
name is a writer's reason and a reason of a read only where it is the same fault in both, as a
magnitude past the library's range is, and it then takes a row, and a write gives it as a writer's
reason (The kind of a write's refusal). A reason of a read that a write gives for a value some read
gives, as a digit the case's options bound, takes none. The list is outside this contract and apart
from the reasons of a read, in a table of `Reason`, `Of` and `What is wrong`: the reason in
backquotes, then the formats it is of, each in backquotes. A hub whose formats have none says
`No format of this library has a writer's reason.` in its place. A case refused for a writer's
reason states no index (Indexes and lengths). Each that a case states is a capability of its own
name (Capabilities), and a reason of a read that is no writer's reason is none. The hub's checker
holds the table to the suite: each reason is a writer's reason of each format its row names, a
`value` of each is refused for it, but where its row says no case (below), and each writer's reason
of a format has a row. A reason a port's write gives only for a host value that no value of this
README's shape can state, as an offset with seconds where the shape holds minutes, is no writer's
reason of the suite and has no row: the hub's `docs/differences.md` names it, and the port's own
tests hold it. A value the shape can state is no
such value, however rare: its reason takes a row and a case.

A reason whose value no file of the suite can hold, as a value of more octets than a file is let be,
has a row whose last cell begins `no case:`, with the colon, and then says why. No case states it,
it marks no capability, and no port declares it; the hub's checker holds that no `value` is refused
for it. Each port's own tests hold it, as the hub's `docs/adding-a-port.md` says: the greatest value
written, the next refused for the reason, and the refusal holding nothing of the value. The checker
cannot tell a value no file can hold from a case no one has written. The mark is for the first
alone.

**A refusal's figures** are stated by rule, and only a length's count by a key. A length's bound is
the option the constraint names, as the case sets it or by the default this README states. A limit's
bound is the figure of this README's list of limits (A limit). A bound on the value is the option as
the case sets it, and so is a figure this README states of an option, as an integer's width. A
reader holds a port's count and its bound to these where the port's refusal carries them. Every
library's own refusal for a length carries its count beside its bound, so every port's refusal
carries the count, but a refusal for a length of two units that the value written out broke and the
text did not, which carries the absent figure; a port whose refusal does not carry it yet declares
`count` (Capabilities). The hub's checker holds a count to break its bound, and, where the length
counts the text, to be the code points of the case's text. Of a length of two units it holds a
read's refusal to hold the text's code points where the text breaks the bound and no count where the
text is within it, and a write's to hold a count that breaks the bound. It cannot count the value's
own unit, an identifier after its form or the octets an encoded text decodes to, nor the text a
refused write would have written, nor a run of digits. It cannot judge a `value` by a bound on the
value, set or by default. A hub's `check.py` may give a format its own means of a write, `write`,
and the checker then holds every `value` case of the format to it, both ways: whether it is written
or refused, the reason or the constraint, the text and the count. Without one, a `value` written
past a bound on the value, as a count of seconds past its default `max`, passes it. What else the
checker cannot see, the hub's own `check.py` holds where it can.

What a refusal carries, by this contract, is its reason and its index, or no index where the
reason names no place (Indexes and lengths); or its constraint, and a length's count. A port's own
refusal may also carry three things more that its format hands a caller's refusal beside the text
and its range: the format's form, a host's reason, and a UUID's variant and version bits. It may
carry nothing more of what a caller's refusal is handed, and no case states the three. A refusal
holds nothing of the input, in every port, and is safe to log. Its message states the reason, the
index, counted from the start of the text, and a length or a count. No message, field or cause holds
a character or an octet of the input, quoted or otherwise: no field returns the text, and no
refusal keeps a host's error as its cause. An argument the caller gave, a limit, an index or a code
point, is outside the rule, and so are the three. None of them is a character or an octet of the
input. A UUID's version is four bits of the value and its variant up to three: they are facts of
the value the constraint judged, and the rule against holding the input is of its characters and
octets. A caller that shows its text quotes it itself, with ltr8-unicode-units' quotation. The
words of a message are each port's own, and no case states them. Raising anything else, a refusal
of another type or reason, or any abnormal end, fails the case. A case passes when all of this
holds. Where this README allows a port another answer, a rule that names the port's entry in the
hub's `docs/differences.md` and allows that and nothing wider, a reader holds the port to the rule.

## Capabilities

A capability is a question some cases ask, or a part of an answer some cases state, that a port may
be unable to give. A case's content marks each capability it asks, and there are six kinds:

- `octets`: a case holding `octets`. Reading octets is optional for a port.
- `lone_surrogates`: a case holding a text written as an array of code points, anywhere.
- a writer's reason, named as the reason is: a `value` case refused for that reason, one of its
  format's writer's reasons, a reason of a read too or not. A port whose value cannot hold what the
  writer refuses for that reason lacks it. A `value` refused for a reason of a read that is no
  writer's reason marks none.
- `write_options`: a `value` case holding an option that this README's list of the writer's
  options does not hold for its format. The list is under the heading `## The writer's options`,
  outside this contract, in a table of `Option` and `Of`: the option in backquotes, then the
  formats whose every port's write takes it, each in backquotes. It holds only options this README
  listed as a writer's at version 2. A hub with none says
  `No option of this library is a writer's.` in its place. The hub's checker holds the list and
  the writer's options its `check.py` names to each other. A port whose write takes no options
  lacks `write_options`.
- a capability of the hub's own, which its README states in one sentence: what in a case's content
  marks it, and what a port lacks that cannot ask it.
- a capability of an answer: `write_reasons`, which a `value` case that is refused marks, and
  `count`, which a refusal holding `count` marks. A port lacks `write_reasons` whose write's
  refusal carries no reason or constraint as data, and `count` whose refusal for a length carries
  no count. A read's refusal for a length of two units that holds no count marks nothing.

The hub's README lists each capability a case of its suite marks, under the heading
`## The capabilities`, in a table of one row a capability: its name in backquotes, then the number
of cases it marks. The two capabilities of an answer have their rows in every README, at 0 where
no case marks one. A port declares each capability it lacks, and the hub's `docs/differences.md`
states each port's declarations. A reader is given its port's declarations. It skips exactly the
cases a declaration marks, and judges every other, but a capability of an answer skips no case: a
reader whose port declares `write_reasons` holds every refused write, of a case or asked by a rule
above, to the verdict alone, and one whose port declares `count` compares no count. A port may
declare a capability of an answer whatever the suite marks, since the rules above ask refused
writes and counts of cases that mark neither. A declaration of any other capability that marks no
case of the suite fails the reader, and so does a skip that no declaration marks. No other case is
skipped.

## A limit

A limit is a refusal that no option moves (`docs/limits.md` of ltr8-io-standards): its receiver
must store the value another way, or use another reader. The case format has no kind of refusal for
it.

- The hub's README lists its limits under `## The limits`, outside this contract. A table of
  `Refusal`, `Reads`, `What it holds` and `Bound` has a row for each: the reason or constraint in
  backquotes, and the formats it applies to. A hub with no limit says `No refusal of this library
  is a limit.` in its place. A second table, of `` `max_length` of ``, `Default` and `Ceiling`,
  gives the ceiling of each format that holds a `max_length`, eight times its default. A row's
  first cell names its formats, each in backquotes, and may go on with `with` and one or more
  options, each in backquotes, each an option of each of its formats: its default and its ceiling
  are then a case's only where the case sets each of those options, to other than `false`.
- A limit is a refusal of a read: its remedy is another reader. A writer's reason that is no
  reason of a read is no limit, and a row of one is a fault. A write refused for a limit's
  constraint, or for a limit's reason that is no writer's reason, gives the port's limit refusal,
  as its read does. A write that meets what a read calls a limit, where its name is a writer's
  reason of the format, gives it as a writer's reason (The kind of a write's refusal).
- A case refused for a limit states its refusal as any other: a `reason`, or a `constraint`.
- A reader maps the list onto its port's kind of refusal, and the cases need no other key. A
  limit's bound is the figure the list states. A refusal for a `max_length` at its ceiling holds
  its `count` as every refusal for a length does.
- A `max_length` past its ceiling builds no parser: a case that sets one holds no `input`, `octets`
  or `value`, and is refused its options. So no parser reads a text longer than the ceiling of a
  `max_length` on the text, and none writes one: a case states of such a text a refusal alone, of a
  read, of a write of a value, or of the write of the value read where its `written` is past the
  ceiling (Judging a case, A spelling out of bounds).
- The hub's checker holds the list to the suite: each reason or constraint is one of each format
  the row reads, and a text of each format is refused with it; each ceiling is eight times its
  default, and each option a row names after `with` is one of its formats; each format with a
  `max_length` has a row, whose default the hub's `check.py` names; and a case that sets a
  `max_length` past its ceiling holds no subject.

## Families

A family's name says the format it asks and what it aims at. A family whose answers rest on a
choice the library makes where its standard leaves one open, or on a place where the library
departs from its standard, is named `choice-…`, and its row in this README's table names the
document that makes the choice. Where such a choice is met within a family of the standard's
answers, this README lists it instead, under the heading `## The choices`, in a table of one row a
choice whose last cell names, each in backquotes, the ids of the cases that rest on it; the hub's
checker holds each id to the suite. A hub with no such choice has no such section. Every other
answer is the standard's.

A case on which a port and the standard, or the suite's own derivation, disagree is not in the
suite. It is in `../disputed/`, laid out as a family's file, each case holding after its other keys
a `dispute`: a string saying what each side answers and the clause of the standard. No reader reads
that directory; it waits for the owner's ruling, and then moves into the suite or out of the hub.

## When the suite and a reader disagree

A reader fails, as a fault of the suite and not as a case, on anything this README does not
describe:

- in the README: no line stating the version, or a version the reader does not read;
- in the directory: an entry whose name ends in `.json` that is not a regular file; no file; no
  case in any file;
- in a file: a byte that is neither printable ASCII nor a line feed, or a byte order mark; a breach
  of strict JSON, where the reader's parser can tell; `null`; a `family` that is not the file's
  name;
- a key this README does not name, in a file, a case or a refusal; a key it requires that is
  missing; a case holding two of `input`, `octets` and `value`, or two of `refused`, `accepted` and
  `written` where one is allowed;
- a value of the wrong kind: a number that is no integer, a string holding a lone surrogate, an
  array of code points holding none where a text is, an `octets` that is no lower-case base16;
- a format, an option, a reason or a constraint this README does not list for the format; a writer's
  reason that is no reason of a read of the format, beside `input` or `octets`;
- a `count` beside a refusal that is not for a length, or a refusal for a length without one, but
  a read's of a length of two units that the text is within, where a `count` is the fault;
- an id not of the form `FAMILY.NAME` of its file's family, or an id that appears twice.

A fault in a file fails the reader. Whether it goes on to judge that file's well-formed cases is
its own choice; it judges every other file.

## What a reader reports

A reader reports how many files it read, how many cases it ran, how many passed, how many it
skipped for each capability its port declares, each capability of an answer it declares, each
fault with its file, and, for each case that failed, its id and what differed: the expected and
the actual verdict, reason, index, constraint, count, value or text, and the entry point that
answered so, a write among them. It passes only when no case failed and the
suite held no fault.
<!-- common: end -->

## Planted faults

`ltr8cases.py plant` copies a hub's suite to another directory and plants faults in the copy, so
that both halves of the check can be shown to report them:

- `--kind answer` changes four cases' answers: an index moved by one, a value changed, a verdict
  turned to the refusal of a read, and a written text changed. Where the suite holds them, it
  changes three more: a length refusal's `count` moved by one, the text written for a `value` that
  holds `options`, and the reason a `value` is refused for, turned to another of its format's. A
  port's reader, pointed at the copy, must fail exactly the cases it changed, but a case its
  port's declarations skip, and a case changed in a part of an answer that a capability its port
  declares leaves uncompared.
- `--kind layout` breaches the layout in four files: keys out of order, a space after a comma, an
  id repeated, a byte beyond ASCII. The hub's `check.py --cases` on the copy must report each.
- `--kind write` plants faults in the parts version 3 adds, each where the suite holds what it
  needs: a length refusal's `count` dropped; a `count` set to the bound it names, which it then does
  not break; a text's `count` moved by one from its code points; a `count` beside a constraint that
  bounds no length; options of a length put beside a `value` that holds none, which `write_options`
  then marks once more than the README's table says; an accepted text's `max_length` set below its
  length; of a length of two units, a `count` put beside a read's refusal whose text is within the
  bound, and a `count` dropped from one that must hold it; the first row of the README's table of
  the writer's reasons dropped; and the first row of `## The constraints no write breaks`, whose
  constraint then has no `value` case. The hub's `check.py --cases` on the copy must report each.
  The third is reported where the length counts the text, which the hub's `check.py` says. It reads
  the hub's `SPEC` from the `check.py` beside the tool, and plants each fault only where that
  checker reports it: no text's count, and no accepted text's `max_length`, where the bound counts
  the value; and it drops no count from a refusal that holds none. Where the suite holds nothing a
  fault of it needs, it says so, and plants none.

It prints the ids or the files it changed.

## The tools

The shared tools have tests of their own, beside them in `conformance/tools/`, which `sync.py`
copies into no hub:

- `test_ltr8cases.py` builds a small hub of five formats: one whose lengths count the text, one
  whose lengths count the value, one whose default holds only with an option, one that answers
  whether, and one that only writes. Its right suite passes. It makes one wrong variant for each
  fault the checker can report, and the checker must report each. It runs each kind of `plant` on
  the hub: the checker must report each fault `--kind layout` and `--kind write` plant, and
  `--kind answer` must change exactly the cases it names. It gives the first format a `write` of its
  own: the right suite agrees with it, each way a case can part from it is a fault, and a hub that
  gives none is judged as before. It gives the first format a length of two units, with a case
  refused within the bound it sets and one within its default. In chosen tests it adds a constraint
  no write breaks, a format that writes values while its reads hold no `written`, and a format that
  rounds what it reads, with a step of the text's exact value and a `write` of its own. A `Format`
  given a field of version 2 must stop with the message of what the field became. Its README holds
  the contract above between the markers, and a test holds the digest the tool carries to it, so
  that a change to the contract that leaves the digest as it was fails here and not in a hub. Its
  wrong variants give each section the checker reads twice, a row of a family, a capability, a
  limit and a ceiling twice, each table of no row, a ceiling's row with an option of no format of
  it and with `with` and no option, a `max_length` past its ceiling beside a subject and in a
  disputed case, and the contract edited, without a marker, with the markers twice, a lone first
  marker after the last, and the markers in the wrong order; and its right variants a marker
  quoted within a line before the contract and after it.
- `test_sync.py` runs `sync.py` on copies of a small hub in a directory of its own: at the current
  version and at a version kept, moved from one to the other, and with its README's line broken in
  each way `sync.py` refuses, its markers among them: given twice, in the wrong order, and only
  quoted within a line. A marker quoted within a line beside the contract is kept, and the contract
  is written between the lines that are markers. `--check` must write nothing.

They need Python 3.11 and nothing else, and a checkout of this repository: `test_sync.py` reads
the contract and the versions kept around it. From `conformance/tools/` of the checkout,
`python3 -m unittest` runs them, and `ruff check` and `ruff format --check` lint them with the
settings beside them.

`spelt_options` and `length_ceilings` in `ltr8cases.py` state the rule of a spelling out of bounds
of a length: the options of the parser that writes an accepted case's `written`, a `max_length` it
breaks at the format's ceiling and another bound it breaks that the case sets left out, or none
where only the refused write is asked. No check of a hub calls `spelt_options`; it is there for a
port's reader to be held against, as the two below are.

A hub's `check.py` gives `main_check` the faults its own checks found, as `hub_faults`, so that the
last line it prints says no fault only where neither the hub's checks nor the shared check found
one, and the run exits 1 where either did. A hub that gives none has the line name the shared
check, whose verdict it is, so that it does not say no fault below the hub's own faults.

`rewrite_refusals` and `takes_rewrite` in `ltr8cases.py` state the rule of a value refused for a
constraint and written again: what a port's reader takes from that write. Of a length of two units,
a reader gives `takes_rewrite` the README's defaults, by `length_defaults`, to hold the write's
count to a bound the case does not set. Without them, or where no bound is found, it takes a count
of zero or more. No check of a hub calls them: the checker judges a write only through a hub's own
`write`, and only of a `value` case. They are there for a port's reader to be held against, and
`test_ltr8cases.py` holds them to the rule.

A hub's `write` answers every value of the format's shape, under every option a case may hold, and
returns: it does not raise or exit. The checker reports a write that raises or exits as a fault of
the case, and goes on. A generator that stops on what it does not expect is wrapped, and is not
given as `write` itself. The checker asks the `write` of no disputed case, and of no case it has
already found a fault in. It asks it, too, of the value read of each accepted case that sets a bound
of a text's exact value and holds `written`, whose value and options it finds no fault in, to find
the case that bound needs.

## The versions

| Version | What a reader of the version before misreads |
|---|---|
| 1 | The first |
| 2 | `accepted` of `false`; a text written as code points within a value, an accepted value or an option; an empty list that admits, refusing the options; a capability of the hub's own; the line stating the version |
| 3 | `options` beside a `value` in any hub, and `written` beside `accepted` under the case's options; a write's refusal held to its reason or constraint; a writer's reason, apart from a read's; `count` in a refusal for a length; `write_options` and the README's list of the writer's options, and the capabilities of an answer, `write_reasons` and `count`, with their rows at 0; the rule of a write, its order and the kind of its refusal, and a spelling out of bounds; the write of a text; a value refused for a constraint on the value, written again; a writer's reason no case can state; the bounds of a run of digits; a refused write that writes nothing, and one answer from every write and check; and no refusal holds `value` (ltr8-io/ltr8-io-standards#102) |

Version 3 was amended in place on 2026-12-27, by ltr8-io/ltr8-io-standards#105, before any hub's
`main` was written to it: a writer's reason judged first, a reason no value of the suite's shape can
reach, a hub's own `write`, the kind of a write past a bound on a run of digits, and a hub's
`check.py` changed when it moves. A hub's branch synced before it, as ltr8-datetime's
`feat/case-format-3`, is synced again.

It was amended in place again on 2026-12-27, by ltr8-io/ltr8-io-standards#106, after the first port
at version 3 (ltr8-io/ltr8-datetime-java#26), when ltr8-datetime's `main` was the only hub's written
to it: a writer's reason beside a text, a fault only where it is no reason of a read; a value
written again past a length held by its default; a host type that holds less than the value; a
reader's own tests; and the count in every library's own refusal for a length. ltr8-datetime is
synced again after it.

It was amended in place a third time on 2026-12-28, by ltr8-io/ltr8-io-standards#107, when eight
hubs' `main` were written to it and no port had released a reader of it: a length of two units and
its count; a constraint judged of the text before its form; a length left out of the read again; a
format whose value holds its text as given; a `value` case refused for each constraint of a format
that writes a value; and what a reader's own tests show. The hubs written to it are synced again
after it.

It was amended in place a fourth time on 2026-12-28, by ltr8-io/ltr8-io-standards#108, when all ten
hubs' `main` were written to it, after the floats and the rational of ltr8-number: a constraint no
write of a value breaks; which reads hold `written`; and a bound of a text's exact value. None
breaks a reader of the third on a hub's `main`: the first is the hub's checker's and its README's
alone; the second says what the tool already held, format by format; and no hub's `main` holds a
case of the third, which only ltr8-number's floats, not yet merged, hold. The hubs are synced again
after it.

It was amended in place a fifth time on 2026-12-29, by ltr8-io/ltr8-io-standards#110, when all ten
hubs' `main` were written to it: a spelling out of bounds of `max_length`, written at the format's
ceiling where the case sets the bound or holds it by its default, and asked only as the refused
write where `written` is past the ceiling or the README states no ceiling for the case's options; a
`max_length` past its ceiling, which builds no parser; and the read back of `written`, asked of the
parser that writes it and held to the same value, not to the form of `accepted`. In the shared code
alone, a hub's own check holds the contract between the markers, each a whole line, a section or a
row given twice and a table of no row are faults, a ceiling's row names options of its formats alone
and names one after each `with`, and `main_check` takes the hub's own faults. `sync.py` takes a
marker only as a whole line. No stated case of a hub's `main` changes its answer. A reader of the
fourth asks less of seven cases whose `max_length` holds by its default, five of ltr8-number and one
each of ltr8-http and ltr8-http-structuredfields, of which the reader now asks a write at the
ceiling too; and it could not pass six of ltr8-number whose case sets the bound, which the parser
with `max_length` left out, at its default, refuses. The hubs are synced again after it.

It was amended in place a sixth time on 2026-12-30, by ltr8-io/ltr8-io-standards#113, for the rule
of a refusal's index (ltr8-io/ltr8-io-standards#112), when all ten hubs' `main` were written to it.
Indexes and lengths states the rule once: an index counts from the start of the text, and not from
the start of a range read of it; a reason that names no place carries no index, -1 where a port's
index is an integer that cannot be absent and an absent index otherwise, which a caller passes
through unchanged; a write of a value refused for a reason a read gives carries that read's index,
into the text the write would have made; and the index a caller's refusal is handed counts from the
start of the text it is handed with, so that a write of a range that hands it the range's text hands
an index into that text, while the library's own refusal counts from the start of the caller's whole
text. A `value` case still names no index, and a reader still compares none of a write of a value,
so no stated case changes its answer and a reader of the fifth misreads none: what the amendment
asks more of a port its own tests hold. A constraint's casing is shown by `max_length`, since the
option it was shown by, `allow_idn`, is no longer one. The hubs are synced again after it.

The sixth amendment was corrected in place on 2026-12-30, by ltr8-io/ltr8-io-standards#115. It had
said that a writer's reason names no place, which is not true of every port's writer: ltr8-http's
README says a port's refusal for `QUOTED_CHARACTER` that names an index names the first character
of the value no quoted string can hold. Indexes and lengths now says that a case states no index
for a writer's reason, and that a port's refusal for one carries an index only where the hub's
README says what it names, into the value the write was given, and none otherwise. No case
changes, and no reader compares more. The hubs are synced again after it.

It was amended in place a seventh time on 2026-12-31, by ltr8-io/ltr8-io-standards#122, when all
ten hubs' `main` were written to it. Judging a case, in what a refusal carries, now lets a port's
own refusal carry three things more that its format hands a caller's refusal beside the text and
its range: the format's form, a host's reason, and a UUID's variant and version bits. It may carry
nothing more of what a caller's refusal is handed, and no case states the three. None of them is a
character or an octet of the input, and a UUID's version and variant are facts of the value the
constraint judged. No case changes, no tool behaves otherwise, and no port answers otherwise. The
ten hubs were synced again after it, on 2026-12-31.
