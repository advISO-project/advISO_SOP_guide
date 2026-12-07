```{raw} html
<p class="sx-src"><svg class="sx-src-icon" viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path fill="currentColor" d="M2 1.75C2 .784 2.784 0 3.75 0h6.586c.464 0 .909.184 1.237.513l2.914 2.914c.329.328.513.773.513 1.237v9.586A1.75 1.75 0 0 1 13.25 16h-9.5A1.75 1.75 0 0 1 2 14.25Zm1.75-.25a.25.25 0 0 0-.25.25v12.5c0 .138.112.25.25.25h9.5a.25.25 0 0 0 .25-.25V6h-2.75A1.75 1.75 0 0 1 9 4.25V1.5Zm6.75.062V4.25c0 .138.112.25.25.25h2.688l-.011-.013-2.914-2.914-.013-.011Z"/></svg> Extract from <code>EX-PRE-SOP-001</code> Exemplar sequencing request and sample receipt <a class="sx-src-dl sx-dl-pre" href="../../../_static/downloads/EX-PRE-SOP-001.pdf" target="_blank" rel="noopener">Full SOP (PDF)</a></p>
```

::::{container} sx-extract sx-pre

**Procedure**

```{rubric} 1. Prepare at the start of the shift
:class: sx-sub
```

1. Record the Exemplar sequencing refrigerator temperature on the temperature log. If it is outside 2–8 °C, tell the supervisor before storing any samples.
2. Log in to LIMS and open the **Reception** module.
3. Check that the label printer has labels and the spill kit is complete.

```{rubric} 2. Receive the delivery
:class: sx-sub
```

1. Samples arrive by courier or by the internal transport service. For courier deliveries, sign the manifest with the date and time of receipt. For internal transport, collect the boxes from the delivery point at each scheduled drop.
2. Take each transport box unopened to the safety cabinet. Note any box that is wet, stained or damaged on the manifest or, for internal deliveries, in LIMS.
3. Open the boxes inside the safety cabinet. Keep each sample together with its request form until it is registered.

```{rubric} 3. Check the sample and form match
:class: sx-sub
```

Check the sample label and the request form against each item below. Every item marked "must match" must be identical on both.

| Item | Sample label | Request form | Rule |
| --- | --- | --- | --- |
| Full name | Required | Required | Must match |
| Date of birth or NHS number | At least one | Both preferred | Must match where present on both |
| Sample type | Recommended | Required | Must match if on the label |
| Date of collection | Required | Required | Must match |
| Requester and location | Not required | Required | — |
| Test requested | Not required | Exemplar sequencing | — |

If any "must match" item differs or is missing, the sample is non-conforming: go to step 7.

```{rubric} 4. Check the acceptance criteria
:class: sx-sub
```

Work through each criterion in Appendix 1. In LIMS, the reception checklist for test code `EXSEQ` lists the same criteria; tick each one as you check it. If any criterion is not met, go to step 7.

```{rubric} 5. Register the sample
:class: sx-sub
```

1. In **Reception**, select **New registration** (Figure 1).
2. Search for the patient by NHS number. If a record is found, check that the name and date of birth match the form. If no record is found, search by name and date of birth; if still none, select **New patient** and enter the details exactly as on the form.
3. Add test code `EXSEQ`, then enter the sample type, date and time of collection, and requester code. LIMS records the time of receipt automatically.
4. Select **Save**. LIMS creates the laboratory number and prints three labels.
5. Apply one label lengthways to the sample container, without covering the patient's details. Apply one to the top right of the request form. Keep the third with the sample for the wet laboratory.

```{figure} ../../../_static/images/ex01_lims_registration.png
:align: center
:width: 100%
:alt: Illustrative LIMS registration screen. Panel 1 finds the patient by NHS number and confirms the name and date of birth match the form. Panel 2 records the test code EXSEQ, sample type, collection date and time and requester code, with the time of receipt recorded automatically. Panel 3 is the reception checklist of the five acceptance criteria. Panel 4 has the Hold box and the Save and print labels button.

*Figure 1:* Registering a sample in LIMS (Reception › New registration), with the reception checklist and the Hold box. Illustrative screen.
```

```{rubric} 6. Scan the form and store the sample
:class: sx-sub
```

1. Stamp the request form with the date of receipt, then scan it into LIMS using the reception scanner and check that the image is legible.
2. Place the sample in the next free position in the Exemplar sequencing rack in the refrigerator, and record the rack position in LIMS.
3. Registered samples appear on the wet laboratory's extraction worklist. The wet laboratory collects from the rack at 10:00 and 14:00; this is the handover to EX-02.

```{rubric} 7. Non-conforming samples
:class: sx-sub
```

1. Register the sample as in step 5, so it can be tracked, but tick the **Hold** box before selecting **Save**.
2. Place it in the quarantine rack in the refrigerator, not the Exemplar sequencing rack.
3. Bring the sample and its request form to the attention of the laboratory section lead within 1 hour.
4. Where the request form has insufficient information, for example no date of collection or an unclear sample type, the laboratory section lead contacts the requesting clinician to obtain it, and records in LIMS who provided the information and when.
5. The laboratory section lead then decides one of the following (Figure 2):
   - **Accept**: the sample is released to the Exemplar sequencing rack, and LIMS adds the comment chosen by the laboratory section lead to the report.
   - **Reject**: LIMS records the rejection code from Appendix 2.
6. For rejected samples, telephone the requester the same working day. Record in LIMS who you spoke to, when, and that a repeat sample was requested.
7. If the problem was caused within the laboratory, for example a sample delayed in reception, raise a nonconformity under QMS-SOP-004.

```{figure} ../../../_static/images/ex01_lims_hold_decision.png
:align: center
:width: 100%
:alt: Illustrative LIMS screen for a sample on hold. The reception checklist shows the Age criterion failed because there is no date of collection on the request form. The contact panel records the call to the requesting clinician and the collection date obtained. The decision panel shows the laboratory section lead accepting the sample, with a report comment and the reason for the decision.

*Figure 2:* A sample on hold in LIMS, with the failed checklist item, the call to the requester and the laboratory section lead's decision. Illustrative screen.
```

::::
