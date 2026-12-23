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

## Where the data come from

- [dblp](https://dblp.org/db/conf/eccv/), the computer science bibliography (dump of 2026-12-23, licence CC0).
  dblp gives every author an id of their own, so two people with the same name stay two circles.
- [Crossref](https://www.crossref.org/), the register of the publishers' records: every volume was compared with it on
  2026-12-23, and the five papers dblp lacks (1990, 1994, 2004) were added (`data/sources/extra-eccv.tsv`).

## What is missing

- The programmes: sessions, session chairs, invited talks and tutorials. They are being added.
- The workshops held together with ECCV. They are being added too, each as an atlas of its own.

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
| `data/programme/`, `tools/add_programme.py` | the programmes, and the tool that adds them to the programme files |
| `tools/build_atlas.py`, `tools/check_atlas.py` | build and check the atlas (the same in all [conference atlases](CONFERENCE-ATLAS.md)) |

To rebuild: `pip install -r requirements.txt`, then `python3 tools/check_atlas.py && python3 tools/build_atlas.py`.
