```{raw} html
<p class="sx-src"><svg class="sx-src-icon" viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path fill="currentColor" d="M2 1.75C2 .784 2.784 0 3.75 0h6.586c.464 0 .909.184 1.237.513l2.914 2.914c.329.328.513.773.513 1.237v9.586A1.75 1.75 0 0 1 13.25 16h-9.5A1.75 1.75 0 0 1 2 14.25Zm1.75-.25a.25.25 0 0 0-.25.25v12.5c0 .138.112.25.25.25h9.5a.25.25 0 0 0 .25-.25V6h-2.75A1.75 1.75 0 0 1 9 4.25V1.5Zm6.75.062V4.25c0 .138.112.25.25.25h2.688l-.011-.013-2.914-2.914-.013-.011Z"/></svg> Extract from <code>EX-LAB-SOP-003</code> Exemplar sequencing Illumina library preparation <a class="sx-src-dl sx-dl-lab" href="../../../_static/downloads/EX-LAB-SOP-003.pdf" target="_blank" rel="noopener">Full SOP (PDF)</a></p>
```

::::{container} sx-extract sx-lab

**Procedure**

Volumes and programme settings follow the kit's reference guide at the time of writing. Check them against the current version of the reference guide when a new kit version is introduced. "Spin" means centrifuge the plate at 3000 rpm for 30 seconds; "shake" means 1600 rpm for 1 minute on the plate shaker.

```{rubric} 1. Run set-up and documentation
:class: sx-sub
```

1. Create the Run ID in the format `<YYYY-MM-DD>-EX-N<number of wells used>`. For example, 30 samples plus 2 controls prepared on 8 March 2026 gives `2026-03-08-EX-N32`.
2. Open the UDI indexing log (EX-LAB-FRM-004) and take the next unused index set (1 to 16). Write the Run ID against it. Never reuse an index set on consecutive runs.
3. Start a new Illumina DNA Prep worksheet (EX-LAB-FRM-003) and write the Run ID, your initials, the date and the index set number at the top.

```{rubric} 2. Plate map
:class: sx-sub
```

1. Print the extraction worklist from LIMS for the samples on this run.
2. On the plate map template, write the Run ID at the top. Fill wells in order A1, A2 … A12, then B1 onwards, using laboratory numbers only.
3. Place the positive control in the second-to-last used well and the NTC in the last used well.
4. Have a second member of staff check the plate map against the worklist and initial it.
5. Save the plate map to the run folder using the Run ID as the file name.

```{rubric} 3. Prepare reagents
:class: sx-sub
```

Prepare the reagents as set out in Appendix 1. Record the lot number and expiry date of each on the worksheet. Do not use any reagent past its expiry date.

```{rubric} 4. Tagmentation
:class: sx-sub
```

1. Load the TAG programme on the thermocycler (Appendix 2) and leave it on hold.
2. Vortex BLT for 30 seconds until fully resuspended, and briefly spin TB1.
3. In a reservoir, make the tagmentation mix: 7 µl BLT and 7 µl TB1 per sample, plus 10% extra.
4. Shake the extract plate, then spin it.
5. Label a new semi-skirted plate `<Run ID>-TAG`. Transfer 30 µl of each extract to the matching well, following the plate map.
6. Add 10 µl of tagmentation mix to each well. Pipette once to dispense, then shake and seal.
7. Place the plate in the thermocycler and skip the hold. The programme runs for 15 minutes.
8. Remove the plate and spin it.

```{rubric} 5. Stop the reaction
:class: sx-sub
```

1. Load the STOP programme and leave it on hold.
2. Vortex and briefly spin TSB, then put at least 7 µl per sample into a reservoir.
3. Add 5 µl TSB to each well. Seal and shake.
4. Place the plate in the thermocycler and skip the hold. The programme runs for 15 minutes.
5. While it runs, take the index plate for the chosen set from the freezer, thaw it at room temperature, shake and spin it, and record its lot number on the worksheet.

```{rubric} 6. Post-tagmentation clean-up
:class: sx-sub
```

1. Remove the plate from the thermocycler and spin it. Load the PCR programme and leave it on hold.
2. Put at least 210 µl TWB per sample into a reservoir.
3. Place the plate on the magnet for 3 minutes. Remove and discard the clear supernatant without touching the beads.
4. Take the plate off the magnet and add 100 µl TWB to each well. Pipette up and down 10 times gently, avoiding bubbles.
5. Place on the magnet for 3 minutes, then remove and discard the supernatant.
6. Repeat steps 4 and 5 once more, but leave the second wash of TWB in the wells, with the plate on the magnet, until the PCR mix is ready.

```{rubric} 7. Amplification and indexing
:class: sx-sub
```

1. Invert EPM to mix and briefly spin it.
2. Make the PCR mix: 14 µl EPM and 14 µl nuclease-free water per sample, plus 10% extra.
3. With a 20 µl multichannel pipette, remove all the TWB from each well without disturbing the beads.
4. Take the plate off the magnet. Add 20 µl PCR mix to each well, then 5 µl of the matching index from the index plate, following the plate map.
5. Seal and shake, then place the plate in the thermocycler and skip the hold.
6. Record the time the PCR started on the worksheet.

*Safe stopping point:* after PCR, the sealed plate can stay in the thermocycler overnight or be stored at 2–8 °C for up to 3 days. Do not freeze.

```{rubric} 8. Pool and clean up
:class: sx-sub
```

1. Spin the plate and place it on the magnet for 3 minutes.
2. Transfer 5 µl of supernatant from each well, including the controls, into one labelled 1.5 ml tube. This is the pool.
3. Clean up the pool: vortex the sample purification beads (SPB) and add 0.8 times the pool volume (for 160 µl of pool, 128 µl SPB). Pipette 10 times to mix and leave at room temperature for 5 minutes. Place on the tube magnet for 5 minutes and discard the supernatant. With the tube on the magnet, wash twice with 200 µl freshly made 80% ethanol, leaving it for 30 seconds each time before removing it. Air-dry for 2 minutes; do not let the beads crack. Take the tube off the magnet, add 52 µl resuspension buffer (RSB), mix and leave for 2 minutes. Place on the magnet for 2 minutes and transfer 50 µl of clear eluate to a new labelled tube.
4. Measure the concentration of the pool with the fluorometer, in duplicate, and record both readings on the worksheet.
5. If the mean concentration is below 2 ng/µl, do not sequence; tell the senior scientist, who decides whether to repeat the library preparation.

```{rubric} 9. Hand over to sequencing
:class: sx-sub
```

Label the pool tube with the Run ID and store it at −20 °C if it is not sequenced the same day. Hand the pool and the completed worksheet to the sequencing operator. This is the handover to EX-04.

::::
