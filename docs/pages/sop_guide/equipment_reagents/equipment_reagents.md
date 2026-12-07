(sop-guide-equipment-reagents)=

# Equipment & Reagents

:::{admonition} Pick one
:class: block-pick

Use **either** this section, for laboratory procedures, **or** {ref}`Resources & Tools <sop-guide-resources-tools>`, for desk-based procedures such as bioinformatics analysis.
:::

The 'Equipment & Reagents' section of an SOP should list all physical items required to perform the procedure, ensuring compliance with safety standards and proper preparation before starting.

Depending on the procedure, this may include:

- **Equipment:** Instruments or devices required (e.g., centrifuges, pipettes, PCR thermocyclers, sequencing platforms, etc.).
- **Consumables:** Reagents, kits, or materials consumed during the procedure.
- **Personal Protective Equipment (PPE):** Gloves, lab coats, goggles, or other safety gear.
- **Calibration/Validation Requirements:** Any checks or certifications needed before equipment use.
- **Storage Conditions:** Requirements for reagents or materials (e.g., refrigeration, light protection).
- **Waste Disposal:** Procedures for safe disposal of reagents, consumables, or contaminated materials.

---

:::{dropdown} {octicon}`inbox;1.2em;sd-mr-1` AG-01 · Sample receipt

```{include} example_sx01_receipt.md
```

:::

:::{dropdown} {octicon}`beaker;1.2em;sd-mr-1` AG-03 · Library preparation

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
