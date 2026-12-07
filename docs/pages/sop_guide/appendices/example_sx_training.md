```{raw} html
<p class="sx-src"><svg class="sx-src-icon" viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path fill="currentColor" d="M2 1.75C2 .784 2.784 0 3.75 0h6.586c.464 0 .909.184 1.237.513l2.914 2.914c.329.328.513.773.513 1.237v9.586A1.75 1.75 0 0 1 13.25 16h-9.5A1.75 1.75 0 0 1 2 14.25Zm1.75-.25a.25.25 0 0 0-.25.25v12.5c0 .138.112.25.25.25h9.5a.25.25 0 0 0 .25-.25V6h-2.75A1.75 1.75 0 0 1 9 4.25V1.5Zm6.75.062V4.25c0 .138.112.25.25.25h2.688l-.011-.013-2.914-2.914-.013-.011Z"/></svg> Extract from <code>BIO-SOP-009</code> Bioinformatics staff training and competency <a class="sx-src-dl sx-dl-acc" href="../../../_static/downloads/BIO-SOP-009.pdf" target="_blank" rel="noopener">Full SOP (PDF)</a></p>
```

::::{container} sx-extract sx-acc

**Appendix**

```{rubric} Appendix 1: Competency levels
:class: sx-sub
```

The four levels used in the advISO Bioinformatics Competency Guide, a simplified form of the Dreyfus model:

| Level | Description |
| --- | --- |
| Beginner | Limited experience. Needs guidance and supervision, and is developing foundational knowledge and skills. |
| Competent | Solid understanding of the area. Performs tasks with minimal supervision, but may need support in complex or novel situations. |
| Proficient | A high degree of skill. Performs tasks independently and handles complex and novel situations effectively. |
| Expert | Deep understanding. Innovates and leads, guides others, makes strategic decisions and contributes to the discipline. |

```{rubric} Appendix 2: Example SOP competency mapping, AG-BIO-SOP-002 Agnostos sequencing bioinformatics analysis, results QC and release (illustrative)
:class: sx-sub
```

| Sub-area | Monitoring only | Full SOP (supervised) | Full SOP (independent) | Troubleshooting |
| --- | --- | --- | --- | --- |
| 3.1 Analysis | Beginner | Beginner | Competent | Proficient |
| 3.2 Interpretation | – | Beginner | Competent | Proficient |
| 4.3 Storage and retrieval | Beginner | Beginner | Competent | Competent |
| 5.3 Pathogen genomics | – | Beginner | Competent | Proficient |
| 6.4 System monitoring | Beginner | Competent | Competent | Proficient |
| 7.1 Pipeline orchestration | Beginner | Competent | Competent | Proficient |
| 7.2 Containers and reproducibility | – | Beginner | Competent | Proficient |
| 8.1 Document control | Beginner | Beginner | Competent | Competent |

*Monitoring only* covers step 1 of AG-BIO-SOP-002, checking the pipeline status, which is also a DOP task. *Troubleshooting* covers investigating failures beyond a simple relaunch, and runs placed on hold after a control failure (steps 2 and 6). Sub-areas 6.4 and 7.1 are marked as fast-changing, with a validity period of 1 year.

```{rubric} Appendix 3: Example evidence item (illustrative)
:class: sx-sub
```

| Field | Entry |
| --- | --- |
| Sub-area | 7.1 Pipeline orchestration |
| Self-assessed level | Proficient |
| Type of evidence | Code and workflows |
| Link | Repository agnostos-relatedness, v1.0.0; validation report AG-BIO-VAL-002 |
| Evidence statement | I wrote a new Nextflow pipeline from scratch to compare consensus genomes and flag possible transmission clusters. I designed its structure and parameters, built eight modules with pinned containers, wrote configuration profiles for the cluster and for testing, and set up nf-test and continuous integration. I wrote the documentation, and the pipeline passed validation (AG-BIO-VAL-002) before going into use. |
| Reviewer's level | Expert |

A good evidence statement says what the member of staff did themselves, links to where it can be checked, and shows the features of a level. The reviewer judges the evidence rather than the self-assessment. Here the member of staff claimed Proficient, but writing a whole pipeline from scratch, together with leading a redesign of the main pipeline and teaching the team to build modules elsewhere in the submission, matches "innovates and leads" and "guides others" in the Expert description, so the reviewer raised the level.

::::
