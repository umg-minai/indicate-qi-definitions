#!/usr/bin/env python3
"""The parts of the check "the text of a QI definition uses every concept set of its inject comments"
that need no judgement. The judgement itself is made by Claude in the workflow concept-set-usage.

prepare  lists what the inject comments of the given QI definitions name (a concept set, or a group of
         concept sets such as "Pain assessment") and writes a copy of every file without its tables.
report   reads the answers (which of them the text uses, and where), keeps only the answers whose quoted
         passage is in the text, and writes the comment for the pull request.

Needs only the Python standard library.
"""

import argparse
import json
import re
import sys
from pathlib import Path

DEFINITION_NAME = re.compile(r"qi\d\d-.*\.md")
INJECT = re.compile(r"<!-- inject:(.+?) -->")
# the link to a concept set in the column "DD Concept Set": [Endotracheal tube (299)](...?id=299).
# No "[" or "|" in the name: a concept name with brackets in another column must not start a match.
CONCEPT_SET = re.compile(r"\[((?:[^\[\]|\\]|\\.)*) \((\d+)\)\]\([^)\s]*[?&]id=\2\)")
MARKER = "<!-- concept-set-usage -->"


def cells(row):
    return [cell.strip() for cell in row.strip().strip("|").split("|")]


def is_separator(row):
    return all(re.fullmatch(r":?-+:?", cell) for cell in cells(row))


def table_parts(rows):
    """The parts of a generated table, one for every name of its inject comment: the concept sets and
    the concept names of the rows between two separator rows."""
    if not rows:
        return []
    header = cells(rows[0])
    name_column = header.index("Concept Name") if "Concept Name" in header else None
    parts = []
    for row in rows[1:]:
        if is_separator(row):
            parts.append({"concept_sets": [], "concepts": []})
        elif parts:
            part = parts[-1]
            for label, _ in CONCEPT_SET.findall(row):
                label = label.replace("\\[", "[").replace("\\]", "]")
                if label not in part["concept_sets"]:
                    part["concept_sets"].append(label)
            row_cells = cells(row)
            if name_column is not None and name_column < len(row_cells) and row_cells[name_column]:
                part["concepts"].append(row_cells[name_column].replace("\\[", "[").replace("\\]", "]"))
    return parts


def read_definition(filename, text):
    """Returns the units of a definition (what its inject comments name), its text without tables and
    inject comments (same line numbers), and what is wrong with its tables."""
    lines = text.split("\n")
    kept = list(lines)
    units, problems = [], []
    index = 0
    while index < len(lines):
        match = INJECT.fullmatch(lines[index].strip())
        if not match:
            if lines[index].startswith("|"):
                kept[index] = ""  # a table is not text, whoever wrote it
            index += 1
            continue
        comment_line = index + 1
        kept[index] = ""
        names = [name.strip() for name in match.group(1).split("|") if name.strip()]
        index += 1
        rows = []
        while index < len(lines) and lines[index].startswith("|"):
            rows.append(lines[index])
            kept[index] = ""
            index += 1
        parts = table_parts(rows)
        if len(parts) != len(names):
            problems.append({"file": filename, "line": comment_line,
                             "problem": f"The inject comment names {len(names)} concept sets, the table under it "
                                        f"has {len(parts)} parts. Generate the table again (generate-markdown)."})
            parts = [{"concept_sets": [], "concepts": []} for _ in names]
        for name, part in zip(names, parts):
            if not any(unit["name"] == name for unit in units):
                units.append({"file": filename, "name": name, "line": comment_line, **part})
    return units, "\n".join(kept), problems


def prepare(filenames, output_directory):
    output_directory = Path(output_directory)
    (output_directory / "text").mkdir(parents=True, exist_ok=True)
    units, problems, files = [], [], []
    for filename in sorted(set(filenames)):
        path = Path(filename)
        if not DEFINITION_NAME.fullmatch(filename) or not path.exists():
            continue  # not a QI definition, or a file in a folder
        file_units, text, file_problems = read_definition(filename, path.read_text())
        problems += file_problems
        if file_units:
            units += file_units
            files.append(filename)
            (output_directory / "text" / filename).write_text(text)
    (output_directory / "units.json").write_text(json.dumps({"files": files, "units": units, "problems": problems},
                                                            indent=2, ensure_ascii=False) + "\n")
    print(f"{len(units)} concept sets or groups in {len(files)} files" + (f", {len(problems)} problems" if problems else ""))
    return len(units)


def squeeze(text):
    return " ".join(text.split())


def find_passage(quote, lines, near=None):
    """The number of the line that has the quoted passage (it may run on into the next two lines).
    The line nearest to ``near`` if there are several, None if there is none."""
    quote = squeeze(quote)
    if len(quote) < 3:
        return None
    found = [number + 1 for number in range(len(lines))
             if any(quote in squeeze(" ".join(lines[number:number + span])) for span in (1, 2, 3))
             and lines[number].strip()]
    if not found:
        return None
    return min(found, key=lambda number: abs(number - near)) if near else found[0]


