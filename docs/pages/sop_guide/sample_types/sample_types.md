(sop-guide-sample-types)=

# Specimen Type & Test Selection

:::{admonition} Pick one
:class: block-pick

Use **either** this section, where specimens are handled directly, such as laboratory procedures or sample reception, **or** {ref}`Data Type & Analysis Selection <sop-guide-data-types>`, where data is analysed or passes through a computational pipeline. If neither applies, leave both out.
:::

The 'Specimen Type & Test Selection' section of an SOP should describe the types of specimens for which the procedure has been validated. It must also outline the acceptance criteria that determine whether the specimen is suitable for analysis. In cases where multiple workflows or test options are available, this section should also provide clear criteria for selecting the appropriate test option.

Key points to cover include:

- **Validated specimen types:** List the specimen types that have been approved for use with the procedure (e.g. blood, urine, tissue, swabs, serum etc).
- **Acceptance criteria:** Define the minimum requirements for specimen quality, volume, labelling, and storage conditions to ensure sample integrity and confirm sample origin.
- **Test Selection:** Provide clear guidance on how to choose between different testing workflows or assays based on specimen type received or clinical indications.

---

:::{dropdown} {octicon}`inbox;1.2em;sd-mr-1` SX-01 · Sample receipt

```{include} example_sx01_receipt.md
```

:::

:::{dropdown} {octicon}`beaker;1.2em;sd-mr-1` SX-03 · Library preparation

```{include} example_sx03_library.md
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
