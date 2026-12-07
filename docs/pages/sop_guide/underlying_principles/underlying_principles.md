# Underlying Principles

:::{admonition} Optional
:class: block-optional

Include this section if the procedure needs it. For example, where background on the method or technology helps users understand the procedure.
:::

The 'Underlying Principles' section of an SOP can be used to provide background information of relevance to the procedure being documented. It helps users understand why each step is carried out, not just how, so they can recognise when something has gone wrong.

This section may include:

- **Scientific basis:** The principle the method relies on (e.g. how a library preparation chemistry works, or how reads are assembled and variants called).
- **Workflow overview:** A summary of the main stages of the procedure, ideally with a diagram, before the detail given in the Procedure section.
- **Key assumptions:** Any assumptions the method relies on (e.g. that the reference genome is representative, or a minimum read depth).
- **Supporting evidence:** References to the literature, guidelines or validation work the method is based on.

---

:::{dropdown} {octicon}`beaker;1.2em;sd-mr-1` EX-03 · Library preparation

```{include} example_sx03_library.md
```

:::

:::{dropdown} {octicon}`cpu;1.2em;sd-mr-1` EX-06 · Bioinformatics analysis

```{include} example_sx06_analysis.md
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
