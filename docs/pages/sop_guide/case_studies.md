# Case study

To show how each building block looks in practice, every example SOP in this guide is drawn from a single fictional case study, introduced below:

(case-study-service-x)=
## Pathogen Agnostos
```{raw} html
<style>#case-study-service-x + h2 { position:absolute !important; width:1px; height:1px; padding:0; margin:-1px; overflow:hidden; clip:rect(0,0,0,0); white-space:nowrap; border:0; }</style>
<div class="px-intro">
  <img src="../../_static/images/agnostos_logo.svg" alt="Pathogen Agnostos: an advISO case study" class="px-intro-logo">
  <hr class="px-intro-divider">
  <div class="px-intro-story">
    <p>A few years ago, a pathogen known as Pathogen Agnostos began causing outbreaks of serious infection across the region. Treatment with Drug A brought the early outbreaks under control, but strains resistant to it soon began to spread, and some lineages were linked to clusters of cases that were hard to treat.</p>
    <p>Existing resistance testing took weeks, which was too slow to guide treatment or to track outbreaks as they unfolded. The regional laboratory was therefore asked to set up Agnostos sequencing, a new whole-genome sequencing service. It predicts resistance within days and assigns each sample to a lineage, so outbreaks can be followed in near real time.</p>
    <p>The laboratory is accredited to <a href="https://www.iso.org/standard/76677.html" target="_blank" rel="noopener">ISO 15189</a>, and the new service is to be brought within its scope of accreditation. That meant writing SOPs for every step, from the moment a sample arrives to the moment a report is released, many of them for procedures the laboratory had never documented before. This guide follows that work.</p>
  </div>
  <dl class="px-facts">
    <div><dt>The test</dt><dd>Whole-genome sequencing for resistance prediction and lineage assignment</dd></div>
    <div><dt>Platform</dt><dd>Illumina MiSeq i100</dd></div>
    <div><dt>Laboratory</dt><dd>Clinical pathogen genomics, accredited to ISO 15189</dd></div>
    <div><dt>Teams</dt><dd>Sample reception, wet laboratory, bioinformatics, clinical scientists</dd></div>
    <div><dt>Sample journey</dt><dd>Ten steps, from request to report</dd></div>
    <div><dt>Examples</dt><dd>Six SOPs, used throughout this guide</dd></div>
  </dl>
  <p class="px-intro-note">Pathogen Agnostos (from the Greek <em>agnostos</em>, “unknown”) and the Agnostos sequencing service are not real, but the procedures documented are loosely based on real procedures used within ISO-accredited laboratories.</p>
</div>
<style>
.px-intro { background:#E7F0F7; border-radius:12px; padding:20px 24px; margin:8px 0 24px; }
.px-intro-top { display:flex; align-items:center; gap:24px; }
.px-intro-logo { display:block; width:360px; max-width:85%; height:auto; margin:0; }
.px-intro-divider { border:none; border-top:4px solid #1D6492; margin:20px 0; }
.px-intro-lead { margin:0 !important; font-size:110%; line-height:1.5; }
.px-intro-story { margin-top:16px; padding-top:16px; }
.px-intro-story p { margin:0 0 10px; line-height:1.6; }
.px-facts { display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:10px; margin:14px 0 12px; }
.px-facts > div { background:#fff; border-radius:8px; padding:10px 12px; }
.px-facts dt { font-weight:700; font-size:80%; color:#1D6492; text-transform:uppercase; letter-spacing:.04em; margin:0 0 2px !important; padding:0 !important; background:none !important; border:0 !important; }
.px-facts dd { margin:0 !important; font-size:92%; line-height:1.4; }
.px-intro-note { margin:0 !important; font-size:90%; color:#555D6A; font-style:italic; }
@media (max-width:720px){ .px-facts { grid-template-columns:1fr 1fr; } .px-intro-top { flex-direction:column; align-items:flex-start; } }
</style>
```

