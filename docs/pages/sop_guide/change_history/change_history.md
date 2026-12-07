# Change History

:::{admonition} Optional
:class: block-optional

Include this section if the laboratory/organisation does not use an electronic Quality Management System (eQMS) that records changes to controlled documents. **Recording of change history is a requirement under [ISO 15189:2022](https://www.iso.org/standard/76677.html) (Management System Requirements, Document Control).**
:::

The 'Change History' section of an SOP consists of a list of entries detailing the changes made since the publication of version 1 of a controlled document. Each entry should record:

- Whether the change was *minor* or *major*:
    - **Minor change:** Any minimal update that does not alter the meaning or intent of the SOP
      (e.g. typographical corrections, formatting adjustments, clarifications of wording).
    - **Major change:** Any substantive update that affects the procedure, responsibilities, or scope of the SOP.
- The **date of the change**.
- The **version implemented**.
- The **authorising person/role**.

For how changes are requested, reviewed and authorised, see {ref}`Developing and maintaining SOPs <sop-lifecycle>`.

:::{note}
Consider implementing a **threshold rule** for classifying changes. For example, if 10 minor change requests have been accumulated since the last major version, the next update must be classified as a *major change* and a new version number assigned.
:::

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
