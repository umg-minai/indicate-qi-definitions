"""Tests for concept_set_usage.py.

Run from the scripts directory: python3 test_concept_set_usage.py (or with pytest).
"""

import json
import os
import tempfile
from pathlib import Path

import concept_set_usage as usage

URL = "https://indicate-eu.github.io/data-dictionary/#/concept-sets?id="
HEADER = ("| Priority | Concept ID | Descendants | Vocabulary | Concept Name | Concept Code | DD Concept Set |\n"
          "|---       |---         |---          |---         |---           |---           |---             |\n")


def row(concept, concept_set, concept_set_id):
    return f"|          | [1](https://athena) | no | SNOMED | {concept} | 1 | [{concept_set} ({concept_set_id})]({URL}{concept_set_id}) v1.0.0 |\n"


DEFINITION = ("# Indicator 07\n"                                              # line 1
              "\n"
              "## Mapping\n"
              "\n"
              "<!-- inject:Pain assessment|Ramsay sedation scale -->\n"        # line 5
              + HEADER
              + row("Behavioral Pain Scale (BPS)", "Behavioral Pain Scale (BPS)", 3)
              + row("Numeric Pain \\[Rating\\] Scale", "Numeric Pain Rating Scale", 10)
              + "|---|---|---|---|---|---|---|\n"
              + row("Ramsay sedation scale", "Ramsay sedation scale", 13)
              + "\n"                                                           # line 12
              "## Numerator\n"
              "\n"
              "At least one assessment of pain:\n"                             # line 15
              "it has to be one of NRS, VAS, BPS.\n"
              "\n"
              "| written | by hand |\n"                                        # line 18
              "|---|---|\n"
              "| Ramsay sedation scale | RSS |\n")


def test_the_names_of_an_inject_comment_are_the_units_with_what_their_part_of_the_table_has():
    units, _, problems = usage.read_definition("qi07-pain.md", DEFINITION)
    assert problems == []
    assert units == [{"file": "qi07-pain.md", "name": "Pain assessment", "line": 5,
                      "concept_sets": ["Behavioral Pain Scale (BPS)", "Numeric Pain Rating Scale"],
                      "concepts": ["Behavioral Pain Scale (BPS)", "Numeric Pain [Rating] Scale"]},
                     {"file": "qi07-pain.md", "name": "Ramsay sedation scale", "line": 5,
                      "concept_sets": ["Ramsay sedation scale"], "concepts": ["Ramsay sedation scale"]}]


def test_the_text_has_no_table_and_no_inject_comment_and_keeps_its_line_numbers():
    _, text, _ = usage.read_definition("qi07-pain.md", DEFINITION)
    lines = text.split("\n")
    assert len(lines) == len(DEFINITION.split("\n"))
    assert lines[14] == "At least one assessment of pain:"
    assert not any(line.startswith("|") or "inject" in line for line in lines)
    assert "Ramsay" not in text  # neither the generated table nor the one written by hand


def test_a_table_that_does_not_fit_its_inject_comment_is_a_problem():
    text = DEFINITION.replace("Pain assessment|Ramsay sedation scale", "Pain assessment|Ramsay sedation scale|Mobilization")
    units, _, problems = usage.read_definition("qi07-pain.md", text)
    assert [unit["name"] for unit in units] == ["Pain assessment", "Ramsay sedation scale", "Mobilization"]
    assert all(unit["concept_sets"] == [] for unit in units)
    assert len(problems) == 1 and problems[0]["line"] == 5 and "3 concept sets" in problems[0]["problem"]


def test_a_passage_is_found_whatever_its_spacing_also_over_a_line_break():
    lines = ["", "At least one   assessment", "of pain.", "", "assessment of pain again"]
    assert usage.find_passage("one assessment", lines) == 2
    assert usage.find_passage("assessment of pain.", lines) == 2
    assert usage.find_passage("assessment of pain", lines, near=5) == 5
    assert usage.find_passage("assessment of sedation", lines) is None
    assert usage.find_passage(" a ", lines) is None  # too short to mean anything


