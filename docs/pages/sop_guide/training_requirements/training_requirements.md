(sop-guide-training-requirements)=

# Training Requirements

:::{admonition} Optional
:class: block-optional

Include this section if the procedure needs it. For example, where staff need specific knowledge, skills or qualifications before they perform the procedure.
:::

The 'Training Requirements' section of an SOP outlines what knowledge, skills, qualifications, or resources a person must have before they are allowed to perform the procedure. Its purpose is to ensure that only properly prepared individuals carry out the task, which protects quality, safety, and consistency.

This section may include:

- **Prerequisites:** Qualifications or prior training needed before starting (e.g. a relevant degree, or completion of the laboratory induction).
- **Training materials:** Documents, courses or datasets used to train staff in the procedure.
- **Competency assessment:** How competency is assessed and signed off before staff work unsupervised, and how often it is reassessed.
- **Training records:** Where training and competency records are kept.

For more on assessing and recording competency, see the [advISO Competency Guide](https://adviso-competency-guide.readthedocs.io/).

---

:::{dropdown} {octicon}`inbox;1.2em;sd-mr-1` AG-01 · Sample receipt

```{include} example_sx01_receipt.md
```

:::

:::{dropdown} {octicon}`beaker;1.2em;sd-mr-1` AG-03 · Library preparation

```{include} example_sx03_library.md
```

:::

:::{dropdown} {octicon}`cpu;1.2em;sd-mr-1` AG-06 · Bioinformatics analysis

```{include} example_sx06_analysis.md
```

:::

:::{dropdown} {octicon}`person;1.2em;sd-mr-1` AG-08 · Report authorisation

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
