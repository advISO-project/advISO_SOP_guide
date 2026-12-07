# Definitions

:::{admonition} Optional
:class: block-optional

Include this section if the procedure needs it. For example, where the SOP uses technical terms, abbreviations or acronyms that users may not know.
:::

The 'Definitions' section of an SOP should include definitions of scientific, technical, and procedural terms used throughout the document. Providing clear definitions ensures that all staff members interpret terminology consistently and reduces the risk of misunderstanding. Definitions should also cover any abbreviations or acronyms that are specific to the SOP.

This section may include:

- **Technical and scientific terms:** Terms that a new member of staff may not know.
- **Abbreviations and acronyms:** e.g. LIMS, QC, FASTQ.
- **Terms with a local meaning:** Words such as "run", "batch" or "worklist" where the laboratory uses them in a particular way.
- **Shared glossary:** Where the organisation keeps a controlled glossary, refer to it rather than repeating its definitions.

:::{tip}
Present definitions as a table in alphabetical order, so they are easy to scan.
:::

---

:::{dropdown} {octicon}`inbox;1.2em;sd-mr-1` EX-01 · Sample receipt

```{include} example_sx01_receipt.md
```

:::

:::{dropdown} {octicon}`beaker;1.2em;sd-mr-1` EX-03 · Library preparation

```{include} example_sx03_library.md
```

:::

:::{dropdown} {octicon}`cpu;1.2em;sd-mr-1` EX-06 · Bioinformatics analysis

```{include} example_sx06_analysis.md
```

:::

:::{dropdown} {octicon}`person;1.2em;sd-mr-1` EX-08 · Report authorisation

```{include} example_sx08_authorisation.md
```

:::

:::{dropdown} {octicon}`git-pull-request;1.2em;sd-mr-1` Accessory · Pipeline code review

```{include} example_sx_code_review.md
```

:::

:::{dropdown} {octicon}`mortar-board;1.2em;sd-mr-1` Accessory · Staff training and competency

```{include} example_sx_training.md
```

:::

```{raw} html
<script>
  // Auto-close other dropdowns when one opens
  document.querySelectorAll('details').forEach((el) => {
    el.addEventListener('toggle', function () {
      if (el.open) {
        document.querySelectorAll('details').forEach((other) => {
          if (other !== el) {
            other.removeAttribute('open');
          }
        });
      }
    });
  });
</script>
```
