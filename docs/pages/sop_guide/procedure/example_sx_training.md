```{raw} html
<p class="sx-src"><svg class="sx-src-icon" viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path fill="currentColor" d="M2 1.75C2 .784 2.784 0 3.75 0h6.586c.464 0 .909.184 1.237.513l2.914 2.914c.329.328.513.773.513 1.237v9.586A1.75 1.75 0 0 1 13.25 16h-9.5A1.75 1.75 0 0 1 2 14.25Zm1.75-.25a.25.25 0 0 0-.25.25v12.5c0 .138.112.25.25.25h9.5a.25.25 0 0 0 .25-.25V6h-2.75A1.75 1.75 0 0 1 9 4.25V1.5Zm6.75.062V4.25c0 .138.112.25.25.25h2.688l-.011-.013-2.914-2.914-.013-.011Z"/></svg> Extract from <code>BIO-SOP-009</code> Bioinformatics staff training and competency <a class="sx-src-dl sx-dl-acc" href="../../../_static/downloads/BIO-SOP-009.pdf" target="_blank" rel="noopener">Full SOP (PDF)</a></p>
```

::::{container} sx-extract sx-acc

**Procedure**

Figure 1 summarises the procedure.

```{figure} ../../../_static/images/ag_training_process.svg
:align: center
:width: 100%
:alt: Flowchart. The member of staff self-assesses against the framework sub-areas and gathers portfolio evidence with evidence statements. A reviewer, a senior team member at least Proficient, reviews the portfolio and checks the level is right and the evidence enough. If not, feedback is given and the evidence strengthened and resubmitted. If so, the reviewer signs off the level with the evidence, date and validity period. The Lead Bioinformatician compares the profile with the SOP competency mapping, authorises at the highest level of responsibility met, and agrees a development plan for any gaps. Direct observation of routine tasks also supports authorisation. Each level is reassessed before it expires, after 1 or 2 years.

*Figure 1:* How a member of staff is assessed and authorised. The competency profile is built from portfolio evidence, compared with the SOP competency mapping, and reviewed before levels expire.
```

```{rubric} 1. Build the competency profile (member of staff)
:class: sx-sub
```

1. Within the first month in post, or when moving to a new service, the Lead Bioinformatician creates your record in the competency database.
2. On your record, select your self-assessed level for each sub-area. Start with the sub-areas in the mappings for the SOPs you will perform; the database lists these for you.
3. For each sub-area you claim at Competent or above, add evidence from your own work: analysis outputs, code and workflows, documentation, presentations or training you have given, quality activities, or reflective statements. Prior learning, such as a degree project, may be used.
4. Write a short evidence statement for each item, explaining how it shows the claimed level.
5. Select **Submit for review**. The database sends the submission to the reviewer assigned by the Lead Bioinformatician.

```{rubric} 2. Review the submission (reviewer)
:class: sx-sub
```

1. For each sub-area submitted, read the evidence against the framework's level descriptions, and decide which level it supports (Figure 2). Judge the evidence, not the self-assessment.
2. Select that level as the reviewer's level. If it differs from the self-assessed level, higher or lower, explain why in the comment box.
3. If the evidence is sufficient, select **Sign off**. The database records the reviewer's level, your name and the date, and sets the expiry date from the validity period: 2 years, or 1 year for sub-areas marked as fast-changing.
4. If the evidence is not sufficient for any level the member of staff needs, select **Return with feedback** and explain what is missing. The member of staff strengthens the evidence and resubmits.

```{figure} ../../../_static/images/ag_training_evidence_review.png
:align: center
:width: 100%
:alt: Illustrative review screen in the competency database for sub-area 7.1 Pipeline orchestration. The member of staff has self-assessed at Proficient using a dropdown; their previous Proficient level has expired. The framework descriptions of Proficient and Expert are shown. Four evidence items are listed, each with a type, link and evidence statement: a new Nextflow pipeline written from scratch for transmission cluster detection, a lineage assignment subworkflow, a restructuring of the main pipeline to run per-sample steps in parallel, and a team workshop on writing Nextflow modules. In the review decision, the reviewer has selected Expert in their own level dropdown, marked as higher than self-assessed, ticked that the evidence is sufficient, explained the decision, and can sign off at Expert or return with feedback.

*Figure 2:* Reviewing a submission in the competency database. The reviewer compares the evidence with the framework's level descriptions and sets their own level, which here is higher than the self-assessment. An example evidence statement is given in Appendix 3. Illustrative screen.
```

