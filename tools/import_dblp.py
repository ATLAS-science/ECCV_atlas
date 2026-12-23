"""Write the programme files of the ECCV atlas from dblp.

ECCV is the European Conference on Computer Vision, held every second year since 1990; ECCV 2026 is the 19th.

The papers are not copied by hand: they come from dblp, which lists every paper with its authors and
gives every author a *dblp person id* ("pid"). Two people with the same name have different pids
(dblp prints them "Wei Zhang 0015", "Wei Zhang 0001"), so the pid tells people apart better than the name.

Input files (made once; the first one is not kept in this repository):
  --dblp   one line per dblp record (https://dblp.org/xml/), TAB-separated: year, dblp key, dblp type, title,
           authors, pages, link, crossref (the dblp key of the book). Authors are "Name#pid" joined by ";".
           Records of conf/eccv/ (https://dblp.org/db/conf/eccv/).
  data/sources/extra-eccv.tsv   the same columns: five papers of 1990, 1994 and 2004 that dblp lacks, found by comparing
           every volume with the records of the publisher in https://www.crossref.org/.

The year of a paper is the year of the conference.
Which books are ECCV itself: conf/eccv/<year> and its volumes conf/eccv/<year>-<volume>.
All other books conf/eccv/<year>w..., <year>-w... and <year><name> hold workshops held with ECCV, which are atlases of their own.

Run:  python3 tools/import_dblp.py --dblp dblp-eccv.tsv
It writes data/programs/eccv<year>.txt and the dblp ids of all people at the end of data/people.yaml.

How a person is written in a programme file: "Wei Zhang {Wei Zhang Dblpgcxccffyfb}".
The page shows the name as dblp prints it, without the number ("Wei Zhang").
The part in braces is the person's id: the name plus the dblp pid written in letters
(digits 0-9 -> a-j, "/" -> x, "-" -> y). So every dblp person is exactly one circle.
"""
import argparse
import collections
import html
import pathlib
import re

from atlas_lib import DATA, PROGRAMS, config, name_key, title_key

MARK = "# dblp ids, written by tools/import_dblp.py (do not edit by hand below this line)"
CONF = config()["id"]
FIXES = {}                                 # filled in main()
SUFFIX = re.compile(r"\s+\d{4}$")          # dblp homonym number: "Wei Zhang 0015"
BOOK = re.compile(r"^conf/eccv/(\d{4})(?:-(\d+))?$")
FRONT = re.compile(r"^(foreword|preface|front ?matter|message from|author index|subject index)\b", re.I)
SRC = DATA / "sources"
READ = "2026-12-23"


def code(pid):
    """a dblp person id in letters: "67/2499-3" -> "Dblpghxcejjyd" """
    table = {"/": "x", "-": "y", **{str(i): "abcdefghij"[i] for i in range(10)}}
    return "Dblp" + "".join(c if c.isalpha() else table.get(c, "y") for c in pid.lower())


def title_fixes():
    """data/sources/title-fixes.tsv: titles that lost a sign or a small picture in dblp -> the title on the conference site"""
    p = SRC / "title-fixes.tsv"
    return {f[0]: f[1] for f in read_tsv(p)} if p.exists() else {}


def plain_formula(t):
    """360$^{\\circ }$ -> 360°, $\\mathrm {SE}(3)$ -> SE(3): the few formulas of the titles as plain text"""
    def one(m):
        s = re.sub(r"\\(mathrm|boldsymbol|mathbf|text)\b|\\,", "", m.group(1))
        for a, b in ((r"^{\circ }", "°"), (r"^\circ", "°"), (r"\times", "×"), (r"\alpha", "α"), (r"\Omega", "Ω"),
                     (r"\Longleftrightarrow", "⟺"), ("^2", "²")):
            s = s.replace(a, b)
        return re.sub(r"[{}\s]", "", s)
    return re.sub(r"\$([^$]+)\$", one, t)


def clean_title(t):
    t = re.sub(r"<[^>]+>", "", html.unescape(t)).strip().replace("|", "/")
    t = re.sub(r"\s+", " ", t)
    if t.endswith(".") and not t.endswith(".."):
        t = t[:-1]
    if t[:1] in ("@", "#"):
        t = "\u200b" + t     # a title may not start like a command or a comment
    return t


