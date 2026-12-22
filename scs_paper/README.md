# SCS paper, revised version

- `SCS_revised_v2.docx`: revised manuscript. `Response_to_reviewer.docx`: point-by-point response.
- `revision_analysis.py`, `extra_checks.py`: every number in Sections 6 to 8 (seed 20261223). Results go to `out/`.
- `test_revision.py`: checks of the main results.
- `docx_kit.py`, `content_a.py`, `content_b.py`, `build_revision.py`, `build_response.py`: build the two Word files. `build_revision.py BASE.docx OUT.docx` needs the earlier manuscript as its base.

The task scores, adoption benchmarks, workforce shares and task-level female shares in `src/scs/data/tasks.csv` are author-assigned (Table B.1). They are not reported in the sources named in that file's `source_citation` column. `cells_36_reconstructed.csv` is generated from published coefficients and is not used here.