```{rubric} 3. Authorise against the SOP mapping (Lead Bioinformatician)
:class: sx-sub
```

1. When a level is signed off, the database compares the profile with the mapping for each SOP the member of staff will perform, and shows the highest level of responsibility for which every minimum level is met.
2. Check the comparison and select **Confirm authorisation**. The database records the level of responsibility and the date.
3. Where a gap prevents the level of responsibility needed, add a development plan to the record: the sub-areas to develop, how (training course, mentoring, supervised work) and a target date.
4. While authorised at *Full SOP (supervised)*, every run or task the member of staff completes is checked by a colleague authorised at *Full SOP (independent)* before results are released. The QC release database only accepts run authorisation from staff authorised at *Full SOP (independent)* for AG-BIO-SOP-002.

```{rubric} 4. Direct observation for routine tasks
:class: sx-sub
```

Some tasks are simple and repeated daily or weekly, such as checking the pipeline status (AG-BIO-SOP-002, step 1). These are marked as DOP tasks in the mapping.

1. An observer watches the member of staff perform the task on two occasions, on production or training data.
2. The observer records each observation on the member of staff's record.
3. When both observations are satisfactory, the Lead Bioinformatician confirms the authorisation for that task, even if the member of staff's full profile is not yet signed off.

```{rubric} 5. Map a new or changed SOP (SOP author and Lead Bioinformatician)
:class: sx-sub
```

1. When writing a bioinformatics SOP, or changing one under BIO-SOP-006, the author proposes the minimum level in each relevant sub-area for each level of responsibility, and lists any DOP tasks.
2. The Lead Bioinformatician approves the mapping and enters it in the competency database, with the SOP version it applies to.
3. If a changed mapping raises a minimum level, the database lists everyone who no longer meets it, and moves them to the highest level of responsibility they still meet until the gap is closed.
4. When the pipeline changes, the version change set under BIO-SOP-004 decides what authorised staff must do:

| Version change | Action before using the new version |
| --- | --- |
| PATCH | None |
| MINOR | Read the change record and confirm on your record |
| MAJOR | Read the change record and complete one supervised run on the new version |

```{rubric} 6. Reassess before levels expire
:class: sx-sub
```

1. The database flags any sub-area within 2 months of its expiry date, and emails the member of staff and the Lead Bioinformatician (Figure 3).
2. Before a level expires, add new evidence and resubmit the sub-area for review (steps 1 and 2).
3. If a level expires, the database moves the member of staff to *Full SOP (supervised)* for every SOP that depends on it until it is signed off again.
4. Anyone who has not performed an SOP for 12 months works at *Full SOP (supervised)* until one supervised run, or for a DOP task one observation, has been completed.

```{figure} ../../../_static/images/ag_training_summary_sheet.png
:align: center
:width: 100%
:alt: Illustrative staff record in the competency database for one bioinformatician, viewed by the Lead Bioinformatician, with buttons to add an observation, edit the development plan and confirm authorisation. It shows a development plan and their current authorisations, including AG-BIO-SOP-002 at Full SOP (supervised) because sub-area 7.1 has expired, and their competency profile: for each sub-area the self-assessed level, signed-off level, number of evidence items, reviewer, sign-off date, expiry date and status. One sub-area is due for reassessment within 2 months and one has expired.

*Figure 3:* A staff record in the competency database. Each sub-area shows the signed-off level and its expiry date, with warnings for levels nearing or past reassessment, and the authorisations that depend on them. Illustrative screen.
```

```{rubric} 7. Review the team's skill mix (Lead Bioinformatician)
:class: sx-sub
```

Every 6 months, open the team view in the competency database and review authorisations and profiles across the team:

1. Confirm that at least two people are authorised at *Full SOP (independent)* for every bioinformatics SOP, so that critical tasks are always covered.
2. Identify gaps shared by several staff and arrange team training for them.
3. Record the review and any actions in the team meeting notes, and use them to inform workforce planning.

::::