def _prepared(directory):
    directory = Path(directory)
    (directory / "qi07-pain.md").write_text(DEFINITION)
    files = directory / "files.txt"
    files.write_text("qi07-pain.md\nREADME.md\nscripts/qi07-other.md\nqi08-gone.md\n")
    here = os.getcwd()
    os.chdir(directory)  # prepare reads the files from the working directory, as in the workflow
    try:
        usage.prepare(files.read_text().split("\n"), directory / "out")
    finally:
        os.chdir(here)
    return directory / "out"


def _report(answers):
    with tempfile.TemporaryDirectory() as directory:
        out = _prepared(directory)
        status = usage.report(out, answers if isinstance(answers, str) else json.dumps({"units": answers}),
                              "umg-minai/indicate-qi-definitions", "abc123", out / "comment.md", out / "summary.md")
        comment = (out / "comment.md").read_text() if (out / "comment.md").exists() else None
        summary = (out / "summary.md").read_text() if (out / "summary.md").exists() else None
    return status, comment, summary


PAIN = {"file": "qi07-pain.md", "name": "Pain assessment", "used": True, "line": 15,
        "quote": "At least one assessment of pain", "explanation": "The numerator asks for it."}
RAMSAY_UNUSED = {"file": "qi07-pain.md", "name": "Ramsay sedation scale", "used": False,
                 "explanation": "The text names no sedation scale."}


def test_only_qi_definitions_with_an_inject_comment_are_prepared():
    with tempfile.TemporaryDirectory() as directory:
        out = _prepared(directory)
        prepared = json.loads((out / "units.json").read_text())
        assert prepared["files"] == ["qi07-pain.md"] and len(prepared["units"]) == 2
        assert [path.name for path in (out / "text").iterdir()] == ["qi07-pain.md"]


def test_nothing_to_correct_gives_no_comment():
    ramsay = {"file": "qi07-pain.md", "name": "Ramsay sedation scale", "used": True, "line": 16,
              "quote": "one of NRS, VAS, BPS", "explanation": ""}
    status, comment, summary = _report([PAIN, ramsay])
    assert status == 0 and comment == ""
    assert "2 of 2 concept sets or groups are used" in summary and "[line 15](" in summary


def test_a_concept_set_that_the_text_does_not_use_is_in_the_comment():
    status, comment, summary = _report([PAIN, RAMSAY_UNUSED])
    assert status == 1
    assert comment.startswith(usage.MARKER + "\n")
    assert ("[qi07-pain.md](https://github.com/umg-minai/indicate-qi-definitions/blob/abc123/qi07-pain.md?plain=1#L5): "
            "`Ramsay sedation scale`** is in the inject comment, but the text does not use this concept set. "
            "The text names no sedation scale.") in comment
    assert "Pain assessment" not in comment  # what is used is not reported
    assert "the text uses 1 of them" in comment and "**not used**" in summary


def test_an_answer_counts_only_if_its_passage_is_in_the_text():
    in_a_table = {"file": "qi07-pain.md", "name": "Ramsay sedation scale", "used": True, "line": 20,
                  "quote": "Ramsay sedation scale | RSS", "explanation": ""}
    status, comment, _ = _report([PAIN, in_a_table])
    assert status == 1 and "named a passage for it that is not in the text" in comment
    status, comment, _ = _report([PAIN, {**in_a_table, "quote": ""}])
    assert status == 1


def test_a_group_is_called_a_group_and_a_missing_answer_is_not_used():
    status, comment, _ = _report([RAMSAY_UNUSED])
    assert status == 1
    assert "`Pain assessment`** is in the inject comment, but the text does not use this group of concept sets. " \
           "The check gave no answer for it." in comment


def test_without_answers_nothing_is_reported():
    for answers in ("", "not json", json.dumps({"other": 1})):
        status, comment, summary = _report(answers)
        assert status == 2 and comment is None and summary is None


if __name__ == "__main__":
    tests = [value for name, value in sorted(globals().items()) if name.startswith("test_")]
    for test in tests:
        test()
    print(f"{len(tests)} tests passed")
