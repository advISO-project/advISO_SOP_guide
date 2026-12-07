```{raw} html
<p class="sx-src"><svg class="sx-src-icon" viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path fill="currentColor" d="M2 1.75C2 .784 2.784 0 3.75 0h6.586c.464 0 .909.184 1.237.513l2.914 2.914c.329.328.513.773.513 1.237v9.586A1.75 1.75 0 0 1 13.25 16h-9.5A1.75 1.75 0 0 1 2 14.25Zm1.75-.25a.25.25 0 0 0-.25.25v12.5c0 .138.112.25.25.25h9.5a.25.25 0 0 0 .25-.25V6h-2.75A1.75 1.75 0 0 1 9 4.25V1.5Zm6.75.062V4.25c0 .138.112.25.25.25h2.688l-.011-.013-2.914-2.914-.013-.011Z"/></svg> Extract from <code>AG-BIO-SOP-002</code> Agnostos sequencing bioinformatics analysis, results QC and release <a class="sx-src-dl sx-dl-bio" href="../../../_static/downloads/AG-BIO-SOP-002.pdf" target="_blank" rel="noopener">Full SOP (PDF)</a></p>
```

::::{container} sx-extract sx-bio

**Procedure**

Values in angle brackets, such as `<RUN_ID>`, are replaced with the real value for the run. Commands are run on the production cluster as the production user (`prod`) unless stated.

Every Agnostos sequencing run has an entry in the QC release database. The pipeline creates the entry when it starts, updates the run's status as it progresses, and adds each sample's QC metrics and pass or fail flag when it finishes. Results reach the clinical scientists only when a bioinformatician authorises the run in the database.

```{rubric} 1. Check the pipeline status
:class: sx-sub
```

The sequencer writes its data to the staging server. When the run finishes, it writes a run-completion file, which triggers a scheduled job that transfers the data to the production server (AG-BIO-SOP-001). When the transfer has finished, a second scheduled job starts the pipeline. The pipeline emails the bioinformatics team when it completes or fails. For each run on the LIMS Agnostos sequencing bioinformatics worklist, open the QC release database, find the run by its Run ID and check its status (Figure 2):

| Status in the database | What to do |
| --- | --- |
| No entry, 30 minutes or more after the sequencing run finished | Check whether the transfer to the production server has finished. If it has not, follow AG-BIO-SOP-001. If it has, the pipeline has not started: go to step 2. |
| Running, for less than 6 hours | No action. Check again later. |
| Running, for 6 hours or more | Check for jobs with `squeue -u prod \| grep <RUN_ID>`. If none remain, treat the run as failed. |
| Failed | Note the failed process from the last lines of `/data/analysis/<RUN_ID>/.nextflow.log`. Go to step 2. |
| Completed | Go to step 3. |

```{figure} ../../../_static/images/ag06_qc_release_runs.png
:align: center
:width: 100%
:alt: Illustrative QC release database run list. Each run shows its Run ID, sequencer, flow cell, start time, pipeline release and status: running, completed and awaiting review, failed and relaunched, on hold because a control failed, or authorised, with who authorised it.

*Figure 2:* The run list in the QC release database, showing each run's status. Illustrative screen.
```

```{rubric} 2. Relaunch a failed run
:class: sx-sub
```

Relaunch only a run that has not started, or one stopped by an infrastructure failure such as a power cut. Before relaunching, confirm in LIMS that the run's transfer report passed.

1. Log in to the cluster (`ssh <username>@<cluster-host>`), switch to the production user (`sudo -iu prod`) and open a named tmux session, so that a dropped connection does not stop the run: `tmux new -s <initials>_sx_<RUN_ID>`.
2. Launch the production release:

```bash
cd /data/analysis/<RUN_ID>
nextflow run /opt/agnostos-pipeline/main.nf -r <PRODUCTION_RELEASE> \
  --input /data/raw/<SEQUENCER_ID>/<RUN_ID> \
  --outdir /data/analysis/<RUN_ID> \
  -profile prod -resume
```

3. Keep `-resume` when the run stopped part-way, so completed steps are reused. Leave it out for a run that never started.
4. Add a comment to the run in the QC release database: "Relaunched", the reason, the release used and the time. Record the failure in the bioinformatics issues log.
5. Return to step 1. If the run fails again at the same process, do not relaunch it again. Set its status to **Analysis delayed** and tell the Lead Bioinformatician.
6. Close the tmux session once the run has completed.

```{rubric} 3. Check the run
:class: sx-sub
```

Open the completed run in the QC release database and check:

1. The number of samples matches the run's LIMS worklist.
2. The pipeline release matches the current entry in the release log, and the reference genome, resistance mutation catalogue and lineage scheme versions match the resource version log.
3. The controls meet their criteria:

| Control | Must show |
| --- | --- |
| Positive control | Flagged PASS; lineage and resistance profile as expected (Appendix 2) |
| No-template control | Flagged FAIL, with mean depth below the NTC limit (Appendix 1) |

If any of these checks fails, do not review the samples. Go to step 6.

```{rubric} 4. Review the samples
:class: sx-sub
```

The database flags each sample PASS or FAIL against the thresholds in Appendix 1. Review every sample before authorising the run (Figure 3):

1. **Passed samples.** Open the analytical report and check that the laboratory number and Run ID in its header match the database entry.
2. **Failed samples.** Open the sample's QC report and read classification to confirm the reason for the failure. Record the reason in the database's comment field, for example "Mean depth = 412× (threshold ≥1,000×); high proportion of human reads". The run cannot be authorised until every failed sample has a reason recorded.

If a check on a passed sample fails, change its flag to FAIL, record why, and tell the Lead Bioinformatician.

```{figure} ../../../_static/images/ag06_qc_release_run_review.png
:align: center
:width: 100%
:alt: Illustrative QC release database run review page. Run details confirm the sample count, pipeline release and reference versions. The run summary shows 27 passed, 3 failed and both controls met. The sample table lists coverage, mean depth, the lowest depth at resistance sites, pathogen reads, lineage, resistance and QC status, with release checkboxes and comment boxes; one sample shows a minority resistance variant at 8%. The run cannot be authorised until every failed sample has a reason.

*Figure 3:* Reviewing a run in the QC release database before authorising it. Failed samples cannot be released, and the run cannot be authorised until every failure has a reason recorded. Illustrative screen.
```

```{rubric} 5. Authorise the run
:class: sx-sub
```

When every sample has been reviewed, select **Authorise run**. The database then:

- releases the analytical reports for passed samples to the AG-07 interpretation worklist in LIMS;
- sets failed samples to **Repeat required** in LIMS, placing them on the wet laboratory's repeat worklist with the recorded reason;
- records who authorised the run and when, and makes the run's QC results visible to wet laboratory staff.

If any samples failed, post one message to the sequencing channel:

```text
Agnostos sequencing results QC failures - Run <RUN_ID>
<n> of <total> samples failed results QC:
<LAB_NUMBER>: <reason recorded in the database>
Samples are on the LIMS repeat worklist. Please acknowledge in LIMS.
```

Check LIMS at the end of the day. A failure is closed only when the wet laboratory has acknowledged it; unacknowledged failures go in the duty handover note. The wet laboratory decides whether to re-sequence, re-extract or request a new sample under its own SOPs.

```{rubric} 6. Control or run check failures
:class: sx-sub
```

Do not authorise the run. Set it to **On hold** in the database, raise a nonconformity under QMS-SOP-004, record it in the issues log, and tell the wet laboratory and the Lead Bioinformatician. Only the Lead Bioinformatician can authorise a run on hold, after recording the investigation outcome in the database.

::::
