```{raw} html
<p class="sx-src"><svg class="sx-src-icon" viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path fill="currentColor" d="M2 1.75C2 .784 2.784 0 3.75 0h6.586c.464 0 .909.184 1.237.513l2.914 2.914c.329.328.513.773.513 1.237v9.586A1.75 1.75 0 0 1 13.25 16h-9.5A1.75 1.75 0 0 1 2 14.25Zm1.75-.25a.25.25 0 0 0-.25.25v12.5c0 .138.112.25.25.25h9.5a.25.25 0 0 0 .25-.25V6h-2.75A1.75 1.75 0 0 1 9 4.25V1.5Zm6.75.062V4.25c0 .138.112.25.25.25h2.688l-.011-.013-2.914-2.914-.013-.011Z"/></svg> Extract from <code>BIO-SOP-004</code> Pipeline code review <a class="sx-src-dl sx-dl-acc" href="../../../_static/downloads/BIO-SOP-004.pdf" target="_blank" rel="noopener">Full SOP (PDF)</a></p>
```

::::{container} sx-extract sx-acc

**Procedure**

```{rubric} Overview
:class: sx-sub
```

Figures 1 and 2 summarise the procedure. Steps inside a dotted box involve writing or reviewing code, and are done with reference to the coding standards and the checklists in the Appendix.

```{figure} ../../../_static/images/ex_code_review_triage.svg
:align: center
:width: 100%
:alt: Flowchart. The Reporter identifies a need for new or changed code and opens an issue using the Change request template, labelled bug, feature or maintenance. The Lead Bioinformatician triages it at the weekly team meeting. If it is not needed, the issue is closed with a comment explaining why. If it is needed, a priority of P1, P2 or P3 is set and a Developer and a different Reviewer are assigned, and the change is made and reviewed as in Figure 2.

*Figure 1:* How a need for new or changed code is raised and triaged.
```

```{figure} ../../../_static/images/ex_code_review_change.svg
:align: center
:width: 100%
:alt: Flowchart. The Developer creates a branch from the issue, makes and commits the change, tests it locally and opens a merge request. The Reviewer reviews the change. If Required changes are found, the Reviewer records R and S comments, the Developer responds and asks the Reviewer to look again. If none remain, the Reviewer approves, and the Developer squash-merges, sets the version, tags it and closes the issue. The new version then goes to release under BIO-SOP-005, with verification under BIO-SOP-006 for MAJOR or MINOR changes.

*Figure 2:* How a code change is made, reviewed and approved.
```

All work takes place in the pipeline's repository on the laboratory's version control platform, for example `exemplar-pipeline` for the Exemplar sequencing pipeline. The `main` branch always holds the latest reviewed code; nothing is committed to it directly.

```{rubric} 1. Raise an issue (Reporter)
:class: sx-sub
```

1. Open a new issue using the **Change request** issue template.
2. Complete every field: a one-line title, what is needed, why it is needed, which pipeline steps are affected (for example, EX-06.4), and how the change will be shown to work.
3. Add the label `bug`, `feature` or `maintenance`.

```{rubric} 2. Triage (Lead Bioinformatician)
:class: sx-sub
```

At the weekly team meeting, the Lead Bioinformatician reviews new issues and, for each one:

- sets a priority label (`P1` urgent, `P2` this quarter, `P3` backlog);
- assigns a Developer and an agreed Reviewer, who must be different people; or
- closes the issue with a comment explaining why it is not needed.

```{rubric} 3. Make the change (Developer)
:class: sx-sub
```

1. From the issue page, create a branch named `<issue number>-<short-description>`, for example `142-update-lineage-scheme-parser`.
2. Clone or pull the branch, make the change and commit it in small steps. Each commit message starts with the issue number, for example `#142 Handle new lineage names`.
3. Run the automated tests locally and confirm they all pass:

   ```bash
   nf-test test
   pytest tests/
   ```

4. Run the pipeline end to end on the test dataset with `-profile test` and check that the outputs match the expected results in `tests/expected/`.
5. Update the README, the `CHANGELOG.md` entry under "Unreleased" and any affected documentation.

```{rubric} 4. Open a merge request (Developer)
:class: sx-sub
```

1. Open a merge request from the branch into `main` and link it to the issue.
2. Complete the Developer checklist (Appendix 1), including the tests you ran and any tests you want the Reviewer to run.
3. Assign the agreed Reviewer. The automated test pipeline runs on the merge request; it must show green before review starts.

```{rubric} 5. Review (Reviewer)
:class: sx-sub
```

Complete the review within 3 working days of assignment. If you cannot, tell the Lead Bioinformatician so another Reviewer can be assigned.

1. Read the issue, then the full set of changes.
2. Check the changes against the coding standards (BIO-GDE-001 and BIO-GDE-002).
3. Run the tests requested in the Developer checklist and record the results.
4. Comment on each problem in the code, starting the comment with its code and number:

   | Code | Meaning | Examples |
   | --- | --- | --- |
   | R1, R2 … | Required: must be fixed before merging | Incorrect logic; unhandled errors; hard-coded paths; breach of the coding standards; missing or unclear comments |
   | S1, S2 … | Suggested: optional; may be logged as a new issue | Readability improvements; alternative approaches; performance ideas |

5. Complete the Reviewer checklist (Appendix 2) as a summary comment and set the review to **Changes requested** if any R comments are open.

```{rubric} 6. Respond (Developer)
:class: sx-sub
```

For each R comment, make the change, commit it, reply to the comment with the commit reference and mark the thread resolved. For each S comment, either make the change or open a new issue and link it in the reply. Then ask the Reviewer to look again.

```{rubric} 7. Approve (Reviewer)
:class: sx-sub
```

When every R thread is resolved and the automated tests are green, select **Approve**.

```{rubric} 8. Merge and version (Developer)
:class: sx-sub
```

1. Merge using **Squash and merge**, so that `main` gets one commit per issue.
2. Decide the new version number using semantic versioning: MAJOR for changes that alter results or outputs, MINOR for new features that do not change existing results, PATCH for fixes that do not change results.
3. Move the `CHANGELOG.md` entry from "Unreleased" to the new version, then create a tag such as `v1.4.0` on `main`.
4. Close the issue.

A tag is not a production release. The new version reaches clinical use only when it has been released under BIO-SOP-005 and, for a MAJOR or MINOR change, verified under BIO-SOP-006.

::::
