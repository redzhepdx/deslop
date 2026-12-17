# Catalog of AI tells

Read this when revising a document or when a script finding needs context.
Each entry names the tell, then gives a before/after pair. Mechanical tells
such as banned words, phrases, punctuation and formatting live in the
detector, `<skill>/scripts/deslop/rules.py`. The before-examples below may still contain them
as demonstration text.

Every entry has one of four layer tags in brackets. `[lexical]` covers word
and phrase choice, and `[structural]` covers rhetorical form, formatting and
document layout. `[grammatical]` covers clause construction such as
participial clauses, nominalizations and coordination. `[discourse]` covers
vagueness, redundancy, missing commitment and register. The tag names the
primary layer. Some entries touch two.

## Content

1. **Significance inflation.** [discourse] Puffing arbitrary facts up as historic.
   - Before: "The new booking calendar marks a pivotal moment for the clinic's front desk."
   - After: "The new booking calendar replaces the paper appointment book at the front desk."
2. **Trailing "-ing" significance clause.** [grammatical] A participial clause bolted onto a fact to assert meaning.
   - Before: "Recipe pages now load photos last, making it easier for readers on slow connections."
   - After: "Recipe pages now load photos last, so on a slow connection the ingredient list shows up first."
3. **Promotional tone.** [lexical] Travel-guide adjectives on technical subjects.
   - Before: "Crumbline offers a rich set of powerful ordering features."
   - After: "Crumbline takes cake orders by pickup time, size, and allergy note."
4. **Vague attribution.** [discourse] Sourcing a claim to nobody.
   - Before: "Industry reports suggest bike docks fail most often in the first hard frost."
   - After: name the actual source, or drop the claim.
5. **"Challenges and Future Outlook" formula.** [structural] Praise, then "despite these challenges", then vague optimism. Delete the frame and state the open problems plainly.
6. **Canned notability.** [discourse] Listing where something was "featured" or "profiled" instead of saying what it does.

## Language

7. **Copula avoidance.** [lexical] "serves as / stands as / functions as / represents / boasts / features / offers" where is/has works.
   - Before: "At the Saturday market, one tablet on the counter functions as both till and order board."
   - After: "At the Saturday market, the counter tablet is the till and the order board."
7b. **Work that "lands".** [lexical] A change, a migration, a PR, or a fix that "lands"
or "landed". Reserve the verb for things that physically land, like an
aircraft or a probe. When work arrives, say shipped, went out, is live, is
in place. This holds in Slack too, where "the migration landed" feels
natural. Slack is the register the tell hides in, so it gets no exception.
   - Before: "Crumbline's allergen filter landed on Tuesday after two rounds of review."
   - After: "Crumbline's allergen filter went live on Tuesday after two rounds of review."

7a. **Possessive "carry".** [lexical] A system, field, doc, or config "carries" an attribute where has/holds/stores/records is the plain verb. "Pantry carries the allergenCodes field", "the export carries the full menu", "each order carries empty notes". Literal transport ("the van does not carry chilled goods", "the page number is carried in the query string") is fine.
   - Before: "Every hold record carries a pickup-by date, and the branch desk prints it on the slip."
   - After: "Every hold record has a pickup-by date, which the branch desk prints on the slip."
7c. **In-house shorthand.** [discourse] In a paper, public docs, a README or anything else for readers who don't share the team's context, a term the team coined or picked up while doing the work reaches the page undefined: a nickname for a data format, a lab verb, a label copied from a dashboard. Insiders read past it and a newcomer stops. Say what the thing is, or define the term once where it first appears and keep that one name after. A back-reference to something the text never named ("that pass", "the second run") is the same gap. 27ab is the closing-list case. A PR description or a ticket follows this rule too, since a teammate from another area has to be able to read it. A short note to people who share the context, like a thread reply, is different: there an undefined internal name or a nod to shared context is one of the human artifacts in 27k, and it stays.
   - Before: "Late returns go through the sweep before the cart run."
   - After: "Late returns are checked against the hold list before the morning shift reshelves them."
   - Before: "Orders are batched into slots."
   - After: "Orders are batched into 15-minute pickup windows, called slots."
8. **Negative parallelism.** [structural] "Not just X, but Y", "not X, but Y", reflexive "X rather than Y".
   - Before: "This release is not only fixing the double bookings but also giving each dentist a calendar of their own."
   - After: "Each dentist now gets a calendar of their own, which ends the double bookings."
8a. **Appositive label.** [structural] Two noun phrases joined by a comma, with no verb between them, used as a title, heading, figure caption or section label: "One depot, six routes", "A real refund, one step at a time", "Two kitchens, one menu, one printer", "Checklists, not hunches". The tail form ("..., both shipping now", "..., each with its own X", "..., all at Y") is the same move. A verb earlier in the sentence doesn't redeem a tacked-on appositive.
   - Before: "One depot, six routes"
   - After: "Delivery routes from the north depot"
   - **Why it happens, so you can catch it in yourself.** The appositive dodges the verb. Naming a thing plainly is a falsifiable claim about what it *is*. A comma-joined pair implies a relationship without ever stating one, so it sounds like a claim and costs nothing. Two other pressures push the same way. Editorial headlines and talk titles use the form constantly, and they're dense in the training data and read as "designed". Once a comma follows a short noun phrase, the likeliest continuation is another noun phrase built the same way, even more so with a number in it. That's why the count form ("Three X, one Y") is the most common variant.
   - The fix is almost always to name the subject and stop. If the second half holds real information, give it a verb and make it a sentence. check_tells scans the count-led and trailing forms, plus headings that join two phrases with a comma. The verbless caption still needs a human eye.

8b. **Contrast scaffold, negated form.** [structural] "Isn't X, it's Y", "X; it doesn't Y", or a trailing ", not Y" tacked onto a claim that was already complete. The negated half says what something isn't before naming what it is. That drags the reader through a claim nobody needed to make.
   - Before: "For most parents the closure text isn't a courtesy, it's the only notice they get."
   - After: "For most parents the closure text is the only notice they get."
   - Cut the negated half and let the positive claim stand alone. If the negated half names a real misconception the reader is likely holding, keep it once, stated plainly, without the "it's Y" scaffold around it. check_tells scans the three written forms (`scaffold-isnt`, `scaffold-semicolon`, `trailing-not`). A negated heading needs a human eye.

