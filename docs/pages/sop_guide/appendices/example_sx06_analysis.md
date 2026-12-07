```{raw} html
<p class="sx-src"><svg class="sx-src-icon" viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path fill="currentColor" d="M2 1.75C2 .784 2.784 0 3.75 0h6.586c.464 0 .909.184 1.237.513l2.914 2.914c.329.328.513.773.513 1.237v9.586A1.75 1.75 0 0 1 13.25 16h-9.5A1.75 1.75 0 0 1 2 14.25Zm1.75-.25a.25.25 0 0 0-.25.25v12.5c0 .138.112.25.25.25h9.5a.25.25 0 0 0 .25-.25V6h-2.75A1.75 1.75 0 0 1 9 4.25V1.5Zm6.75.062V4.25c0 .138.112.25.25.25h2.688l-.011-.013-2.914-2.914-.013-.011Z"/></svg> Extract from <code>EX-BIO-SOP-002</code> Exemplar sequencing bioinformatics analysis, results QC and release <a class="sx-src-dl sx-dl-bio" href="../../../_static/downloads/EX-BIO-SOP-002.pdf" target="_blank" rel="noopener">Full SOP (PDF)</a></p>
```

::::{container} sx-extract sx-bio

**Appendix**

```{rubric} Appendix 1: Results QC thresholds (illustrative)
:class: sx-sub
```

| Metric | Column in run summary | Pass threshold |
| --- | --- | --- |
| Genome coverage at ≥100× depth | `COVERAGE_100X` | ≥95% |
| Mean depth | `MEAN_DEPTH` | ≥1,000× |
| Lowest depth at any resistance catalogue position | `MIN_DEPTH_RES` | ≥1,000×; below this, the drugs affected are reported as "unable to determine" |
| Reads assigned to the pathogen | `PCT_TARGET_READS` | ≥80% |
| NTC mean depth | `MEAN_DEPTH` (NTC row) | <10× |

Resistance variants are reported when present in at least 5% of reads at that position and supported by at least 50 reads. At 1,000× this means a variant at 5% is backed by about 50 reads. These thresholds come from the validation in EX-BIO-VAL-001.

```{rubric} Appendix 2: Expected positive control results (illustrative)
:class: sx-sub
```

| Result | Expected value |
| --- | --- |
| Lineage | EX.2.1 |
| Resistance markers | One marker, R1 (predicted resistance to Drug A) |
| Other results | No other resistance markers detected |

The positive control's expected results are reviewed whenever the lineage scheme or resistance mutation catalogue is updated.

::::
