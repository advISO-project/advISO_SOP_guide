# Health & Safety

:::{admonition} Required
:class: block-required

Include this section in every SOP.
:::

The 'Health & Safety' section of an SOP should outline any health and safety requirements relevant to the procedure. It ensures compliance with institutional policies, legal regulations, and best practices for safe working environments.

Depending on the procedure being documented, this may include:

- **Chemical or Biological Hazards:** Risks associated with handling hazardous substances, biological materials, or infectious agents.
- **Physical Hazards:** Risks from equipment use, manual handling, noise, or temperature extremes.
- **Ergonomic Considerations:** Safe workstation setup, posture, and repetitive strain prevention (particularly relevant for computer-based procedures).
- **Safety Training:** Any mandatory safety training or certifications required before performing the procedure (e.g. biological safety, chemical handling, fire safety). Other training should be described in the {ref}`Training Requirements <sop-guide-training-requirements>` section.
- **Emergency Protocols:** Steps to follow in case of accidents, spills, or exposure incidents.
- **Risk Assessments:** References to relevant institutional risk assessments and applicable national regulations (e.g., COSHH in the UK, OSHA in the US, REACH in the EU etc).

:::{note}
Even procedures that appear low-risk (e.g. administrative or computational tasks) will at a minimum still need to consider the safe use of display screen equipment and desk ergonomics.
:::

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
