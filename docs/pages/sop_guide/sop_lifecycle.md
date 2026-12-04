(sop-lifecycle)=
# Developing and maintaining SOPs

```{admonition} In brief
:class: tip

- An SOP is a controlled document. It is drafted, reviewed and authorised before it is put into use, and kept up to date for as long as it is in use.
- Every SOP needs a unique index, which stays the same across versions and is never reused.
- Once an SOP is in use, staff can raise a change request at any time when they notice it is incorrect. Changes may also be identified during a scheduled periodic review.
```

The building block pages describe what goes *inside* an SOP. This page covers the process *around* it: how an SOP is developed, how it is indexed, and how it is kept up to date.

[ISO 15189:2022](https://www.iso.org/standard/76677.html) (Management System Requirements, Document Control) requires that controlled documents are uniquely identified, reviewed and approved before they are issued, and reviewed periodically. Changes must be identified, and obsolete versions withdrawn from use. Most laboratories describe how they do this in their own document control procedure, often supported by an electronic Quality Management System (eQMS). Where one exists, follow it. This page sets out what it should cover.

---

## Developing an SOP

A new SOP, or a new version of an existing one, goes through the same three steps before it is put into use (Figure 1).

```{figure} ../../_static/images/sop_lifecycle.svg
:align: center
:alt: An SOP is drafted, reviewed and authorised, then put into use. Changes needed at review return it to draft. While in use, staff can raise a change request at any time when they notice the SOP is incorrect, and changes can also be identified at a scheduled periodic review. A change request leads to a new version being drafted. A periodic review that finds no changes are needed sets a new review date. A periodic review that finds the SOP is no longer needed withdraws it, with a copy archived and its index retired.
:width: 100%

*Figure 1:* The lifecycle of an SOP, from first draft through to withdrawal.
```

**Draft.** The author should be someone who performs the procedure, or who built it. For a bioinformatics pipeline this is usually a developer of the pipeline. Start from the {doc}`building blocks <modular_alternative>`, including only those the procedure needs. Before the draft goes for review, follow it step by step, exactly as written, to check nothing is missing.

**Review.** At least one person other than the author should review the draft. Ideally this includes someone who performs the procedure, to check it is accurate, and someone who does not, to check it can be followed without asking anyone. The reviewer should check that the SOP:

- matches the procedure as it was validated or verified;
- is consistent with the documents it cross-references;
- contains no steps, decisions or acceptance criteria that are left to the reader's judgement without guidance.

Review comments, and how each was resolved, should be recorded.

**Authorise.** The SOP is approved for use by someone authorised to do so for that area of work, such as a head of section or lead bioinformatician. The authoriser should not be the author. The authorisation date and version number are recorded, along with who authorised it.

**In use.** Once authorised, the new version is published in the document management system and the previous version is withdrawn at the same time, so that only one version is ever in use.

:::{dropdown} {octicon}`beaker;1.2em;sd-mr-1` Pathogen X example

When the Pathogen X laboratory wrote its pipeline code review SOP (PX-BIO-SOP-004):

- **Draft:** a bioinformatician who maintains the pipeline wrote the first draft, then followed it to review a real merge request.
- **Review:** a second bioinformatician checked it against the team's Git workflow, and a newly trained bioinformatician checked they could follow it unaided.
- **Authorise:** the lead bioinformatician authorised version 1.0.
- **In use:** version 1.0 was published in the eQMS.
:::

---

## Indexing SOPs

Every controlled document needs a unique **document index**. The index is how the document is referred to in cross-references, change history, audit findings and training records.

Throughout this guide we have used the following structure: a service prefix, an owning team, a document type and a sequential number (Figure 2).

```{figure} ../../_static/images/px_document_index.svg
:align: center
:alt: The Pathogen X document index PX-BIO-SOP-002 is made of four parts. PX is the service, BIO the owning team, SOP the document type and 002 the next free number for that team and document type.
:width: 100%

*Figure 2:* How the Pathogen X document index PX-BIO-SOP-002 is built.
```

This structure is for illustrative purposes. Other conventions are also okay, so long as the index is:

::::{grid} 1 2 2 2
:gutter: 2

:::{grid-item-card} {octicon}`key;1.6em`
:text-align: center
:class-card: card-accent accent-slate

**Unique**

No two documents share an index.
:::

:::{grid-item-card} {octicon}`lock;1.6em`
:text-align: center
:class-card: card-accent accent-slate

**Stable**

The index stays the same when a new version is authorised. Versions are tracked separately.
:::

:::{grid-item-card} {octicon}`circle-slash;1.6em`
:text-align: center
:class-card: card-accent accent-slate

**Never reused**

When an SOP is withdrawn, its index is retired with it.
:::

:::{grid-item-card} {octicon}`eye;1.6em`
:text-align: center
:class-card: card-accent accent-slate

**Meaningful**

A reader can tell from the index who owns the document and what type of document it is.
:::

::::

The laboratory should keep a **document register** listing every controlled document. In an eQMS this is usually built in. Without one, a register should record, for each document, its index and title, current version, owner, authoriser, date of authorisation and next review date. The register is what makes overdue reviews visible.

Each SOP should also show its index, version, date of authorisation and next review date on every page, usually in the header or footer, so a printed or downloaded copy can be checked against the register.

:::{dropdown} {octicon}`beaker;1.2em;sd-mr-1` Pathogen X example

An extract from the Pathogen X document register.

| Index | Title | Version | Owner | Next review |
|---|---|---|---|---|
| PX-PRE-SOP-001 | Pathogen X request and sample receipt | 1.2 | Sample reception lead | 03/2027 |
| PX-LAB-SOP-003 | Pathogen X Illumina library preparation | 2.0 | Wet laboratory lead | 09/2027 |
| PX-BIO-SOP-002 | Pathogen X bioinformatics analysis | 3.1 | Lead bioinformatician | 06/2027 |
| PX-BIO-SOP-004 | Pipeline code review | 1.0 | Lead bioinformatician | 01/2028 |
| PX-BIO-SOP-009 | Bioinformatics staff training and competency | 1.1 | Lead bioinformatician | 11/2027 |
| PX-CS-SOP-002 | Pathogen X report authorisation | 2.2 | Consultant clinical scientist | 04/2027 |
:::

---

## Keeping SOPs up to date

An SOP is only useful while it matches what staff actually do. SOPs are kept up to date through **change requests**, which can come about in two ways (Figure 1):

- **At any time:** staff raise a change request as soon as they notice an SOP is incorrect, out of date or unclear.
- **At periodic review:** the SOP is reviewed on a fixed schedule, whether or not anything has changed, and any changes identified are raised as change requests.

### Change requests

Anyone who uses an SOP should be able to raise a change request, and should do so as soon as they notice it is incorrect, rather than waiting for the next periodic review. Common reasons include:

- a new pipeline release, software version or reference database;
- a new kit, reagent or instrument;
- a non-conformity, incident or audit finding;
- a change to a standard, guideline or another controlled document;
- feedback from staff that a step is unclear or no longer reflects practice.

The request should say what needs to change and why. The document owner then assesses it, decides whether it is a *minor* or *major* change (see {doc}`Change History <change_history/change_history>`), and checks whether the change affects validation or any other documents. A new version is then drafted and goes back through review and authorisation, with an entry added to its change history.

:::{attention}
For bioinformatics procedures, the SOP and the code often change together. If a pipeline release changes how staff run the pipeline or check its results, the updated SOP should be authorised and put into use at the same time as the release is deployed. It should not follow afterwards.
:::

### Periodic review

Every SOP should have a review date, set by the laboratory's document control procedure. Many laboratories review SOPs every two years, and some review higher-risk procedures more often. At review, the owner checks that the SOP still reflects current practice, that its cross-references and definitions are current, and that it still meets current standards and guidance.

A review has one of three outcomes:

- **No changes needed.** The review is recorded and a new review date is set.
- **Changes identified.** A change request is raised and handled in the same way as one raised by staff.
- **No longer needed.** The procedure is no longer performed, so the SOP is withdrawn (see {ref}`withdrawing-an-sop`).

Overdue reviews are a common audit finding. Each SOP should have a named owner, and the register should flag reviews that are coming up.

(withdrawing-an-sop)=
### Withdrawing an SOP

When an SOP is withdrawn, usually as the outcome of a periodic review, or replaced by a new version, it should be removed from use straight away and marked as obsolete. A copy should be kept for the period set by the laboratory's retention policy, so that past work can be traced back to the procedure that was in use at the time. Its index is not reused.

:::{dropdown} {octicon}`beaker;1.2em;sd-mr-1` Pathogen X example

A new version of the resistance catalogue is released.

1. A bioinformatician raises a change request against PX-BIO-SOP-002, as the SOP's Resources and Tools section lists the catalogue version.
2. The lead bioinformatician assesses it. The catalogue update needs verifying before use, and the new version changes no steps in the procedure, so it is classed as a minor change.
3. Once the verification is complete, the pipeline release using the new catalogue is code reviewed under PX-BIO-SOP-004. At the same time, the SOP is updated from version 3.1 to 3.2.
4. A second bioinformatician reviews the SOP, the lead bioinformatician authorises it, and the release and SOP are put into use together.
5. The change is recorded in the SOP's change history.
:::
