# Roles & Responsibilities

:::{admonition} Required
:class: block-required

Include this section in every SOP.
:::

The 'Roles & Responsibilities' section of an SOP outlines the specific duties and accountability of individuals or teams involved in the execution, oversight, and authorisation of the procedure. Role titles (e.g. Bioinformatician, Lab Technician, Quality Manager, Head of Laboratory etc) should be used rather than individual names to ensure the SOP remains current even when staff change.

Depending on the procedure, this section should describe:

- **Roles involved:** Identify all personnel or teams responsible for performing, reviewing, or approving steps within the procedure.
- **Responsibilities:** Describe the specific duties for each role (e.g., performing laboratory procedures, data processing, quality control, result authorisation, report authorisation etc).

---

:::{dropdown} {octicon}`inbox;1.2em;sd-mr-1` PX-01 · Sample receipt

```{include} example_px01_receipt.md
```

:::

:::{dropdown} {octicon}`beaker;1.2em;sd-mr-1` PX-03 · Library preparation

```{include} example_px03_library.md
```

:::

:::{dropdown} {octicon}`cpu;1.2em;sd-mr-1` PX-06 · Bioinformatics analysis

```{include} example_px06_analysis.md
```

:::

:::{dropdown} {octicon}`person;1.2em;sd-mr-1` PX-08 · Report authorisation

```{include} example_px08_authorisation.md
```

:::

:::{dropdown} {octicon}`git-pull-request;1.2em;sd-mr-1` Accessory · Pipeline code review

```{include} example_px_code_review.md
```

:::

:::{dropdown} {octicon}`mortar-board;1.2em;sd-mr-1` Accessory · Staff training and competency

```{include} example_px_training.md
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
