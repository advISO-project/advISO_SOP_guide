# Procedure

:::{admonition} Required
:class: block-required

Include this section in every SOP.
:::

The 'Procedure' section of an SOP should provide a detailed, step-by-step description of how to carry out the specific tasks or processes outlined in the SOP. This section should be clear, concise, and easy to follow, ensuring that personnel can perform the procedure consistently and accurately.

The content of the procedure section will vary considerably depending on the nature of the SOP.

Whatever the procedure, it helps to:

- **Number the steps:** One action per step, in the order they are performed.
- **Start each step with a verb:** e.g. "Transfer", "Run", "Check".
- **State acceptance criteria:** The values or outcomes that must be met before moving on to the next step.
- **Include decision points:** What to do when a check fails or a result falls outside its limits, and who to escalate to.
- **Split long procedures:** Use sub-sections (e.g. set-up, running, checking results).
- **Use figures:** Flowcharts or screenshots, where they make a step easier to follow.

:::{tip}
A member of staff trained in the general skills, but new to the procedure, should be able to follow it without asking anyone.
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
