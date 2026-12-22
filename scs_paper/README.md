# SCS paper, revised version

- `SCS_revised_v2.docx`: revised manuscript. `Response_to_reviewer.docx`: point-by-point response.
- `published_data.py`: every published crew size, adoption rate, section share and female share used, with its source.
- `published_analysis.py`: the results in Sections 6 to 8 (seed 20261223). Writes `out/`.
- `test_published.py`: hand checks of the main results.
- `docx_kit.py`, `content_a.py`, `content_b.py`, `build_revision.py`, `build_response.py`: build the two Word files. `build_revision.py BASE.docx OUT.docx` needs the earlier manuscript as its base.

From `src/scs/data/tasks.csv` this version uses only the task names, stages, scores (x, y, z) and wage grades. The scores and the grade given to each task are calibration assumptions. The adoption, workforce, female-share and rank columns in that file are the authors' estimates from earlier versions. They are not reported in the sources named in its `source_citation` column, and they are not used here.
