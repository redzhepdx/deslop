"""per-rule dirty/clean checks.

    make test        # from the repo root

fails if a rule has no example, if its dirty example stops firing it, or
if its clean example fires anything at all. clean text should be clean
text, not merely text that dodges one rule. mutation breaks each pattern
rule's regex in turn and checks its own dirty example notices, so a test
that passes without exercising its rule gets caught.
"""
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
import hermetic  # noqa: E402,F401  sets an empty DESLOP_HOME

HERE = os.path.dirname(os.path.realpath(__file__))
SCRIPTS = os.path.dirname(HERE)
sys.path.insert(0, SCRIPTS)
sys.path.insert(0, HERE)

from deslop import contrast as C  # noqa: E402
from deslop import rules as R  # noqa: E402
from deslop.detect import Detector  # noqa: E402
from rule_examples import DERIVED, EXAMPLES, FILE_EXAMPLES, PR_CLEAN, doc_examples, pr_examples  # noqa: E402
from deslop import pr as PR  # noqa: E402

TESTDATA = os.path.join(SCRIPTS, "testdata")


def read_text(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def registry() -> set[str]:
    """every fixed rule id the detector can emit, read from the rule table
    and from detect.py's own add() calls, so a new rule can't dodge the
    check by not being listed anywhere."""
    ids = {p[0] for p in R.PATTERNS} | {"quantifier-tail"}
    src = read_text(os.path.join(SCRIPTS, "deslop", "detect.py"))
    ids |= set(re.findall(r'self\.add\("([a-z0-9-]+)"', src))
    ids |= {"contrast:" + name for name, _ in C.COMPILED}
    return ids


def all_examples() -> dict:
    ex = dict(EXAMPLES)
    ex.update(doc_examples())
    for rule, (dirty, clean) in FILE_EXAMPLES.items():
        ex[rule] = (read_text(os.path.join(TESTDATA, dirty)), read_text(os.path.join(TESTDATA, clean)))
    return ex


def fired(text: str) -> set[str]:
    return {f.rule for f in Detector(text).run().findings}


class PrRuleExamples(unittest.TestCase):
    """the --pr rules, run in PR mode."""

    def test_every_pr_rule_has_an_example(self):
        src = read_text(os.path.join(SCRIPTS, "deslop", "pr.py"))
        emitted = set(re.findall(r'det\.add\("([a-z0-9-]+)"', src))
        self.assertEqual(emitted, set(PR.RULES), "pr.RULES and pr.py's add() calls disagree")
        self.assertEqual(sorted(set(PR.RULES) - set(pr_examples())), [], "--pr rules with no example")

    def test_dirty_fires(self):
        for rule, (dirty, _) in pr_examples().items():
            with self.subTest(rule=rule):
                self.assertIn(rule, {f.rule for f in Detector(dirty, pr=True).run().findings})

    def test_clean_quiet(self):
        for rule, (_, clean) in pr_examples().items():
            with self.subTest(rule=rule):
                self.assertEqual(sorted({f.rule for f in Detector(clean, pr=True).run().findings}), [])

    def test_details_list_is_outside_the_budget(self):
        details = "\n## Details\n\n" + "".join(f"- Stall {i} moved to row {i + 1}.\n" for i in range(60))
        rules = {f.rule for f in Detector(PR_CLEAN + details, pr=True).run().findings}
        self.assertFalse(rules & {"pr-length", "pr-number-dense"}, rules)

    def test_off_without_the_flag(self):
        for rule, (dirty, _) in pr_examples().items():
            with self.subTest(rule=rule):
                self.assertNotIn(rule, fired(dirty))


class SelfDescriptionTail(unittest.TestCase):
    def test_page_describing_itself_fires(self):
        for text in ("These are the questions I'd ask about the site. Each short answer links to the data.",
                     "The blog has five charts. Every chart comes from one script."):
            with self.subTest(text=text):
                self.assertIn("afterthought-tail", fired(text))

    def test_ordinary_quantifier_sentence_quiet(self):
        for text in ("The pool has six lanes. Each lane holds six swimmers.",
                     "Each short answer links to the data.",
                     "The club meets on Fridays. All members bring a towel."):
            with self.subTest(text=text):
                self.assertNotIn("afterthought-tail", fired(text))


class StaccatoCode(unittest.TestCase):
    def test_command_reference_run_quiet(self):
        t = "List the stops with `bus stops`. Show the routes with `bus routes`. Clear the old log with `bus clear`."
        self.assertNotIn("staccato-run", fired(t))

    def test_prose_with_one_small_code_span_fires(self):
        t = "Merge the file within the appropriate `env-*` repo. This will create the cluster. It takes a while."
        self.assertIn("staccato-run", fired(t))


class OrdinalGap(unittest.TestCase):
    def test_ordinary_ordinals_quiet(self):
        for text in ("We had two reasons. First, rent rose.\n\nSecond, the commute grew.",
                     "The 19th century saw a boom in rail travel across the region.",
                     "The third time I tried the route, the bus came early.",
                     "The tenth anniversary of the depot fell on a Sunday.",
                     "1. Open the depot.\n2. Check the buses.\n3. Count the keys.\n\nThe third step takes the longest.",
                     "- First, open the depot.\n- Second, check the buses.\n\nThird, count the keys."):
            with self.subTest(text=text):
                self.assertNotIn("ordinal-gap", fired(text))

    def test_framed_gap_fires(self):
        for text in ("The depot opens at six.\n\nThe third is the late shift, which ends near midnight.",
                     "The depot opens at six.\n\nThird, the late shift ends near midnight."):
            with self.subTest(text=text):
                self.assertIn("ordinal-gap", fired(text))


class UndefinedClosingTerm(unittest.TestCase):
    BODY = "The team and caf\u00e9 lend tools to members on weekends. A volunteer logs each loan in the loan log by the door. The team checks the loan log by hand. The caf\u00e9 opens early.\n\nThe talk covers:\n\n- "

    def test_known_terms_quiet(self):
        for item in ("How our team's loan log works.",
                     "A demo of our loan log weekly.",
                     'Click "Reserve" to hold a drill.',
                     "Press \u201cSave\u201d once the log is full.",
                     "Our caf\u00e9 on weekends."):
            with self.subTest(item=item):
                self.assertNotIn("undefined-closing-term", fired(self.BODY + item))

    def test_coined_terms_fire(self):
        for item in ("A demo of our leak test.", 'A demo of the "mosaic" check.', "Our croissant tour."):
            with self.subTest(item=item):
                self.assertIn("undefined-closing-term", fired(self.BODY + item))


class HitchedDensity(unittest.TestCase):
    """hitched-which and hitched-while count only when a document leans on them."""

    FILLER = " ".join(["The pool opens at six on weekdays and the gym opens at seven."] * 20)
    HITCHED = ("The lanes were full by noon, which gave the staff a shock. "
               "The sauna stayed empty, while the hot tub had a queue. "
               "The cafe ran out of milk, which is rare on a Sunday. "
               "Lessons ran late, whereas the gym closed on time. ")

    def test_one_hit_in_a_short_note_quiet(self):
        self.assertNotIn("hitched-which", fired("The pool reopens Monday, which is a relief."))

    def test_one_hit_in_a_table_quiet(self):
        table = "| Day | Note |\n|---|---|\n| Monday | Reopens, which is a relief |\n"
        self.assertNotIn("hitched-which", fired(table))

    def test_sentence_opener_quiet(self):
        text = " ".join(["Furthermore, since the pool is shut we swim in the lake."] * 4)
        self.assertNotIn("hitched-while", fired(text))

    def test_several_hits_in_a_normal_document_fire(self):
        got = fired(self.FILLER + " " + self.HITCHED + self.FILLER)
        self.assertIn("hitched-which", got)
        self.assertIn("hitched-while", got)


class WhHeading(unittest.TestCase):
    def test_html_question_with_inline_markup_quiet(self):
        self.assertNotIn("wh-heading", fired("<h2>What is <code>x</code>?</h2>\n\nBody."))

    def test_html_statement_with_inline_markup_fires(self):
        self.assertIn("wh-heading", fired("<h2>What <code>x</code> holds</h2>\n\nBody."))

    def test_html_heading_mid_block_fires(self):
        page = "<main>\n<h1>Report</h1>\n<p>Frames.</p>\n<h2>What a capture holds</h2>\n<p>Depth.</p>\n<h2>What a model needs</h2>\n</main>"
        got = fired(page)
        self.assertIn("wh-heading", got)
        self.assertIn("wh-heading-repeat", got)

    def test_indented_html_heading_fires_on_its_own_line(self):
        findings = [f for f in Detector("<p>Intro.</p>\n\n\t<h2>How it works</h2>\n<section>\n  <h2>What changed</h2>\n</section>").run().findings
                    if f.rule == "wh-heading"]
        self.assertEqual([f.line for f in findings], [3, 5])

    def test_html_heading_quoted_in_markdown_quiet(self):
        for text in ("| tag | example |\n|---|---|\n| h2 | <h2>How it works</h2> |",
                     "<!-- <h2>How it was</h2> -->",
                     "Write ``<h2>What `x` means</h2>`` for that."):
            with self.subTest(text=text):
                self.assertNotIn("wh-heading", fired(text))

    def test_repeat_text_stays_the_same_when_a_heading_is_removed(self):
        def text(src):
            return [f.text for f in Detector(src).run().findings if f.rule == "wh-heading-repeat"]
        self.assertEqual(text("## 1. What A\n\nx.\n\n## 2. What B\n\ny.\n\n## 3. What C\n\nz."),
                         text("## 2. What B\n\ny.\n\n## 3. What C\n\nz."))

    def test_runs_of_heading_tags_are_fast(self):
        # tag runs stop at <hN>, so a page of bare or unclosed openers stays
        # linear. Time the pattern alone: the rest of the detector takes most
        # of a second on these inputs, which leaves no headroom on slow CI.
        import time
        pat = re.compile(R.WH_HEADING, re.I)
        for text in ("<h2>" * 20000, "<h2>How x " * 20000):
            t = time.perf_counter()
            list(pat.finditer(text))
            self.assertLess(time.perf_counter() - t, 0.5)

    def test_path_heading_from_diff_comments_quiet(self):
        for text in ("## where.py line 3\n\nA comment.", "## when/util.ts line 9\n\nA comment.",
                     "## how-to-build.sh line 4\n\nA comment."):
            with self.subTest(text=text):
                self.assertNotIn("wh-heading", fired(text))

    def test_long_space_run_in_a_heading_is_fast(self):
        import time
        t = time.perf_counter()
        fired("## " + " " * 20000 + "1" + " " * 20000 + "x")
        self.assertLess(time.perf_counter() - t, 2.0)

    def test_question_after_the_closing_tag_does_not_exempt(self):
        self.assertIn("wh-heading", fired("<h2>What it does</h2> <p>Is it fast? <b>yes</b></p>"))

    def test_disabling_wh_heading_disables_the_repeat(self):
        got = {f.rule for f in Detector("## What A\n\nx.\n\n## What B\n\ny.", config={"disable": ["wh-heading"]}).run().findings}
        self.assertFalse(got & {"wh-heading", "wh-heading-repeat"})

    def test_heading_caught_by_an_older_rule_counts_once(self):
        for text in ("## What changed\n\nBody.", "## How we tested it\n\nBody."):
            with self.subTest(text=text):
                self.assertNotIn("wh-heading", fired(text))

    def test_disabling_the_older_rule_keeps_the_wh_heading(self):
        got = [f.rule for f in Detector("## What changed\n\nx.\n\n## What we kept\n\ny.", config={"disable": ["cliche-header"]}).run().findings]
        self.assertEqual(got.count("wh-heading"), 2)
        self.assertIn("wh-heading-repeat", got)


class TradeoffTail(unittest.TestCase):
    def test_plain_without_losing_and_at_no_cost_quiet(self):
        for text in ("Sort the rows by date, without losing the original order.",
                     "The museum is open to students, at no cost."):
            with self.subTest(text=text):
                self.assertNotIn("tradeoff-tail", fired(text))

    def test_tail_with_a_number_quiet(self):
        # the fix asks for a number; a tail that already gives one is fine
        for text in ("The cache halves loads, at the cost of 2 GB per server.",
                     "Backups run nightly, at a cost of $60 per year."):
            with self.subTest(text=text):
                self.assertNotIn("tradeoff-tail", fired(text))

    def test_long_run_without_a_stop_is_fast(self):
        # the tail is bounded, so a long run with no '.' or ';' stays linear
        import time
        t = time.perf_counter()
        fired(", at a fraction of the cost" + " " * 40000 + "x;y")
        self.assertLess(time.perf_counter() - t, 2.0)


class RuleExamples(unittest.TestCase):
    def test_every_rule_has_an_example(self):
        have = {k.split(":caption")[0] for k in all_examples()}
        missing = sorted(registry() - have - DERIVED)
        self.assertEqual(missing, [], "rules with no dirty/clean example in tests/rule_examples.py")

    def test_every_rule_has_a_fix_scope(self):
        # fix_scope defaults to "sentence"; a rule scored per paragraph or
        # document that forgets to register gets a wrong routing hint. the
        # check: anything emitted without a span is not sentence-scoped.
        for rule, (dirty, _) in all_examples().items():
            rule = rule.split(":caption")[0]
            for f in Detector(dirty).run().findings:
                if f.rule == rule and f.end <= f.start:
                    self.assertNotEqual(f.scope, "sentence", f"{rule} has no span but is sentence-scoped")

    def test_dirty_fires(self):
        for rule, (dirty, _) in all_examples().items():
            rule = rule.split(":caption")[0]
            with self.subTest(rule=rule):
                self.assertIn(rule, fired(dirty), f"dirty example doesn't trip {rule}")

    def test_clean_quiet(self):
        for rule, (_, clean) in all_examples().items():
            rule = rule.split(":caption")[0]
            with self.subTest(rule=rule):
                self.assertEqual(sorted(fired(clean)), [], f"clean example for {rule} fires something")

    def test_mutation(self):
        # Detector compiles R.PATTERNS at construction, so swapping the
        # table in place is enough. "(?!)" never matches.
        ex = all_examples()
        original = list(R.PATTERNS)
        try:
            for p in original:
                rid = p[0]
                if rid not in ex:
                    continue
                R.PATTERNS[:] = [(q[0], *q[1:5], "(?!)", *q[6:]) if q[0] == rid else q for q in original]
                with self.subTest(rule=rid):
                    self.assertNotIn(rid, fired(ex[rid][0]), f"{rid} still fires with its regex broken")
        finally:
            R.PATTERNS[:] = original


if __name__ == "__main__":
    unittest.main()
