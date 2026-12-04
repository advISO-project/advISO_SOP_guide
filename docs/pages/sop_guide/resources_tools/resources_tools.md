(sop-guide-resources-tools)=

# Resources & Tools

:::{admonition} Pick one
:class: block-pick

Use **either** this section, for desk-based procedures such as bioinformatics analysis, **or** {ref}`Equipment & Reagents <sop-guide-equipment-reagents>`, for laboratory procedures.
:::

The 'Resources & Tools' section of an SOP should list all resources and tools required to carry out the procedure. It ensures that users have access to the necessary infrastructure, information, and permissions before starting.

Depending on the procedure, this may include:

- **Software:** Applications, platforms, or tools required (e.g., computer software, analysis platforms, training systems etc).
- **Data & Information Sources:** Databases, datasets, records, or reference materials needed to complete the task.
- **Access Requirements:** Permissions, accounts, or network access necessary to use the resources.
- **Documentation & Guidance:** Manuals, policies, guidelines, or online references that support correct use of tools.
- **Hardware:** Computers, servers, workstations, or other devices required for the procedure.

---

:::{dropdown} {octicon}`inbox;1.2em;sd-mr-1` PX-01 · Sample receipt

```{include} example_px01_receipt.md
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
