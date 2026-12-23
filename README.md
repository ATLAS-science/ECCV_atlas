# ECCV Authors Atlas

**Open the atlas: https://atlas-science.github.io/ECCV_atlas/**

A map of the people of **ECCV, the European Conference on Computer Vision**: one of the three large conferences on how a
computer can understand pictures and video (find a face, read a road sign, build a 3D model of a church from tourist photos).
It is held every second year since 1990.

- Every circle is a person who took part in ECCV.
- A line joins two people who wrote a paper together. A thicker line means more joint papers.
- People linked by a chain of co-authors (a co-author of a co-author, and so on) form a *group*.
  The colours show the largest groups.

Click a circle to see the person's ECCV papers and co-authors.
Type a name or a word of a title in the search box.

## What is inside

The papers of all 19 conferences, from 1990 to 2026. The exact numbers of the current build are in
[`data/stats.json`](data/stats.json).

The programmes: sessions since 2000, session chairs of 2018, invited talks, tutorials and demonstrations of 2018-2026
(2018: no invited talks known; demonstrations also of 2012).

72 workshops that were held only together with ECCV: each has its own organizers, so each has a page of its own. The list
is in [WORKSHOPS.md](WORKSHOPS.md). The workshops that also met with CVPR, ICCV or other conferences are in
[CV-Workshops_atlas](https://github.com/ATLAS-science/CV-Workshops_atlas).

## Where the data come from

- [dblp](https://dblp.org/db/conf/eccv/), the computer science bibliography (dump of 2026-12-23, licence CC0).
  dblp gives every author an id of their own, so two people with the same name stay two circles.
- [Crossref](https://www.crossref.org/), the register of the publishers' records: every volume was compared with it on
  2026-12-23, and the five papers dblp lacks (1990, 1994, 2004) were added (`data/sources/extra-eccv.tsv`).
- The books at [Springer](https://link.springer.com/conference/eccv): which paper belongs to which workshop, and the organizers of the
  workshops (first pages of the books). The books of 2024 do not name the workshop of a paper: there the papers are told
  apart by their order and topics.
- The conference sites: [2018](https://eccv2018.org/program/sessions/), [2020](https://eccv2020.eu/program/),
  [2022](https://eccv2022.ecva.net/program/), [2024 and 2026](https://eccv.ecva.net/virtual/2026/calendar): sessions, talks,
  tutorials, demonstrations and the workshops of 2026. The sessions of 2000-2016 are the headings of the books.

## What is missing

- The programmes of 1990-1998 (the books have no sessions), and the invited talks and tutorials of 1990-2016.
- The session chairs of all years but 2018.
- 2020, 2024 and 2026: the site names only one person for most tutorials (2020 and 2026: also for a demonstration).
- The papers of the workshops of 2026 (the books are not out yet) and the invited talks of most workshops.
- 101 workshops of 2012-2026 of which no papers are known yet (55 of them of 2026) are not shown.

Do you know something that is missing or wrong? Press "Suggestions & corrections" on the page, or open an
[issue](https://github.com/ATLAS-science/ECCV_atlas/issues).

## Files

| File | What it is |
|---|---|
| `docs/` | the web page; `docs/parts/`: its data in small parts, loaded when you come closer or choose a person (`tools/atlas_parts.py`) |
| `data/programs/eccv<year>.txt` | the papers of one conference, one line each ([format](data/programs/README.md)) |
| `data/workshops.yaml` | the list of conferences: number, dates, place |
| `data/sources/extra-eccv.tsv` | the papers dblp lacks |
| `tools/import_dblp.py` | writes the programme files |
| `<workshop>/`, `docs/<workshop>/` | the data and the page of one workshop |
| `data/sources/workshop-*.tsv`, `tools/import_workshops.py` | the tables of the workshops, and the tool that writes their data |
| `data/programme/`, `tools/add_programme.py` | the programmes, and the tool that adds them to the programme files |
| `tools/build_atlas.py`, `tools/check_atlas.py` | build and check the atlas (the same in all [conference atlases](CONFERENCE-ATLAS.md)) |

To rebuild: `pip install -r requirements.txt`, then `python3 tools/check_atlas.py && python3 tools/build_atlas.py`.
