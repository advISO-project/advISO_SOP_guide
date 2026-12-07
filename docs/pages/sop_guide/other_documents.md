(other-documents)=
# Other controlled documents

```{admonition} In brief
:class: tip

- SOPs are only one type of controlled document. A laboratory also needs policies, work instructions, forms, lists and registers, validation and verification plans and reports, audit documents, and control of documents from outside the laboratory.
- Each type has a different job. Choosing the right one keeps SOPs focused on the procedure and makes the documents easier to keep up to date.
- Every controlled document, whatever its type, is indexed, reviewed, authorised, versioned and kept up to date in the same way as an SOP.
```

This guide focuses on SOPs, but an SOP rarely stands alone. It refers to the policy it carries out, the forms staff fill in while following it, the lists that say who may do what, and the manufacturer's instructions for the kit or software it uses.

[ISO 15189:2022](https://www.iso.org/standard/76677.html) (Management System Requirements, Control of Management System Documents) applies document control to all of these, including documents of external origin. It also separates *documents*, which say what should be done, from *records*, which show what was done. This page describes the main types of controlled document, what each is for, and how they fit together.

---

## Types of controlled document

Laboratories often picture their documents as a hierarchy. At the top, a few documents set out *why* and *what*. Further down, more numerous documents set out *how*, and at the base sit the records that show the work was done.

::::{grid} 1 2 2 2
:gutter: 2

:::{grid-item-card} {octicon}`law;1.4em;sd-mr-1` Policies
:class-card: card-accent accent-slate

**Code: POL.** States the laboratory's intentions and commitments on a topic, such as training, incident management or information governance, and who is accountable. A policy says *what* the laboratory will do, not *how*. It changes rarely and is usually authorised at senior level.

*Example: QMS-POL-003 Laboratory training policy.*
:::

:::{grid-item-card} {octicon}`book;1.4em;sd-mr-1` Quality manual
:class-card: card-accent accent-slate

**Code: MAN.** Describes the laboratory's management system as a whole and points to the policies and procedures that make it up. Not every laboratory keeps one, but it is a useful starting point for staff and assessors.
:::

:::{grid-item-card} {octicon}`list-ordered;1.4em;sd-mr-1` Standard operating procedures
:class-card: card-accent accent-blue

**Code: SOP.** Describes *how* a procedure is carried out from start to finish, who does it and how its quality is assured. The other pages of this guide cover SOPs.

*Example: AG-BIO-SOP-002 Agnostos sequencing bioinformatics analysis, results QC and release.*
:::

:::{grid-item-card} {octicon}`tools;1.4em;sd-mr-1` Work instructions
:class-card: card-accent accent-blue

**Code: WI.** Gives step-by-step detail for a single task within a procedure, such as operating an instrument, restoring data from backup or restarting a failed pipeline run. A work instruction keeps the SOP readable, and can be updated without changing it.

*Example: AG-BIO-WI-001 Restarting a failed Agnostos sequencing pipeline run.*
:::

:::{grid-item-card} {octicon}`checklist;1.4em;sd-mr-1` Forms, worksheets and logs
:class-card: card-accent accent-green

**Code: FRM.** A blank, controlled template that staff fill in while carrying out a procedure. The blank form is a controlled document. Once filled in, it becomes a record.

*Examples: AG-LAB-FRM-003 Illumina DNA Prep worksheet; AG-LAB-FRM-004 UDI indexing log.*
:::

:::{grid-item-card} {octicon}`people;1.4em;sd-mr-1` Lists and registers
:class-card: card-accent accent-green

**Code: LST.** Information that several SOPs rely on and that changes more often than the SOPs themselves, such as authorised signatories, approved software and reference databases, or equipment. Keeping it in a list means the SOPs don't need a new version each time it changes.

*Example: AG-CS-LST-001 Agnostos sequencing authorised signatory list.*
:::

:::{grid-item-card} {octicon}`verified;1.4em;sd-mr-1` Validation and verification
:class-card: card-accent accent-purple

**Code: VAL.** A validation or verification plan sets out how a method, pipeline or database will be shown to be fit for purpose, and is authorised *before* the work starts. The report presents the results and is authorised once the work is complete. A report is not revised like an SOP: a new pipeline release or database version gets its own verification report. See the [advISO Validation Guide](https://adviso-validation-guide.readthedocs.io/).

*Example: AG-LAB-VAL-003 Validation of Illumina DNA Prep for Agnostos sequencing.*
:::

:::{grid-item-card} {octicon}`search;1.4em;sd-mr-1` Audits
:class-card: card-accent accent-purple

**Controlled documents and records.** The audit programme, which sets out what will be audited and when, and the audit checklists are controlled documents, and behave like lists and forms. Completed audit reports and their findings are records. See the [advISO Audit Guide](https://adviso-audit-guide.readthedocs.io/).

*Example: QMS-LST-002 Internal audit programme.*
:::

:::{grid-item-card} {octicon}`globe;1.4em;sd-mr-1` External documents
:class-card: card-accent accent-orange

**Code: EXT, or kept in a separate register.** Documents the laboratory relies on but does not write, such as manufacturers' instructions for use, kit inserts, standards, national guidelines, and software or database documentation. The laboratory cannot change them, but it must control which version is in use.

*Example: the manufacturer's Illumina DNA Prep reference guide, for library preparation.*
:::

:::{grid-item-card} {octicon}`archive;1.4em;sd-mr-1` Records
:class-card: card-accent accent-orange

**Not a controlled document.** Evidence of what was done: completed forms, run logs, QC results, code review records, training records and issued reports. Records are not revised or versioned. They are kept unchanged, protected from loss and retained for the period set by the laboratory's retention policy.
:::

::::

Laboratories may use other types too, such as risk assessments or job aids posted beside an instrument. Whatever they are called, if staff rely on a document to do their work, it should be controlled.

---

## Choosing the right type

When writing an SOP, it is tempting to put everything in it. A long SOP is harder to follow, and harder to keep up to date, because every small change needs a new version. Move content out of the SOP when it fits better elsewhere:

- **Policy:** what the laboratory commits to, across many procedures.
- **SOP:** how a procedure is carried out from start to finish.
- **Work instruction:** detailed steps for one task, instrument or tool used within a procedure.
- **Form:** anything staff fill in or sign while carrying out the procedure.
- **List:** information several SOPs rely on that changes more often than they do, such as names, versions or equipment.
- **External document:** anything written by someone outside the laboratory.

The SOP then refers to each of these in its {doc}`Cross-references <cross_references/cross_references>`, so readers can find them.

:::{tip}
For bioinformatics, a list of approved software, pipeline releases and reference database versions is often more useful than naming every version in the SOP. The SOP refers to the list, and the list is updated each time a new version is verified and released. See {ref}`Versioning SOPs <sop-versioning>`.
:::

---

## Controlling other documents

Every controlled document follows the same lifecycle as an SOP (see {ref}`Developing and maintaining SOPs <sop-lifecycle>`). It is:

- **indexed** with a unique index, using its own document type code, such as AG-LAB-FRM-003 or AG-CS-LST-001;
- **reviewed and authorised** before it is used, by someone authorised for that area of work;
- **versioned**, with a change history, and shown with its index, version and date on every page;
- **listed in the document register**, with its owner and next review date;
- **withdrawn** when it is no longer needed, with a copy kept and its index retired.

A few points are specific to particular types:

- **Forms** are usually reviewed and authorised alongside the SOP that uses them. When a form changes, check that the SOP still describes it correctly. Staff should always fill in a copy of the current version, rather than reusing an old printed or saved copy.
- **Lists** change often, so a laboratory may allow a lighter review for them, such as authorisation by the document owner alone. The document control procedure should say so.
- **External documents** cannot be edited, so control means keeping a register of which version is in use, checking periodically for new versions, and assessing whether a new version affects any SOP or needs verification.
- **Validation and verification reports** are authorised once, when the work is complete. When a method, pipeline or database changes, a new report is written rather than the old one being revised, so each report stays a true account of what was tested.
- **Records** are controlled through the laboratory's record management procedure rather than document control. See {doc}`Record Management <record_management/record_management>`.

:::{dropdown} {octicon}`beaker;1.2em;sd-mr-1` Pathogen Agnostos example

Some of the documents that support Agnostos sequencing, by type.

| Type | Index | Title |
|---|---|---|
| Policy | QMS-POL-003 | Laboratory training policy |
| Policy | QMS-POL-005 | Incident management policy |
| SOP | AG-LAB-SOP-003 | Agnostos sequencing Illumina library preparation |
| SOP | BIO-SOP-004 | Pipeline code review |
| Work instruction | AG-BIO-WI-001 | Restarting a failed Agnostos sequencing pipeline run |
| Form | AG-PRE-FRM-001 | Agnostos sequencing request form |
| Form | AG-LAB-FRM-003 | Illumina DNA Prep worksheet |
| List | AG-CS-LST-001 | Agnostos sequencing authorised signatory list |
| List | BIO-LST-001 | Approved bioinformatics software and reference databases |
| Validation | AG-LAB-VAL-003 | Validation of Illumina DNA Prep for Agnostos sequencing |
| List | QMS-LST-002 | Internal audit programme |
| External | EXT-012 | Illumina DNA Prep reference guide |

Lab-wide documents, such as the policies, BIO-SOP-004 and BIO-LST-001, leave out the service prefix.
:::
