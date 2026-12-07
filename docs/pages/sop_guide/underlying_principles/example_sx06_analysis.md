```{raw} html
<p class="sx-src"><svg class="sx-src-icon" viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path fill="currentColor" d="M2 1.75C2 .784 2.784 0 3.75 0h6.586c.464 0 .909.184 1.237.513l2.914 2.914c.329.328.513.773.513 1.237v9.586A1.75 1.75 0 0 1 13.25 16h-9.5A1.75 1.75 0 0 1 2 14.25Zm1.75-.25a.25.25 0 0 0-.25.25v12.5c0 .138.112.25.25.25h9.5a.25.25 0 0 0 .25-.25V6h-2.75A1.75 1.75 0 0 1 9 4.25V1.5Zm6.75.062V4.25c0 .138.112.25.25.25h2.688l-.011-.013-2.914-2.914-.013-.011Z"/></svg> Extract from <code>AG-BIO-SOP-002</code> Agnostos sequencing bioinformatics analysis, results QC and release <a class="sx-src-dl sx-dl-bio" href="../../../_static/downloads/AG-BIO-SOP-002.pdf" target="_blank" rel="noopener">Full SOP (PDF)</a></p>
```

::::{container} sx-extract sx-bio

**Underlying Principles**

Reads are quality-trimmed, then assembled into a consensus sequence against the pathogen reference genome. Differences from the reference are called as variants and compared with the resistance mutation catalogue to predict resistance. The consensus is assigned to a lineage using the current lineage scheme. Resistance can first emerge in a small part of the pathogen population, so the pipeline also reports resistance variants present in at least 5% of reads. Detecting variants at that level needs sequencing depth in the thousands at the resistance positions. Results QC then checks that coverage and depth are high enough for these results to be reliable. Figure 1 gives an overview of the pipeline and how its data are stored.

```{figure} ../../../_static/images/agnostos_pipeline.svg
:align: center
:width: 100%
:alt: The Agnostos sequencing pipeline: read QC, assembly, variant calling, variant annotation, lineage assignment, results QC and the analytical report. Passed samples go to interpretation; failed samples go to the wet laboratory repeat worklist. Raw reads, version records and reports move from hot to medium storage and then to a long-term archive; intermediate result files are deleted after 1 year.

*Figure 1:* Overview of the Agnostos sequencing bioinformatics pipeline and how its data are stored. Reference resources feed the assembly, variant calling, annotation and lineage steps. Samples that fail results QC are returned to the wet laboratory.
```

::::
