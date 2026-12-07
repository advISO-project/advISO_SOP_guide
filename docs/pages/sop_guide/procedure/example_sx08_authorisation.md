```{raw} html
<p class="sx-src"><svg class="sx-src-icon" viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path fill="currentColor" d="M2 1.75C2 .784 2.784 0 3.75 0h6.586c.464 0 .909.184 1.237.513l2.914 2.914c.329.328.513.773.513 1.237v9.586A1.75 1.75 0 0 1 13.25 16h-9.5A1.75 1.75 0 0 1 2 14.25Zm1.75-.25a.25.25 0 0 0-.25.25v12.5c0 .138.112.25.25.25h9.5a.25.25 0 0 0 .25-.25V6h-2.75A1.75 1.75 0 0 1 9 4.25V1.5Zm6.75.062V4.25c0 .138.112.25.25.25h2.688l-.011-.013-2.914-2.914-.013-.011Z"/></svg> Extract from <code>EX-CS-SOP-002</code> Exemplar sequencing report authorisation <a class="sx-src-dl sx-dl-cs" href="../../../_static/downloads/EX-CS-SOP-002.pdf" target="_blank" rel="noopener">Full SOP (PDF)</a></p>
```

::::{container} sx-extract sx-cs

**Procedure**

Work through the authorisation worklist in date order, oldest first, unless a report is flagged urgent. Complete steps 2 to 5 for one report before opening the next.

```{rubric} 1. Open the report
:class: sx-sub
```

1. In LIMS, open **Authorisation** and select the Exemplar sequencing worklist (Figure 1).
2. Open the next report. Check the **Interpreted by** field. If it shows your name, return the report to the worklist and take the next one; you must not authorise your own interpretation.

```{figure} ../../../_static/images/ex08_lims_authorisation_worklist.png
:align: center
:width: 100%
:alt: Illustrative LIMS authorisation worklist for Exemplar sequencing. Seven reports are listed with priority, laboratory number, patient, date received, interpreter, result summary and time waiting. An urgent report is at the top. A report interpreted by the logged-in user is greyed out and cannot be opened.

*Figure 1:* The Exemplar sequencing authorisation worklist. Reports you interpreted are greyed out and cannot be opened. Illustrative screen.
```

```{rubric} 2. Check identity
:class: sx-sub
```

Open the scanned request form from the report's **Documents** tab and confirm each of the following matches the draft report (Figure 2):

- full name, date of birth and NHS number;
- laboratory number;
- requester and location;
- sample type and date of collection.

If any item differs, go to step 6 with the reason "Identity mismatch".

```{rubric} 3. Check the analytical basis
:class: sx-sub
```

Open the attached analytical report and the run record in LIMS and confirm:

1. the sample's results QC status is PASS;
2. the run is marked **Analysis complete** with no control failure recorded;
3. the analytical report lists the production pipeline release and the current reference genome, resistance mutation catalogue and lineage scheme versions, as shown on the resource version log.

If any check fails, go to step 6 with the reason "Analytical basis".

```{rubric} 4. Check the interpretation
:class: sx-sub
```

Compare the draft report with the analytical report and the reporting guidance (EX-CS-GDE-001):

1. every resistance marker in the analytical report appears in the draft with the same gene, change, frequency and depth, and with the predicted drug effect worded as in the guidance;
2. no resistance marker appears in the draft that is not in the analytical report;
3. the reported lineage matches the analytical report exactly;
4. every resistance marker present in at least 5% of reads is reported, whatever its frequency;
5. the interpretive comment is one of the standard comments in the guidance, or a free-text comment that the guidance allows for this result;
6. any comment required by sample reception, such as a sample accepted outside its stability period, is present.

If any check fails, go to step 6 with the reason "Interpretation".

```{rubric} 5. Authorise
:class: sx-sub
```

When every check in steps 2 to 4 is satisfied, select **Authorise** and enter your password. LIMS records your name, the date and the time, and passes the report to EX-09 for release. If the result meets any urgent criterion in Appendix 1, go to step 7 before opening the next report.

```{figure} ../../../_static/images/ex08_lims_authorisation_review.png
:align: center
:width: 100%
:alt: Illustrative LIMS authorisation screen for an urgent report. A banner says an urgent criterion is met and the requester must be telephoned within 1 hour. The draft report shows patient details, lineage EX.3.2 and a table of resistance markers giving gene and change, frequency, depth and predicted effect: R1, exmA p.Ser315Thr at 100% and 2,840 times depth, predicting resistance to Drug A; and R2, exmB p.Asp94Gly at 12% and 3,105 times depth, predicting resistance to Drug B. A note says variants in fewer than 5% of reads are not reported, followed by standard interpretive comments. Side panels confirm that the request form details match and that results QC passed, the run is complete with controls met, and the pipeline and reference resource versions are current. A Return to interpreter panel has a reason dropdown (identity mismatch, analytical basis or interpretation) and a comment box. Buttons allow the report to be returned to the interpreter or authorised.

*Figure 2:* Checking a report before authorisation (steps 2 to 5). Illustrative screen.
```

```{rubric} 6. Return a report
:class: sx-sub
```

Select **Return to interpreter**, choose the reason (Identity mismatch, Analytical basis or Interpretation) and describe the problem in the comment box. The report goes back to the interpreting Clinical Scientist's worklist. An identity mismatch must also be referred to the sample reception supervisor.

```{rubric} 7. Urgent results
:class: sx-sub
```

1. Telephone the requester within 1 hour of authorisation, using the number on the request form or the hospital switchboard.
2. Confirm you are speaking to the requesting clinician or a registered member of their team, and confirm the patient's name and date of birth with them.
3. Give the result as written in the authorised report and ask them to read it back.
4. In LIMS, add a **Telephoned result** entry with the name and role of the person told, the date and time, and your name (Figure 3).
5. If you cannot reach anyone within 1 hour, tell the Lead Clinical Scientist and record each attempt in LIMS.

```{figure} ../../../_static/images/ex08_lims_telephoned_result.png
:align: center
:width: 100%
:alt: Illustrative LIMS form for recording a telephoned result. It records the person told and their role, ticks confirming the patient's name and date of birth were checked and the result was read back, the date and time, a comment and who recorded it. A separate button records an unsuccessful attempt.

*Figure 3:* Recording a telephoned urgent result (step 7). Illustrative screen.
```

```{rubric} 8. Amended reports
:class: sx-sub
```

1. Open the authorised report and select **Amend**. LIMS creates a new version and keeps the original.
2. The amendment is interpreted by a Clinical Scientist and authorised by a different Authorised Signatory, following steps 1 to 7.
3. The first line of the amended report must state "Amended report", what changed and why.
4. If the amendment changes a result the clinician may already have acted on, telephone the requester as in step 7.
5. If the original report was wrong and had already been issued, tell the Lead Clinical Scientist the same day and report a patient safety incident under the incident management policy (QMS-POL-005). Record whether the clinician had already acted on the original result.
6. Raise a nonconformity under QMS-SOP-004 to find the root cause and agree corrective action.

::::
