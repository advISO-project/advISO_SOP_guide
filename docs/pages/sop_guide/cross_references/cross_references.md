# Cross-References

:::{admonition} Required
:class: block-required

Include this section in every SOP.
:::

The 'Cross-References' section of an SOP should list other controlled documents that support or relate to the procedure. Cross-references ensure that users can easily identify associated SOPs, validation documents, and equipment instructions necessary for performing the procedure correctly.

Depending on the procedure, cross-references may include:

- **Associated SOPs:** Related procedures that describe upstream or downstream processes, such as wet-lab procedures or reporting workflows.
- **Validation and verification documents:** References to documents establishing the analytical performance, accuracy, and reproducibility of the pipeline or procedure.
- **Equipment or instrument SOPs:** Instructions for using specific laboratory instruments or software platforms required for the procedure.
- **Guidelines and standards:** Relevant internal or external guidelines, such as laboratory standards, regulatory requirements, or best practice documents.

:::{attention}
If the organisation does not have an electronic Quality Management System (eQMS), cross-references should include version numbers and revision dates to ensure users access the correct version.
:::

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