def book(f):
    """(year of the conference, number of the volume) of a record, None when it is not ECCV itself"""
    m = BOOK.match(f[7])
    return (int(m.group(1)), int(m.group(2) or 1)) if m and f[2] != "proceedings" else None


def first_page(f):
    m = re.match(r"\d+", f[5])
    return int(m.group()) if m else 10 ** 6


def read_tsv(path):
    return [(ln.split("\t") + [""] * 8)[:8] for ln in pathlib.Path(path).read_text(encoding="utf-8").splitlines()
            if ln.strip() and not ln.startswith("# ")]


class People:
    """Writes the authors of a record as "Name {Main Name Dblp...}" and remembers their dblp ids."""

    def __init__(self, lines):
        spell = collections.defaultdict(collections.Counter)
        for f in lines:
            for a in html.unescape(f[4]).split(";"):
                name, _, pid = a.rpartition("#")
                if pid:
                    spell[pid][SUFFIX.sub("", name).strip()] += 1
        self.main = {pid: min(c, key=lambda n: (-c[n], n)) for pid, c in spell.items()}
        self.pid_of = {}

    def write(self, authors):
        out = []
        for a in html.unescape(authors).split(";"):
            name, _, pid = a.rpartition("#")
            shown = SUFFIX.sub("", name).strip()
            if pid:
                full = f"{self.main[pid]} {code(pid)}"
                self.pid_of[name_key(full)] = pid
                shown = f"{shown} {{{full}}}"
            if shown and shown not in out:
                out.append(shown)
        return out


def write_ids(path, pid_of, mark=MARK):
    """the dblp id of every person, after the decisions made by hand"""
    head = path.read_text(encoding="utf-8").split(mark)[0].rstrip() if path.exists() else ""
    if not re.search(r"(?m)^info:", head):
        head += "\n\ninfo:"
    body = [f'  - {{id: {k}, dblp: "{pid_of[k]}"}}' for k in sorted(pid_of)]
    path.write_text(head.lstrip() + "\n" + mark + "\n" + "\n".join(body) + "\n", encoding="utf-8")
    print(f"{path}: {len(body)} dblp ids")


def records(dblp):
    """all records of ECCV itself; a record of the extra file replaces the one of dblp with the same key"""
    extra = read_tsv(SRC / "extra-eccv.tsv")
    keys = {f[1] for f in extra}
    return [f for f in read_tsv(dblp) if f[1] not in keys and book(f)] + [f for f in extra if book(f)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dblp", required=True)
    args = ap.parse_args()
    FIXES.update(title_fixes())
    lines = records(args.dblp)
    who = People(lines)
    by_year = collections.defaultdict(list)
    for f in lines:
        by_year[book(f)[0]].append(f)
    for year, recs in sorted(by_year.items()):
        extra = [f for f in recs if not f[1].startswith("conf/")]
        head = [f"# ECCV {year}", f"# source: https://dblp.org/db/conf/eccv/ (dblp XML dump https://dblp.org/xml/, read {READ})"]
        if extra:
            head.append(f"# source: https://www.crossref.org/ (read {READ}): {len(extra)} papers that dblp lacks (data/sources/extra-eccv.tsv)")
        body, left, seen = [], [], set()
        for f in sorted(recs, key=lambda f: (book(f)[1], first_page(f), f[1])):
            title = clean_title(plain_formula(FIXES.get(f[3].rstrip("."), f[3])))
            people = who.write(f[4])
            if FRONT.search(title) or not people:
                left.append(f"# {'front matter' if FRONT.search(title) else 'no authors in any source'}, left out: {title}")
                continue
            if title_key(title) in seen:
                left.append(f"# listed twice, kept once: {title}")
                continue
            seen.add(title_key(title))
            body.append(f"{title} | {'; '.join(people)}")
        head.append("# GAP: no sessions or session chairs (the proceedings list the papers only).")
        (PROGRAMS / f"{CONF}{year}.txt").write_text("\n".join(head + left + body) + "\n", encoding="utf-8")
        print(f"{CONF}{year}.txt: {len(seen)} works, {len(left)} left out")
    write_ids(DATA / "people.yaml", who.pid_of)


if __name__ == "__main__":
    main()