Pathogen Agnostos is used across the advISO guide series, so the same laboratory, steps and documents appear in the [Audit Guide](https://adviso-audit-guide.readthedocs.io/), the [Competency Guide](https://adviso-competency-guide.readthedocs.io/) and the [Validation Guide](https://adviso-validation-guide.readthedocs.io/).

---

## The laboratory

Agnostos sequencing is run by a clinical pathogen genomics laboratory accredited to ISO 15189. Responsibility for the service is shared across four teams, supported by a quality team that runs the document control system.

::::{grid} 1 2 2 2
:gutter: 2

:::{grid-item-card} {octicon}`inbox;1.4em;sd-mr-1` Sample reception
:class-card: card-accent accent-purple
Receives requests and samples, checks them against the acceptance criteria and registers them in LIMS.
:::

:::{grid-item-card} {octicon}`beaker;1.4em;sd-mr-1` Wet laboratory
:class-card: card-accent accent-green
Extracts nucleic acid, prepares Illumina libraries, loads and runs the sequencer.
:::

:::{grid-item-card} {octicon}`cpu;1.4em;sd-mr-1` Bioinformatics
:class-card: card-accent accent-blue
Receives the sequence data, runs the analysis pipeline, checks results QC, and stores the data.
:::

:::{grid-item-card} {octicon}`person;1.4em;sd-mr-1` Clinical scientists
:class-card: card-accent accent-orange
Interpret the results in clinical context, and prepare and authorise the clinical report.
:::
::::

---

## The test at a glance

A clinician requests Agnostos sequencing to help decide how to treat a patient. The laboratory sequences the pathogen's genome using the Illumina MiSeq i100 platform, and a bioinformatics pipeline turns the raw reads into a consensus sequence, assigns a lineage, and predicts resistance. These are interpreted, authorised and returned to the requesting clinician as a clinical report (Figure 4).

```{figure} ../../_static/images/agnostos_overview.*
:alt: The Agnostos sequencing test in five stages - request from the clinician; sample receipt by sample reception; sequencing in the wet laboratory; analysis by bioinformatics; interpretation and reporting by the clinical scientists.
:width: 100%
:align: center

*Figure 4:* The Agnostos sequencing test in five stages, from the clinician's request to the clinical report.
```

---

## The sample journey

The sample journey is made up of ten steps, numbered AG-01 to AG-10 (Figure 5). Each change of column in the diagram is a handoff from one team to another.

```{figure} ../../_static/images/agnostos_sample_journey.*
:alt: Swimlane diagram of the ten Agnostos sequencing steps across sample reception, the wet laboratory, bioinformatics and clinical scientists, grouped into pre-examination, examination and post-examination phases.
:width: 100%
:align: center

*Figure 5:* The Agnostos sequencing sample journey. Each step is coloured by the team that owns it.
```

### What happens at each step

:::{dropdown} {octicon}`checklist;1.2em;sd-mr-1` AG-01 · Request and sample receipt
The request is checked, the sample is assessed against the acceptance criteria and it is registered in LIMS.
:::

:::{dropdown} {octicon}`beaker;1.2em;sd-mr-1` AG-02 · Nucleic acid extraction
Nucleic acid is extracted from the sample and quantified.
:::

:::{dropdown} {octicon}`beaker;1.2em;sd-mr-1` AG-03 · Library preparation
Illumina sequencing libraries are prepared and indexed.
:::

:::{dropdown} {octicon}`server;1.2em;sd-mr-1` AG-04 · Sequencing and run QC
The libraries are sequenced and the run is checked against run-level QC.
:::

:::{dropdown} {octicon}`download;1.2em;sd-mr-1` AG-05 · Sequence data receipt
FASTQ files are transferred to the bioinformatics cluster and checked for completeness and integrity.
:::

:::{dropdown} {octicon}`cpu;1.2em;sd-mr-1` AG-06 · Bioinformatics analysis
The pipeline runs read QC, assembly, variant calling, resistance prediction, lineage assignment and results QC, then produces an analytical report.
:::

:::{dropdown} {octicon}`search;1.2em;sd-mr-1` AG-07 · Interpretation
A clinical scientist interprets the results and drafts the clinical report.
:::

:::{dropdown} {octicon}`shield-check;1.2em;sd-mr-1` AG-08 · Authorisation
A second clinical scientist checks and authorises the report.
:::

:::{dropdown} {octicon}`mail;1.2em;sd-mr-1` AG-09 · Report release
The authorised report is released to the requesting clinician.
:::

:::{dropdown} {octicon}`database;1.2em;sd-mr-1` AG-10 · Storage and archival
Sequence data and results are stored and archived under the retention policy.
:::

---

## Beyond the sample journey

Not every procedure a laboratory must document follows a sample. As noted in the {doc}`introduction`, SOPs are also needed for procedures such as staff training, code review and validation. In Agnostos sequencing, bioinformatics in particular depends on accessory processes that keep the pipeline reliable. These need SOPs too. Examples include:

::::{grid} 2 3 3 3
:gutter: 2

:::{grid-item-card}
:class-card: card-accent accent-slate
:text-align: center
{octicon}`git-pull-request;2em`

Code review and release
:::

:::{grid-item-card}
:class-card: card-accent accent-slate
:text-align: center
{octicon}`verified;2em`

Validation and verification
:::

:::{grid-item-card}
:class-card: card-accent accent-slate
:text-align: center
{octicon}`git-compare;2em`

Change control
:::

:::{grid-item-card}
:class-card: card-accent accent-slate
:text-align: center
{octicon}`book;2em`

Reference resources
:::

:::{grid-item-card}
:class-card: card-accent accent-slate
:text-align: center
{octicon}`database;2em`

Backup and archival
:::

:::{grid-item-card}
:class-card: card-accent accent-slate
:text-align: center
{octicon}`mortar-board;2em`

Competency and training
:::
::::

---

## The example SOPs

Six of the laboratory's SOPs are used as examples throughout this guide: one from each team along the sample journey, and two for accessory processes that support it. On each building block page you can open the examples from the SOPs that use that section, to see how it is written for each type of procedure.

::::{grid} 1 2 3 3
:gutter: 2

:::{grid-item-card} {octicon}`inbox;1.4em;sd-mr-1` Sample receipt
:class-card: card-accent accent-purple
**AG-01**. Checking and registering requests and samples.
+++
AG-PRE-SOP-001 · Sample reception
:::

:::{grid-item-card} {octicon}`beaker;1.4em;sd-mr-1` Library preparation
:class-card: card-accent accent-green
**AG-03**. Preparing Illumina libraries from extracts.
+++
AG-LAB-SOP-003 · Wet laboratory
:::

:::{grid-item-card} {octicon}`cpu;1.4em;sd-mr-1` Bioinformatics analysis
:class-card: card-accent accent-blue
**AG-06**. Running the pipeline and checking results QC.
+++
AG-BIO-SOP-002 · Bioinformatics
:::

:::{grid-item-card} {octicon}`person;1.4em;sd-mr-1` Report authorisation
:class-card: card-accent accent-orange
**AG-08**. Checking and authorising the clinical report.
+++
AG-CS-SOP-002 · Clinical scientists
:::

:::{grid-item-card} {octicon}`git-pull-request;1.4em;sd-mr-1` Pipeline code review
:class-card: card-accent accent-slate
**Accessory**. Raising, making and reviewing code changes.
+++
BIO-SOP-004 · Bioinformatics
:::

:::{grid-item-card} {octicon}`mortar-board;1.4em;sd-mr-1` Staff training and competency
:class-card: card-accent accent-slate
**Accessory**. Assessing competency portfolios and authorising staff for each SOP.
+++
BIO-SOP-009 · Bioinformatics
:::
::::

Each example is written to the standard this guide recommends: a member of staff trained in the general skills, but new to the Agnostos sequencing laboratory, should be able to follow it without asking anyone.
