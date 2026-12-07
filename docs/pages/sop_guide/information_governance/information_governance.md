# Information Governance

:::{admonition} Optional
:class: block-optional

Include this section if the procedure needs it. It must be included where personally identifiable information (PII), or other sensitive information, is accessed, generated or stored.
:::

The 'Information Governance' section of an SOP should describe how information generated, accessed, or stored during a procedure is managed in compliance with institutional policies, legal requirements, and ethical standards. Depending on the procedure, this may include:

- **Data Protection & Privacy:** Specify how personal or sensitive data is handled in line with relevant regulations (e.g. GDPR in the UK/EU, HIPAA in the US etc).
- **Genetic Data Governance:** Define how genomic sequences, variant data, and metadata are stored, anonymised, and shared.
- **Confidentiality:** Define who has access to the information and how confidentiality is maintained.
- **Access Control:** State what permissions, accounts, or authentication are required to access data or systems.
- **Retention & Disposal:** Note any legal or policy requirements that apply to retaining or disposing of sensitive information. Retention periods and storage are described in the {ref}`Record Management <sop-guide-record-management>` section.
- **Audit & Traceability:** Describe how information use is logged, monitored, and traceable for compliance purposes.
- **Ethical Use:** Ensure information is used only for its intended purpose (e.g. surveillance, diagnostics, research) and in accordance with institutional policies.
- **Third-Party Systems:** Identify any external platforms or services used (e.g. NCBI).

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
