<!-- Part of the humanize-writing skill. -->

# Numbers

Generated technical prose inlines figures far more often than authored prose
does. The discipline is selection, not deletion.

- A table is for values a reader compares across or down. In a report,
  spec or results doc, that usually means four to twenty values go in a
  table. More than twenty want a chart. A memo, letter or postmortem keeps
  its figures in prose. It spreads them across sentences and uses a table
  only for a real comparison. In Slack, a PR description or an
  email, the prose caps below are the whole rule.
- At most three figures in a sentence, and only when they form one
  comparison. Two unrelated measurements don't share a sentence. A prose
  paragraph gets twelve digits, dates included. Digits inside names such as
  A4, B12, p99 and IPv6 don't count. The caps are on running prose, so
  lists and tables are exempt. Spelled-out numerals count too: "a fifth of
  them" and "twice a week" load a reader the same way 0.2 and 2 do.
- **Never derive in prose.** State the result and stop. A sentence that walks
  the arithmetic ("2,016 free lunches a day: 36 schools, 280 pupils each, a
  fifth of them on the free plan") spends all of a reader's working memory
  before it reaches its point. Working memory holds about four chunks. If
  the derivation matters, give it a table, a figure, or a footnote the
  reader can choose. Readers stop tracking after the third figure in a
  paragraph, so put the one the claim rests on first.
- Rounding depends on the genre. A status note or a Slack post can round
  to two significant figures when the exact value survives somewhere else,
  such as a table, an appendix or a linked source. With nowhere to put
  the precise figure, keep it in the sentence. Rounding a number out of
  the document entirely loses data. A spec, a results doc or a postmortem
  keeps the measured value and puts no "about" on it. There an
  `over-precise-pct` finding on a measured value stays open.
- Outside a spec, a results doc or a postmortem, implementation counts
  such as tokens per step or cache entries, and narrow ranges a reader
  won't act on, make a paragraph look precise without telling anything.
  Say what the count means when the source tells you. If the source says
  its 4,096 cache entries cover a day of lookups, write "the cache holds a
  day of lookups". Don't work out a meaning the source doesn't give. A
  narrow range can become one rounded figure: "about 55 ms" for 54 to
  57 ms. The exact value still goes in a table, an appendix or a linked
  source. With none of those, keep it in the sentence next to its meaning.
- A derived number gets no more significant figures than its least precise
  input. "About 3,482" is a contradiction. Pick the hedge or the precision.
- Let the table hold the values while the prose names the takeaway. Don't
  walk the cells.
- Keep the exact number inline when the claim rests on it (the SLO, the
  limit that was hit, the headline result), when someone will act on or
  reproduce it (config, thresholds, versions, timestamps, money, the inputs
  behind an estimate), or when the margin is the point. The detector's
  `table-restated` finding fires on these every time because it has no
  exception for them built in. That's the tool being mechanical, and the
  rule still stands. Keep the figure inline per this rule and keep the
  `table-restated` finding open. Don't chase it to zero by deleting the one
  number a reader needs without opening the table.
- One headline number per claim of change, where a before/after pair counts
  as one. "median checkout went from 90 seconds to 35" is a single figure in
  this sense. Its delta belongs in the next sentence. Stripping specificity
  is the worse failure.
- A claim of change with no number at all is usually a defect, but not when
  you're revising and the source never had one. Leave it unquantified and
  say so, or ask. Never supply the figure yourself.