8c. **Manufactured foil.** [structural] The claim arrives strapped to an alternative nobody raised: "X rather than Y", "as opposed to Y", "not so much X as Y", "it reads as X instead of Y". 8b covers the negated forms of the same move. This affirmative form slips past a reader who's watching for "not X, but Y". Generated prose reaches for a foil because a contrast gives a sentence its form for free. The foil is usually a straw one the writer invented on the spot.
   - Before: "Members of the farm co-op pick up a weekly box, as opposed to ordering item by item."
   - After: "Members of the farm co-op pick up a weekly box."
   - The test is whether Y was ever on the table. A foil earns its place when it names a real option someone weighed ("we emailed the reminders instead of buying an SMS plan"), a decision the document already rejected, or a misconception the reader is likely holding. Otherwise cut it and let the positive claim stand. Cutting is usually the whole fix, since the sentence rarely needs rewriting around the hole.

8e. **Second fact hitched on by a comma.** [grammatical] A sentence states one thing, then
   hitches a second fact on with a comma. The second fact can be an
   appositive ("...printed on the hold slip, the same slip the desk hands
   out"), a "which means" clause or a "much like" comparison. Each is a fact
   of its own and wants its own sentence. Chained, they read generated even
   when every clause is true.
   - Before: "Couriers open a locker by scanning its code with their phone, which means a flat battery stops the whole drop."
   - After: "Couriers open a locker by scanning its code with their phone. A flat battery stops the whole drop."
   - Keep the long/short variation the recipe asks for. When a sentence holds two facts, split that sentence and leave the others alone.
   - The same habit shows up as ", which has/is/includes", ", with the X and Y", ", while ..." and a past participle such as ", checked against". Each tacks a second fact onto the first. The detector catches the common forms as hitched-which, hitched-with, hitched-while and hitched-participle. Human technical prose uses ", which" and ", while" often enough that hitched-which and hitched-while fire only when together they pass 3.5 per 1000 words.
   - Before: "The three numbers the ticket asks for, checked against current code and data on 22 October, with the poster text and figure for Godeffroy."
   - After: "The ticket asks for three numbers. All three are current as of 22 October. The poster text and figure follow."
   - A test for your own drafts: if a sentence has two or more commas and they don't separate items in a list, it's carrying more than one fact. Split it.
8h. **Second clause joined by ", and", ", but", ", so", or by a bare "and".** [grammatical] Two facts in one sentence, joined by
a comma and a conjunction. It's the written form of the "X, Y" habit. Split them. ", so" counts too: a comma and "so" hitch a consequence on loosely. When the relation matters, name it with a subordinating word instead ("because", "until"), per SKILL.md item 10.
   - Before: "Returns go through the front desk, and the drop box is emptied only on Mondays."
   - After: "Returns go through the front desk. The drop box is emptied only on Mondays."
   - Before: "Each allotment plot has its own water meter and we read them on the last Sunday of the month."
   - After: "Each allotment plot has its own water meter. We read them on the last Sunday of the month."
   - Before: "A hard-compressed frame has lost detail, so a rising average warns that quality is slipping."
   - After: "A hard-compressed frame has lost detail. A rising average means quality is slipping."
   - An imperative hitched on with ", and" is the same habit: a thank-you or statement, then a request in the same sentence (comma-and-imperative).
   - Before: "Shout-out to the whole crew, and ping me with any questions!"
   - After: "Shout-out to the whole crew! Ping me with any questions."

8x. **"One X verbs Y" opener.** [structural] A sentence that opens with "One" and a noun, then a verb: "One command takes a capture to signed links", "One workflow handles every title". It's a pitch line. It sells how simple the thing is before saying what it does. Say who does what instead.
   - Before: "One form books the hall, the chairs and the urn."
   - After: "Members book the hall on the booking form. The chairs and the urn come with it."

8z. **"A X that Ys ..." opener.** [structural] A sentence whose subject is a generic thing defined by a relative clause: "A step that finds a bad cut stops the run before anyone sees it." The reader holds the clause while waiting for the verb, and the sentence reads like a rule stated by a model. Name the actor and give it the verb.
   - Before: "A stall that runs out of bags closes early."
   - After: "Stalls close early when they run out of bags."

8y. **Trailing descriptor fragment.** [grammatical] A clause or list item that ends with a comma and a short verbless phrase describing it: "Scripts run by hand, one step at a time", "A workflow in the repo, versioned and reviewed". The tail is a second fact without its own verb. Give it a verb and a sentence, or cut it.
   - Before: "Volunteers sorted the donations by hand, one box at a time."
   - After: "Volunteers sorted each donation box by hand."

8g. **Sing-song verb triple.** [structural] Three parallel verb phrases in one sentence,
   often with a rhythm to them: "weigh the next parcels, price the route,
   and reload before the van leaves". The reader hears the cadence before
   the content.
   - Before: "The forecast lets the bakery size each morning's bake, add staff ahead of a holiday rush, and hold back flour for the orders the weekend will depend on."
   - After: "The forecast says what's coming: how many loaves each day needs, which mornings will be busy, and which orders the weekend depends on. So the bakery can plan the bake, add a baker before a holiday, and keep flour back where it counts."
   - The fix is to say what the thing knows and what it does with it as plain statements. A list of three is fine when the list itself is the content, like three modes or three files. It's the tell when it's three verbs performing thoroughness.

8f. **Contrast as a habit.** [structural] Rules 8 and 8c cover single instances. This is
   the page-wide version. A document where ", not X", "rather than", "instead
   of" recur every few paragraphs reads generated however well each instance
   is justified. check_tells fires a summary above 1 per 400 words. The fix
   is the same as 8c. State the fact and keep the one or two foils where the
   other option was real.

8d. **Self-restatement.** [discourse] One sentence makes a claim and then paraphrases itself, joined by a dash, colon or comma. It reads like emphasis and works like padding, because the second half adds no fact the first half lacked.
   - Before: "The sign-up form asks for two fields, so a parent has almost nothing to type."
   - After: "The sign-up form asks for two fields."
   - Marked forms ("in other words", "put another way", "which is to say") are scanned by check_tells. The unmarked form is the common one and needs a human eye. Read the second clause and ask what fact it adds. If the answer is none, keep whichever half is more concrete and delete the other. This is 8b's aphoristic echo compressed into a single sentence.

14c. **Self-posed question with an instant answer.** [structural] "The upshot? Fewer refunds."
    Manufactured drama, mid-paragraph. State the answer as a sentence.
    - Before: "We moved the appointment reminder to the evening before. The catch? Half the patients mute their phones after nine."
    - After: "We moved the appointment reminder to the evening before, though half the patients mute their phones after nine."
14d. **False-suspense transition.** [structural] "Here's the thing", "Here's where it gets
    interesting", "But here's why that matters". Promises a revelation and
    delivers the next ordinary fact.
    - Before: "And here's where it gets interesting: nobody had ever renewed a permit online."
    - After: "Nobody had ever renewed a permit online."
14e. **Pedagogical hand-holding.** [structural] "Let's break this down", "Think of it as a
    very patient school secretary", "Now that we've covered X, let's turn to Y".
    Announcing an explanation instead of giving one.
    - Before: "Let's walk through how the timetable solver works. Think of it as a very patient school secretary."
    - After: "The timetable solver places the hardest lessons first, labs and double periods, then fills the free slots around them."
14f. **Scene-setting opener and the invented persona.** [structural] "In an era of", "Imagine
    a world where", "Meet Dev, a courier who spends his mornings hunting for
    free lockers". Stock people and stock eras standing in for the real case.
    - Before: "Meet Dev, a courier who spends his mornings hunting for free lockers."
    - After: "In September, couriers on the east route spent 25 minutes a morning finding free lockers."
14g. **Unquantified intensifier.** [discourse] "significantly improves", "dramatically
    reduces" with no number anywhere near it. Either give the number or drop
    the adverb. The adverb without evidence is the tell.
    - Before: "Keeping the pantry list in memory dramatically reduced page load times."
    - After: "Keeping the pantry list in memory brought the recipe page from 2.1s to 0.4s."
14h. **Fake-candid opener.** [structural] "Honestly?", "Let's be real", "To be honest with
    you". Performed candor. Humanizing prompts generate these, so they now
    read as generated.

23n. **Derivation in prose.** [discourse] Showing the arithmetic that produced a figure: "About 99 kilos of flour a morning: 600 loaves, 150 grams each, plus a tenth for trim and waste." Every step is correct and the reader has stopped reading. Working memory holds about four chunks, according to [Cowan 2001](https://philpapers.org/rec/COWTMN). A derivation spends all four before the sentence reaches its point.
   - Before: as above.
   - After: "The morning bake uses about 99 kilos of flour."
   - The result is the claim. The derivation belongs in a footnote, a table, or a figure the reader can choose to look at. Spelled-out numerals cost the same as digits, so "a tenth" counts against the sentence cap the same way 0.1 would. Where the derivation really is the point, give it its own display block outside the sentence.

## Structure and formatting

15. **Bold-label bullets.** [structural] "**Speed:** it's fast." Make it prose or a real heading. In reference and definition docs, a key naming a stable field (Scope, Purpose, Dependencies, Speed) is legitimate structure and stays. An editorial verb dressed as a key ("**Refactored:**", "**Enhanced:**", "**Optimized:**") is the tell, because it's a sentence wearing a label. The script flags both. Keep the reference keys and say so in the report.
16. **Bold in running prose.** [structural] "refunds this term come to **$3,150**". Let the sentence carry it. Bold is for headings and table totals.
17. **Inline-header lists.** [structural] Every bullet shaped "Header: explanation". Lumpy prose beats symmetric bullets.
18. **Heading case drift.** [structural] Pick one heading convention and keep it everywhere. If the first heading is in sentence case, the rest should be too. Mixed casing across a doc is the tell.
19. **Cliche headers.** [structural] "Overview", "Key takeaways", "What changed", "Next steps". Specific title or no header.
19a. **"How we X" headers.** [structural] "How we get there", "How we prove it", "How it works", "Getting started", "The road to GA". Cutesy narration standing in for a real section name. Name the content instead.
    - Before: "## How we prove it"
    - After: "## Testing and validation"
20. **Italic subtitle under the title.** [structural] "*Spring term - draft for staff review*". Fold it into the opening paragraph.
20a. **Tagline under the title.** [structural] A plain line under the H1, or a byline, that sells the document: "How we ship camera flow at 40% of today's size, and keep every number inside a stated accuracy". It joins two claims with "and", names a result before the reader has the context, and says nothing the first paragraph doesn't. The checker flags a one-line paragraph of six or more words with no final period right under an H1. A short plain label is fine ("A codec for the camera flow in our packages"). Better, no subtitle.
    - Before: "# OFC\n\nHow we ship camera flow at 40% of today's size, and keep every number inside a stated accuracy"
    - After: "# OFC, the Optical Flow Codec" and the first paragraph states the size.
20b. **Tricolon fragments and bold lead-ins in a list.** [structural] "**Smaller.** ... **Accurate.** ... **Easy to open.**" Three bold one-word labels, each over a sentence, read as a pitch. Write the three facts as ordinary sentences, in the order a reader needs them. The checker only sees this when the bold survives, so check Markdown, never text with the tags stripped.
20c. **Claim swapped for a claim.** [discourse] Cutting a sentence you can't support and putting another unsupported sentence in its place ("It is the biggest stream we ship."). Every sentence about the world traces to the source or a measurement. If nothing supports a replacement, leave the gap.
20d. **Generic contrast filler.** [discourse] "It is smooth in some places and sharp in others." A balanced pair that fits any image, any dataset, any process. Replace it with the measured fact it stands in for, or cut it.
21. **Repeated table column headers.** [structural] Re-explaining sourcing in every table ("Oven hours (March actual)"). Establish sourcing once in prose and use plain headers after.
22. **Backticks on non-code.** [structural] Table names, Slack channels, config keys styled as code. Backticks are for code, paths, and commands.
23. **Parenthetical data dumps.** [structural] "(3 vans, 11 routes, 90-minute delivery windows)". Weave it in or give it its own sentence. A comparison in parentheses ("(0.19 vs 0.21)") goes into the sentence too: "0.19, down from 0.21".
23a. **Parenthetical asides in bulk.** [structural] Beyond data dumps: if an aside is worth saying, make it part of the sentence. If not, delete it. More than a couple of parentheticals per page is a tell.
23b. **Number-stuffed prose.** [discourse] Beyond parentheses: figures sprayed through
    a paragraph until it reads like a bill of materials. Editorial practice
    gives usable caps. In a report, spec or results doc, up to three values
    belong in prose. A table takes four to twenty. Past twenty, use a
    chart. A memo, letter or postmortem keeps its figures in prose
    and uses a table only for a real comparison. At most three
    figures go in a sentence, and only when they form one comparison. A
    prose paragraph gets about twelve digits, counting dates. The cap is on
    running prose, so enumerated measurements in a list or table are exempt.
    - Before: "Over 14 market days this spring the stall sold 1,840 loaves, took back 212, gave 96 to the food bank and threw out 37, against 1,410 sold in 12 days last spring."
    - After: "Spring sales were up about a third on last year. Returns, donations and waste are in the table."
23c. **False precision, and hedged precision.** [discourse] "About 3,418" is a
    contradiction. It's either about 3,400 or it is 3,418. A derived number
    gets no more significant figures than its least precise input, so an
    estimate built from estimates rounds to two. Decimals on a percentage
    need a denominator over 100. Under about 50, give the fraction ("5 of
    12") and skip the percentage.
    - Before: "Each ride drains about 3.47% of a battery, so the fleet needs an estimated 1,283 swaps a week."
    - After: "A ride uses about 3.5% of a battery. At that rate the fleet needs roughly 1,300 swaps a week. The working is in the appendix."
23d. **Restating table values in prose.** [discourse] Let the table hold the values
    while the prose names the takeaway. If the prose walks every cell,
    delete the table or delete the prose.
    - Before: "Holds wait 4.2 days at Eastgate and 11.6 days at Millbrook, and the other five branches fall between 5.1 and 7.3 days."
    - After: "Millbrook's holds wait nearly three times as long as Eastgate's. The table has every branch."
23e. **When the inline number is right.** [discourse] This is the counter-rule.
    Stripping specificity is the bigger risk, because it makes writing
    worse. Keep the exact figure in prose when the document rests on it
    (the SLO, the limit that was hit, the headline result), when someone
    will act on or reproduce it (config values, thresholds, versions,
    timestamps, money on an invoice), when the margin is the point ("312 of
    the 320 lockers"), or when precision itself is the message. Every claim
    of change gets exactly one number. Zero is as much a defect as five.

23f. **Facts interlaced through a story.** [discourse] A ticket or status
    writeup where every clause carries an ID, a version, a config key, a
    count or a link. Each fact is right, but the reader can't find the
    story under them. Tell the story in plain prose and move the specifics
    to a list at the end. Every fact survives the move.
    - Before: "Since v4.12.1 the `reminder_send` job (BK-2291) double-sends to about 140 of 2,300 members on the `nightly-eu` cron, per the 3 Oct logs at https://logs.example.com/q/88, and BK-2240 already touched `send_window_min`."
    - After: "Some members get the same class reminder twice. It started with the last release and only affects the nightly European run.

      Details:
      - Version: v4.12.1
      - Job: `reminder_send` on the `nightly-eu` cron
      - Affected: about 140 of 2,300 members
      - Logs (3 Oct): https://logs.example.com/q/88
      - Related: [BK-2291](https://tracker.example.com/browse/BK-2291), [BK-2240](https://tracker.example.com/browse/BK-2240) (changed `send_window_min`)"
23g. **Ticket links shown as URLs.** [structural] "Fixed in https://tracker.example.com/browse/BK-2291." A ticket reads as its id. Put the URL in the link target so only the id shows: "Fixed in [BK-2291](https://tracker.example.com/browse/BK-2291)." The same goes for GitHub issues and pull requests.

23h. **PR as a war story.** [discourse] "We first sorted stalls by signup time, which broke on ties; after the review we switched to the vendor list and then found the page cached old draws." A reviewer needs where the change stands: "Assigns stalls from the office's vendor list and clears the page cache after each draw." The commits hold the path.

23i. **Fact-filled PR.** [discourse] A description with per-week tables, every stall count from every trial draw and the timing of each run. Keep the figure a reviewer acts on: "All tests pass; three trial draws on last month's list matched the office's assignments." Link the rest.

23j. **Untracked open items.** [discourse] A "Still open" list of work with no ticket behind it. Fix each item in the PR, drop the process steps, and file the real follow-ups: "Wednesday draws: [MKT-88](https://tracker.example.com/browse/MKT-88)." A limitation of the code stays as one line.
23k. **Example piles.** [discourse] "A stall can sell produce, such as apples, pears, plums or quinces." One example lands. Three or four is a list the reader skims past. Give one, or none when the term is plain.
    - Before: "Vendors bring fixtures such as tables, awnings, crates and chalkboards."
    - After: "Vendors bring their own fixtures, down to the awning."
23l. **Identifiers in explanatory prose.** [structural] Enum values, record ids, field names and file names quoted into a sentence that's explaining something. The reader has to decode each one. Name the thing by what it does. Keep an identifier only when the reader has to type or search for it, and then once.
    - Before: "Each stall is a `StallSlot` row in `stalls.db`, with `kind=2` for food and `kind=3` for crafts."
    - After: "Each stall is a row in the market database, with a flag for food or crafts."
23m. **Paths and URLs as link text.** [structural] "The layout is in `docs/stall-map.md`", or a bare URL in a sentence. Name the target and hide the address in the link: "The [stall map](https://market.example.com/stall-map) has the layout." This is 23g for every link, not just tickets.
24. **Tilde approximations.** [lexical] "~30%" in prose. "About" or the plain number, and sparingly.
24a. **Dates and statuses baked into sentences.** [structural] Parenthetical dates and status tags sprinkled through prose read like a changelog bot and go stale the moment the ticket moves. They're especially common in ticket descriptions and status writeups. State the fact and link the ticket for its live status. Keep a date only when the date itself is the point.
    - Before: "The lane-closure form was rebuilt under PERMIT-77 [DONE] and the fee refund work (in progress) should wrap up by 2026-11-30."
    - After: "PERMIT-77 rebuilt the lane-closure form. The fee refund work is tracked in PERMIT-81."
25. **Small "Key Statistics" tables** [structural] that should be a sentence.
26. **"X is what does Y" reveal.** [structural] "The evening prep shift is what closes that gap." Just say what it does.
27. **Symmetric bullet lists.** [structural] Every item the same length and structure. Real lists are lumpy.

27a. **Setup-payoff sentence pair.** [structural] A short framing sentence whose only job is to introduce the next sentence: "The ordering matters. Lab periods are placed first...", "Two things matter here. First...", "The reasoning is simple. X because Y." The frame adds no fact. It stalls the reader for a beat of anticipation. Fold the framing word into the content sentence, or cut it. Once per document is a rhetorical choice. A habit of it is generated cadence.
   - Before: "The fix was small. Returned books with a hold on them now go straight to the holds shelf instead of the sorting cart."
   - After: "Returned books with a hold on them now go straight to the holds shelf instead of the sorting cart."

27b. **Workhorse metaphor overuse.** [lexical] One term drafted for every instance of a concept: every checkpoint is a "gate", every API a "surface", every dependency "rides" something. Each use is fine alone. The density is the tell. Keep the term where it's established vocabulary (GA gate), and name the concrete thing elsewhere (exit condition, prerequisite, check).
   - Before: "Three gates recur. The tasting gate is... The allergen-label gate is..."
   - After: "Three checks recur. The tasting panel is... Allergen labels match the recipe card for N batches in a row..."

27d. **Clipped-declaration paragraph openers.** [structural] Every paragraph opens with a short assertive declaration, then the elaboration: "Late orders get a phone call. When a cake..." / "Holidays are handled. A closed day..." One is fine. A section of them reads generated. Open with a full sentence that says the actual thing.
   - Before: "Late orders get a phone call. When a cake order comes in less than 48 hours before pickup, someone rings the customer to confirm."
   - After: "Someone rings the customer to confirm any cake order placed less than 48 hours before pickup."

27c. **Authorless spec voice.** [discourse] Specifications and design docs written with no author present: every choice appears as passive fact ("X was chosen", "the design has Y") and "I"/"we" never occur. Real specs have authors who decided things: "we chose SQLite", "I rejected a shared spreadsheet because", "we'll check this during the pilot week". Use first person for decisions, opinions, and commitments. Keep plain declaratives for how the system behaves. A common disguise is a decision given an intransitive verb, so the thing seems to act on its own: "the cell stays out of the statistics", "these timings stay out of the headline", "the option falls away". Someone left them out. Say who: "I didn't include these timings in the headline"
   - Before: "The timetable is generated nightly. Manual overrides are not supported in the first release."
   - After: "We generate the timetable nightly. I left manual overrides out of the first release because no teacher in the pilot asked for them."

27e. **Parallel label openers with a contrast label.** [structural] A run of paragraphs or bullets that all open `Label: list, of, items`, where one label is a stiff contrast pair like "Estimated rather than measured", "Known vs unknown", "Measured, not projected". The symmetry is the tell. The contrast label is the worst part, because no one says it aloud. Thread the items into prose that says where each number came from, or keep one label and drop the rest.
   - Before: "Known: 14 routes, 38 couriers. Unknown: holiday volume, locker faults. Assumed, not timed: the 6-minute handoff."
   - After: "We know the network runs 14 routes with 38 couriers. Nobody has timed the 6-minute handoff yet, and holiday volume and locker faults are open questions."

27f. **Even section weight.** [structural] Every section the same size, every topic
covered to the same depth. A person writes long about the part that was
hard and skips what didn't need saying, so you can find the real problem by
looking at which section got the most room. Uniform coverage is what an
outline looks like once someone has filled it in.

27g. **Template skeleton.** [structural] Two documents on unrelated topics with the same
section sequence. Models reuse discourse structure across topics, and people
don't. Read your headings alone. If they'd fit any other document of the
same genre, the skeleton is generated even when every sentence has been
rewritten. This tell survives word-level editing. That's why structure gets
fixed before sentences.

27h. **Everything resolves.** [discourse] The document opens with a thesis, supports it,
and closes with everything settled. Real technical documents leave threads
open: an unanswered question, a decision deferred, a number nobody has
measured yet. Say what's still unknown and stop there.

27i. **Parallel heading shapes.** [structural] Headings that are all the same grammatical
form, often "X and Y" pairs. Human headings are lumpy: a noun phrase, then
a question, then a two-word label.

27j. **Thematic breaks as section glue.** [structural] A `---` rule between every section.
A chat-rendering habit exported into documents. Headings already separate
sections.

27k. **Missing human artifacts.** [discourse] Things models don't produce and people do:
a TODO left in place, an internal name used without introduction, a
reference to shared context ("since the incident last month"), a dependency
quirk noted in passing, an estimate that is round because nobody measured
it. Don't manufacture these, but don't sand them out of a draft either.
An undefined internal name is fine in a short note to people who share the
context, like a thread reply. Anywhere else, a PR description or a ticket
included, it gets defined, as 7c says.

27l. **Counted structure.** [structural] A sentence announces a tally ("Late
returns hurt the branch in three ways") and later sentences walk it with
ordinals ("The third cost is..."). It's slide-deck scaffolding in a
paragraph. Name the items and let the reader count. No regex catches it
cleanly: "ran it three times. The third run" and "the fourth quarter" are
ordinary prose with the same shape. It stays a judgment call.
   - Before: "Late returns hurt the branch in three ways. They block holds. They tie up the desk. The third cost is the fines nobody pays."
   - After: "Late returns block holds and tie up the desk. Nobody pays the fines on them."

27m. **A reason on every fact.** [discourse] Each statement arrives with its
justification attached: "because", "so that", "which matters when". One
reason, where a reader would ask why, is good writing. A reason on every
fact reads as a document defending itself to a grader. People state most
facts flat and explain the one or two a reader would question or be
tempted to change.
   - Before: "Orders close at 2 p.m. so the bakers can plan the evening bake. Pickup runs until 6 because the shop shuts at 6:30. We text a reminder at noon, since most missed pickups are people who forgot."
   - After: "Orders close at 2 p.m. and can be picked up until 6. The shop shuts at 6:30. We text a reminder at noon because most missed pickups are people who forgot."
   - The other facts stay. The reasons for the cutoff and the pickup time go because no reader would ask for them. Keep a reason a reader would ask for.

27n. **Planted loose ends and planted honesty.** [discourse] Admissions,
asides and open threads placed to look authored: "one route still puzzles
me a little", "I'll own that mistake", "I still can't account for the
third Tuesday". Each is plausible alone. When there's one per section and
every one is harmless or already resolved, they read as staged. A writer
told which tells to avoid tends to add this texture on purpose. 27k still holds: keep
the real loose ends the source has. Never add one. An admission
belongs only if a reader would act differently because of it. Then it
states the fact.
   - Before: "The vans mostly turn up when they should. I'll admit the Thursday route still puzzles me a little, but it hasn't caused any real problems."
   - After: "The vans mostly turn up when they should."
   - The Thursday aside goes because it settles itself in the same breath. No reader would act on it. The hedge stays because it's a claim about the vans.

27o. **Every anomaly explained.** [discourse] Each odd number gets a tidy
cause, often credited to a different helpful colleague: "the March dip was
the roadworks, as the front desk pointed out, and the caretaker traced
August to the door counter". Real data has bumps nobody explained. Real documents say so
or leave them out. When every outlier resolves, the document reads as
written backward from the answers. Explain the anomalies a reader will ask
about, give a cause only where someone found one, and name a person only
when the reader might need to ask them.
   - Before: "Visits dropped in March because of the roadworks, as Irene at the front desk pointed out. The June spike was the summer reading launch, and the caretaker traced the August dip to the broken door counter."
   - After: "Visits dropped in March because of the roadworks. The June spike was the summer reading launch. The August dip came from the broken door counter."
   - The causes stay because someone found them. The names go because the reader has no reason to ask Irene or the caretaker.

27p. **Stories that resolve on cue.** [discourse] 27h at the scale of an
anecdote. An incident or example comes in three tidy beats (problem,
insight, fix). The fix works at once. A lesson closes it. Real
incidents have dead ends, partial fixes and causes that are only ever
probable. Tell it the way it went. Include the part that didn't
work.
   - Before: "Last spring the hold shelf overflowed every Monday. Then we noticed weekend returns were being shelved first. We swapped the order, and the overflow stopped overnight."
   - After: "The hold shelf overflowed every Monday last spring, when weekend returns were being shelved first. Swapping the order stopped it overnight."
   - When the source has no dead end, the fix doesn't add one. It drops the narrated beats ("Then we noticed") and tells the story flat.

27q. **Punchline closers.** [structural] A paragraph of explanation ends on
a short line that turns it into a moral: "New van, old habits." "Speed
isn't service." "If it's close, we hold it back." It's a
columnist's kicker. End on the last fact, or on what was decided. A short
closing sentence alone isn't the tell, since people end paragraphs on
short sentences all the time. The tell is a line that generalizes and
adds no fact the paragraph didn't already give. That's why it isn't scanned.
   - Before: "We tried same-day delivery for a month. Half the orders came in after the van had left, and drivers spent the afternoon on single drops. Speed isn't the same as service."
   - After: "We tried same-day delivery for a month. Half the orders came in after the van had left. Drivers spent the afternoon on single drops."

27r. **Literary similes in technical prose.** [lexical] "The rota is a
contract the way a handshake is one", "the queue fills like a bath with
the plug in". A crafted image in a spec makes the reader translate it
back. When technical writers reach for a figure of speech, it's a worn one
("bottleneck") used as a term. State the property the simile points at.
   - Before: "The waitlist works like a coat check: you hand over your name and trust that someone will call it."
   - After: "You give your name to the waitlist and wait for someone to call it."

27s. **Numbers that cross-check perfectly.** [discourse] Every figure agrees
with every other. Parts sum exactly to the total and every percentage
matches its count to the decimal. The before and after differ by a round
amount. Real figures come from different sources and dates and often don't
quite reconcile. The writer says why. Keep a real mismatch and its reason.
Never adjust a figure to make a sum close. Never invent one.
   - Before: "Of 1,200 members, 720 (60%) booked online, 360 (30%) by phone and 120 (10%) at the desk."
   - The After shows what figures from separate logs look like in a different source. It isn't a rewrite of the Before, whose figures stay as they are if they're real.
   - After: "The booking system logged 1,140 online bookings last term. The phone log shows 410 calls. Because some of those calls changed an existing booking, the two figures don't add up to one total."

27t. **Every slot filled.** [structural] A template where every field holds
something. Every risk has a mitigation, every goal a metric and every open
question an owner and a date. Real filled-in templates have an empty
section, a "TBD", an "n/a" and one section that runs long. When the
source has nothing for a slot, mark it TBD or cut the section. Don't fill
it to make the form look finished. This is 27f and 27g at the level of
fields.
   - Before: "Risks: vendor delay (mitigation: second supplier). Staff turnover (mitigation: cross-training). Budget overrun (mitigation: monthly review)."
   - The After shows the same list from an author with no plan for turnover. It isn't a rewrite of the Before. The Before stays as it is if every mitigation is real.
   - After: "Risks: vendor delay (mitigation: second supplier). Staff turnover (mitigation: TBD). Budget overrun (mitigation: monthly review)."

27u. **Afterthought tail.** [structural] A short sentence, under about
eight words, added after the point is made. It tacks on a small side
effect, a defensive disclaimer, the obvious inverse of an option, or
arithmetic the number already gives. It usually leans back with "It",
"That", "There" or "Then". To test one, delete it. If the reader loses
nothing they'd act on, it stays deleted. Fold it into the sentence before
only when it's a real second fact. A definition isn't the tell, and
neither is a pointer to the next step or a sentence that changes what the
reader does. The checker hints at the form as `afterthought-tail`.
   - Before: "The library texts a reminder two days before a book is due. It never texts twice."
   - After: "The library texts a reminder two days before a book is due."
   - Before: "Members can switch the reminders on in their account. They can switch them off there too."
   - After: "Members switch the reminders on or off in their account."

   The tail can also hang off the end of a sentence as a clause: ",
   whichever way it points", ", either way", ", regardless of the
   result". It defends against an objection nobody raised. Cut the clause.
   - Before: "A cell that breaks a rule stays out of the statistics, whichever way it points."
   - After: "A cell that breaks a rule stays out of the statistics."

   A sibling form describes the document's own format or sources: "Each
   short answer links to the data.", "Every chart comes from one script."
   It opens on each, every, all or both, and the reader sees what it
   promises on the next line. It reads as a promise of rigor in place of
   the rigor. Delete it. A sentence that tells the reader where to find
   something they can't see from here (a download, a page elsewhere) isn't
   this.
   - Before: "These are the questions I'd ask about the clinic. Each short answer links to the policy."
   - After: "These are the questions I'd ask about the clinic."

27v. **"Every" as a habit.** [lexical] Generated technical prose puts a
universal quantifier on claim after claim: "scores every frame", "every
cell", "on every machine", "every option links to its row". It sounds
thorough. It reads as insistence, and the reader starts to wonder what the
writer is defending. Human technical prose uses "every" about once in 2,500
words; generated docs use it ten times as often. Say what was done ("scores
the frames", "the ten clips"). Keep "every" where the completeness is the
point and missing one would matter to the reader. The checker flags a
document above 4.5 per 1000 words as `every-habit`.
   - Before: "The ladders score every frame of every clip, and every cell is checked on every machine."
   - After: "The ladders score all the frames of each clip, and the cells are checked on all three machines."

27w. **Attachment fog in provenance lines.** [discourse] A sentence puts a
caption, a source, a script and a download in one pile, then leaves the
reader to infer their relationships from "under", "beside", "it" or
"its". The sentence can be grammatically correct while still making a
reader stop and redraw it. Make the thing that owns the metadata the
subject, give the script's output a name, and say what the link opens.
   - Before: "Under each chart a line names its source file and the script that drew it, beside a link to its data as CSV."
   - After: "Each chart's caption names the source file and the script that drew the chart, and links to the chart's data as CSV."
   - A link to a download the reader can't see from here falls under 27u's
     exception, so keep it and make its attachment clear; don't delete it.
   - Ask three questions: Does every pronoun have one possible referent? Does
     each prepositional phrase attach to one clear thing? Does the sentence
     name the object that a script generated or a link opens? This is a
     judgment call, not a regex rule. The checker can find a construction it
     dislikes and miss this problem entirely.

27x. **Trailing pointer sentence.** [structural] A fact, then a second sentence whose only job is to point at a page: "SIMD on arm64 and x86-64. [Architectures](a.md) lists what runs where.", "[Results](r.md) has the figures.", "The guide explains why." One or two in a long page are fine. As a habit, and in list items above all, it reads generated. Put the link on the words it explains, or say "See [page]" when the link has no natural anchor.
   - Before: "x265's option names for shared features. [Options](options.md) lists them."
   - After: "x265's [option names](options.md) for shared features."
   - Before: "yah265's lead is wider on the worst frames. [Results](results.md) has the figures."
   - After: "yah265's lead is wider on the [worst frames](results.md)."

27y. **Stacked trailing modifiers.** [structural] The verb and object come first, then a chain of phrases hangs off the end, each attached to the one before: "X does Y from the Z on the W that V gives it." The reader has to walk the chain backward to find what each phrase modifies, and the hidden relative clause at the end ("the frames ffmpeg hands it") often ends on a pronoun that points two steps back. Say where the thing comes from in one short phrase, or split the chain into two sentences.
   - Before: "libyah265 writes the color flags from the tags on the frames ffmpeg hands it."
   - After: "libyah265 takes its color flags from the source's tags."
   - Test: count the prepositional and relative links after the object. Two is normal. Three or more, or a chain that ends on "it" or "them", wants a rewrite. This is a judgment call; the checker doesn't flag it.

27z. **Mirror pair.** [structural] A sentence, then its mirror image, so the second says what the reader just worked out from the first: "An arithmetic coder spends less than a bit on a likely outcome. An unlikely one costs more than a bit." "Small blocks keep detail. Large blocks save bits." It reads as balance, and it doubles the reading for one fact. Keep the side the reader needs and drop the inverse. When the contrast itself is the point, put both halves in one sentence.
   - Before: "With that estimate an arithmetic coder spends less than a bit on a likely outcome. An unlikely one costs more than a bit."
   - After: "With that estimate an arithmetic coder spends less than a bit on a likely outcome."
   - The group form: after two or more parallel statements, a short sentence sums them up. "Tiles cut the picture into independent rectangles. Wavefront processing gives each row of CTUs its own start point. Both cost some bitrate." Fold the shared fact into the sentences it covers, or cut it.
   - The checker flags both forms: `mirror-pair` (adjacent short sentences with a swapped word pair, no "but"/"while") and `group-tail` (a sentence of eight words or fewer opening on Both, Each, Either or All three). Measured: 0.01 per 1000 words of human prose for each, against 0.14 and 0.3 on a generated docs site.
   - It differs from 27u's obvious-inverse tail by length: both halves are full sentences built on the same frame, often with a word pair (likely/unlikely, small/large, less/more) swapped.

27aa. **A numbered series with missing members.** [structural] A paragraph opens "The third" or "The seventh" and the reader never met the first and second, or a list of unnamed items runs on in paragraphs with no frame saying what it lists. The checker flags the ordinal gap (`ordinal-gap`) and three or more paragraphs opening on the same words (`parallel-openers`). It can't tell what the series is a series of: say that in the first paragraph ("Training on game video raises seven problems"), then number every member or none.
   - Before: "The next challenge is that we capture frames inside a running game. ... The third is size. ... The fourth is how the video gets read."
   - After: "Capturing training video raises four problems. First, we capture inside a running game. Second, depth and normals are large. Third, ..."
   - Fix by changing the structure: a numbered series gets an intro that names it, or becomes a real list.

27ab. **Undefined terms in a closing list.** [discourse] A closing bullet list leans on a coined word the body never introduced: "a demo of the leak and our leak test." The author knows the term, the reader doesn't. The checker flags a possessive or quoted term in the final list that the body never uses, or mentions once with no definition (`undefined-closing-term`). A term the body defines under another name slips past, so read the closing list as a stranger would.
   - Before: "A demo of the leak and our leak test."
   - After: "A demo of how the encoder leaks the next scene into the frames before a cut, and the test we use to measure it."

27ac. **Trailing tradeoff clause.** [grammatical] A sentence makes its claim, then tacks on a comma and a reassurance about cost: "at a cost a game can afford", "at a fraction of the price", "without sacrificing quality", "with negligible overhead". The tail sounds like a pitch and carries no number. The checker flags it (`tradeoff-tail`). State the cost as its own sentence with the measured figure, or cut it.
  - Before: "Per-layer codecs store the data far smaller than general-purpose coders, at a cost a game can afford."
  - After: "Per-layer codecs store the data far smaller than general-purpose coders. On one CPU thread they encode about as fast as zstd."

27ad. **Same fact in several sections.** [discourse] In a long document, the overview, the method, the results and the limitations each restate one fact, often with the same number. Each repeat reads as padding, and it spends space a page limit can't spare. State the fact where the reader needs it and cut the other copies, or point back to it. An abstract, introduction and conclusion summarize on purpose, but body sections shouldn't restate each other. When a document has to shrink, cut repeats before anything that's said only once.
   - Before: the staffing section says "The second oven runs from 6 to 10 a.m.", and the schedule and risks sections say it again.
   - After: the schedule section says it once. The risks section says "if the second oven is down during its morning run".

## Overcorrection

The failure mode on the other side. These read worse than the AI tells they
replaced, and they're what humanizing tools and "write how you talk"
prompts actually produce.

28a. **The staccato stack.** [structural] "The menu changed. Orders fell. Panic
followed." It's sermon rhythm with no thought behind it. Human rhythm
bounces between a fragment, a long subordinated sentence and a flat
declarative. The repair for monotone medium sentences is variation, not
shortness. The checker flags three or more short declaratives in a row (`staccato-run`); a sentence that is mostly inline code breaks the run.
   - Before: "The menu changed. Orders fell. Panic followed."
   - After: "When the menu changed, weekday orders dropped by a third. The panic was predictable."

28b. **Broetry.** [structural] One sentence per line, blank line between, building to a
lesson. Reads as generated now regardless of who wrote it.

28c. **Thesaurus salad.** [lexical] Synonym-swapping to move the statistical
signature. Technical phrasing comes out subtly wrong and the meaning drifts.
Commercial humanizers do this, and it degrades technical writing worst.
Rewrite the sentence from its point. Never swap words in place.

28d. **Forced casualness on a formal skeleton.** [discourse] Contractions and slang
sprinkled over template structure. A document that is formal in shape and
chummy in diction reads worse than either one alone.

28e. **Deliberate typos and lowercase.** [lexical] Fools weak detectors, fools no
reader, and in technical writing just reads as careless.

28f. **Padding in place of the banned word.** [discourse] The buzzword comes out and
filler goes in: "leverage" becomes "makes use of ... in order to help", "robust"
becomes "should hopefully provide a reasonably stable base", and a claim gets
wrapped in "It should probably be noted that" or "in a number of places". The
sentence is longer, says less, and no longer trips the word list. The recipe
asks for hedges you mean, so a single one is fine. Throat-clearing, vague
quantities and three hedges in one sentence aren't. The checker flags those
as `throat-clearing`, `vague-quantity` and `hedge-stack`.
   - Before: "The co-op's delivery sheet has been meticulously streamlined."
   - Padded: "It should probably be noted that the delivery sheet has been made somewhat simpler in a number of ways, which may help drivers."
   - After: "The delivery sheet is now one page, sorted by route." (Or, if the source doesn't say what changed: "The delivery sheet is shorter.")

## Meta

28. **Chatbot residue.** [lexical] "I hope this helps", "Would you like me to", "Certainly!".
29. **Restating the prompt** [discourse] before answering it.
30. **Sycophancy.** [lexical] "Great question!", "You're absolutely right".
31. **Knowledge-cutoff phrasing.** [lexical] "As of my last update", "details are not widely documented".
32. **Placeholder leakage.** [lexical] "[Your Name]", unfilled template slots.

33. **Correction residue.** [discourse] A document revised after a
    correction keeps a denial of the old, wrong claim: "The SDK doesn't use
    CBR" survives from a draft that said it did. A reader who never saw the
    mistake meets an argument with nobody. When revising after a correction,
    state only the current fact. Keep a negation only when a reader is likely
    to hold the wrong belief independently (a live misconception, a rejected
    option), not because an earlier draft or the conversation did.
    - Before: "The SDK doesn't use NVENC's CBR mode. The picture uses VBR with the average and peak both set to 20 Mbps."
    - After: "The picture uses NVENC's VBR mode with the average and peak both set to 20 Mbps."
    - Before: "Segmentation: zstd per frame, not video."
    - After: "Segmentation: zstd per frame."

## On the shelf life of this catalog

Lexical tells decay from both ends. The 2023-24 vocabulary (delve, tapestry,
realm, beacon) collapsed after the backlash. Models suppress those words now
and people picked some of them up. Their absence proves nothing, and their
presence increasingly points to an old model more than to a model at all.
The mid-2024-25 wave (align with, enhance, highlighting, showcasing,
emphasizing) is the current one. Keeping stale words banned is harmless,
because they cost nothing in a document that wasn't going to use them. Just
don't expect the word list to do the real work.

The structural tells hold up better. They include trailing participial
clauses, negative parallelism, copula avoidance, even section weight, flat
sentence rhythm, no hedging and no author. Reinhart et al. (2025) measured
GPT-4o at 5.3x the human rate for participial clauses and 2.1x for
nominalizations. Those were the two largest gaps they found. Both survive
lexical editing, so they matter more than the word list.

One caution the sources agree on: no single instance convicts. Every item here
has a legitimate use. Detectors flagged Paul Graham's 2013 essay at 90% AI
because polished low-surprise prose looks generated. Look for three or four
tells converging before rewriting anything.
