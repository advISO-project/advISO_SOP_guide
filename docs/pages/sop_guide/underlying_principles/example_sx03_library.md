```{raw} html
<p class="sx-src"><svg class="sx-src-icon" viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path fill="currentColor" d="M2 1.75C2 .784 2.784 0 3.75 0h6.586c.464 0 .909.184 1.237.513l2.914 2.914c.329.328.513.773.513 1.237v9.586A1.75 1.75 0 0 1 13.25 16h-9.5A1.75 1.75 0 0 1 2 14.25Zm1.75-.25a.25.25 0 0 0-.25.25v12.5c0 .138.112.25.25.25h9.5a.25.25 0 0 0 .25-.25V6h-2.75A1.75 1.75 0 0 1 9 4.25V1.5Zm6.75.062V4.25c0 .138.112.25.25.25h2.688l-.011-.013-2.914-2.914-.013-.011Z"/></svg> Extract from <code>AG-LAB-SOP-003</code> Agnostos sequencing Illumina library preparation <a class="sx-src-dl sx-dl-lab" href="../../../_static/downloads/AG-LAB-SOP-003.pdf" target="_blank" rel="noopener">Full SOP (PDF)</a></p>
```

::::{container} sx-extract sx-lab

**Underlying Principles**

The Illumina DNA Prep kit uses bead-linked transposome chemistry. Transposomes bound to beads fragment the DNA and add Illumina adapters in one step, called tagmentation. Once the beads are saturated with DNA no further tagmentation occurs, which normalises the amount of library produced per sample. A limited-cycle PCR then amplifies the fragments and adds unique dual indexes, so that samples can be pooled and sequenced together (Figure 1).

```{figure} ../../../_static/images/bead_linked_chemistry.svg
:align: center
:width: 100%
:alt: Bead-linked tagmentation and PCR. A: transposomes tethered to a bead each hold a Read 1 and a Read 2 adapter; they cut the DNA and join one adapter to each new end, giving tagged fragments that stay on the bead. B: index primers bind the adapter ends, and each PCR cycle doubles the copies, adding index 2 and P5 to one end and index 1 and P7 to the other. C: the sequencing-ready fragment reads P5, index 2, Read 1 adapter, DNA insert, Read 2 adapter, index 1, P7.

*Figure 1:* Bead-linked transposome chemistry: (A) transposomes bound to beads cut the DNA and join adapter sequences to the new ends; (B) limited-cycle PCR amplifies the fragments and adds indexes and flow cell adapters; (C) the resulting sequencing-ready fragment.
```

::::
