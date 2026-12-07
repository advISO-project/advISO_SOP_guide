(sop-guide-record-management)=

# Record Management

:::{admonition} Optional
:class: block-optional

Include this section if the procedure needs it. It should be included where records are generated during the procedure.
:::

The 'Record Management' section of an SOP should describe the records produced by the procedure and how they are created, reviewed, stored and retained. Example records may include run logs, pipeline execution reports, audit logs, training logs and approval forms.

This section may include:

- **Records produced:** Which records the procedure generates, and where each is created (e.g. LIMS, eQMS, pipeline output).
- **Review and authorisation:** How records are checked and, where needed, signed off.
- **Storage and retention:** Where records and data are stored, how long they are kept, and how they are securely disposed of.
- **Traceability:** How records link back to the sample, run, software versions or staff involved.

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
