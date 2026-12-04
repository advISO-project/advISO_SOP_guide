# Scope

:::{admonition} Required
:class: block-required

Include this section in every SOP.
:::

The 'Scope' section of an SOP should define the boundaries of the {ref}`procedure <procedure>` i.e. what it covers, what it excludes, and who it applies to. It ensures that users understand the exact context and applicability of the procedure, helping to prevent misuse or misinterpretation.

Depending on the type of procedure being documented, the scope may include:

- **Types of data or samples:** The specific data formats, sample types, equipment, or materials the procedure is designed for.
- **Technologies and methods:** The platforms, tools, or methodologies the procedure applies to.
- **Personnel:** The roles or individuals authorised to perform or oversee the procedure.
- **Limitations:** Any exclusions, constraints, or unsupported scenarios users should be aware of.

---

:::{dropdown} {octicon}`inbox;1.2em;sd-mr-1` SX-01 · Sample receipt

```{include} example_sx01_receipt.md
```

:::

:::{dropdown} {octicon}`beaker;1.2em;sd-mr-1` SX-03 · Library preparation

```{include} example_sx03_library.md
```

:::

:::{dropdown} {octicon}`cpu;1.2em;sd-mr-1` SX-06 · Bioinformatics analysis

```{include} example_sx06_analysis.md
```

:::

:::{dropdown} {octicon}`person;1.2em;sd-mr-1` SX-08 · Report authorisation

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