def evaluate(prepared, answers, texts):
    """Returns for every unit its result: used (with the line of the passage) or the reason why not."""
    answer_of = {(answer.get("file"), answer.get("name")): answer for answer in answers}
    results = []
    for unit in prepared["units"]:
        answer = answer_of.get((unit["file"], unit["name"]))
        result = {**unit, "used": False, "passage_line": None, "quote": "", "explanation": ""}
        if answer is None:
            result["explanation"] = "The check gave no answer for it. Run the check again."
        else:
            result["explanation"] = squeeze(str(answer.get("explanation") or ""))
            if answer.get("used") is True:
                quote = str(answer.get("quote") or "")
                line = find_passage(quote, texts[unit["file"]].split("\n"), answer.get("line"))
                if line is None:
                    result["explanation"] = ("The check named a passage for it that is not in the text: "
                                             f"\"{squeeze(quote)}\". Run the check again.")
                else:
                    result.update(used=True, passage_line=line, quote=squeeze(quote))
        results.append(result)
    return results


def write_report(results, problems, link, commit, comment_file, summary_file):
    """Write the comment for the pull request (empty if there is nothing to correct) and the summary
    of everything that was checked. ``link`` gives the address of a line of a file."""
    unused = [result for result in results if not result["used"]]
    comment = []
    if unused or problems:
        comment += [MARKER, "### Concept sets that the text of the indicator does not use", ""]
        for problem in problems:
            comment += [f"- **[{problem['file']}]({link(problem['file'], problem['line'])})**: {problem['problem']}"]
        for result in unused:
            kind = "group of concept sets" if len(result["concept_sets"]) > 1 else "concept set"
            comment += [f"- **[{result['file']}]({link(result['file'], result['line'])}): `{result['name']}`** "
                        f"is in the inject comment, but the text does not use this {kind}. {result['explanation']} "
                        "Say in the text where the indicator uses it, or remove it from the inject comment."]
        files = sorted({result["file"] for result in results})
        comment += ["", "<details>", "<summary>Review context</summary>", "",
                    f"Checked commit {commit}: {len(results)} concept sets or groups named by the inject comments of "
                    f"{', '.join(files)}; the text uses {len(results) - len(unused)} of them. "
                    "A table does not count as text. Claude judged which passage uses a concept set; "
                    "an answer counts only if its quoted passage is in the text.", "", "</details>"]
    Path(comment_file).write_text("\n".join(comment) + ("\n" if comment else ""))

    summary = ["### Concept set usage", "",
               f"{len(results) - len(unused)} of {len(results)} concept sets or groups are used by the text.", "",
               "| File | Concept set or group | Used in | Passage or reason |", "|---|---|---|---|"]
    for result in results:
        where = f"[line {result['passage_line']}]({link(result['file'], result['passage_line'])})" if result["used"] else "**not used**"
        what = (result["quote"] if result["used"] else result["explanation"]).replace("|", "\\|")
        summary.append(f"| {result['file']} | {result['name']} | {where} | {what} |")
    summary += [f"\n{problem['file']} line {problem['line']}: {problem['problem']}" for problem in problems]
    Path(summary_file).write_text("\n".join(summary) + "\n")
    return len(unused) + len(problems)


def report(directory, answers_text, repository, commit, comment_file, summary_file):
    directory = Path(directory)
    prepared = json.loads((directory / "units.json").read_text())
    answers = []
    if prepared["units"]:
        try:
            answers = json.loads(answers_text or "")["units"]
        except (ValueError, KeyError, TypeError):
            print("There are no answers to evaluate (the structured output of Claude is missing or not as expected).",
                  file=sys.stderr)
            return 2
    texts = {filename: (directory / "text" / filename).read_text() for filename in prepared["files"]}

    def link(filename, line):
        return f"https://github.com/{repository}/blob/{commit}/{filename}?plain=1#L{line}"

    findings = write_report(evaluate(prepared, answers, texts), prepared["problems"], link, commit,
                            comment_file, summary_file)
    print(f"{findings} to correct" if findings else "The text uses every concept set of the inject comments")
    return 1 if findings else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    prepare_parser = commands.add_parser("prepare")
    prepare_parser.add_argument("--output", required=True, help="Directory for units.json and the texts")
    prepare_parser.add_argument("--files-from", required=True, help="File with one file name per line")
    report_parser = commands.add_parser("report")
    report_parser.add_argument("--directory", required=True, help="The directory that prepare wrote")
    report_parser.add_argument("--answers", required=True, help="File with the answers as JSON")
    report_parser.add_argument("--repository", required=True, help="owner/name, for the links")
    report_parser.add_argument("--commit", required=True, help="The commit that was checked, for the links")
    report_parser.add_argument("--comment", required=True, help="File for the comment (empty: nothing to correct)")
    report_parser.add_argument("--summary", required=True, help="File for the summary of all results")
    arguments = parser.parse_args()
    if arguments.command == "prepare":
        prepare(Path(arguments.files_from).read_text().split("\n"), arguments.output)
        return 0
    answers = Path(arguments.answers)
    return report(arguments.directory, answers.read_text() if answers.exists() else "", arguments.repository,
                  arguments.commit, arguments.comment, arguments.summary)


if __name__ == "__main__":
    sys.exit(main())
