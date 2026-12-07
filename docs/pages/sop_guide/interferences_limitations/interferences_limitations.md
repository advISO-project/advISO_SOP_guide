# Interferences & Limitations

:::{admonition} Optional
:class: block-optional

Include this section if the procedure needs it. For example, where known factors could affect the reliability, accuracy or applicability of the procedure.
:::

The 'Interferences & Limitations' section of an SOP should outline any factors that may affect the reliability, accuracy, or applicability of the procedure. Identifying interferences and limitations helps ensure that results are interpreted correctly and that the procedure is used within its validated scope.

This section may include:

- **Detection or Performance Limits:** Define the boundaries of the procedure’s capability (e.g. sensitivity, specificity, minimum/maximum measurable values, or operational thresholds).
- **Interfering Factors:** List any substances, conditions, or external influences that may compromise performance. Examples include contaminants, environmental conditions, equipment variability, or data quality issues.
- **Dependencies:** Note any reliance on tools, equipment, software, reagents, or personnel expertise that could introduce limitations or compatibility concerns.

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
