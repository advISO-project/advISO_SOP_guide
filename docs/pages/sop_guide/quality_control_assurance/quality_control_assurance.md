# Quality Control & Verification

:::{admonition} Optional
:class: block-optional

Include this section if the procedure needs it. For example, where quality control measures or verification steps are used to check the procedure's results.
:::

The 'Quality Control & Verification' section of an SOP should outline the quality control (QC) measures and verification steps implemented to ensure the accuracy, reliability, and reproducibility of the procedure described in the SOP. Clear documentation of QC practices helps maintain confidence in results and supports compliance with regulatory and accreditation standards.

This section may include:

- **Control Samples:** Use positive and negative controls, as well as samples of known characteristics (e.g. variant types, resistance markers, reference strains) to verify that the procedure consistently produces expected results.
- **Internal Quality Assurance (IQA) and External Quality Assurance (EQA):** Document participation in internal QC programs (e.g. repeatability checks, peer review of results) and external proficiency testing schemes to benchmark performance against other laboratories or organisations.
- **Software and Code Verification:** For computational workflows, include measures such as code review, unit testing, and continuous integration (CI) testing to ensure reproducibility, detect errors early, and maintain compatibility across versions.
- **Verification Procedures:** Outline the steps taken to verify the pipeline's performance.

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
