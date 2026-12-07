# Introduction

```{admonition} In brief
:class: tip

- SOPs make sure tasks are carried out consistently and correctly, and are essential in regulated settings such as clinical laboratories.
- SOP templates were designed around wet-laboratory work, and do not fit bioinformatics pipelines or the many other procedures a modern laboratory needs to document.
- This guide offers a modular alternative, illustrated throughout with a worked case study.
```

---

## What is an SOP?

{ref}`Standard Operating Procedures (SOPs) <standard-operating-procedure-sop>` are detailed, written instructions that describe how to perform specific tasks or processes consistently and correctly. SOPs are essential for ensuring quality, accuracy, and reproducibility in various settings, particularly in regulated environments such as clinical laboratories.

The use of SOPs in clinical laboratories has traditionally focused on wet-laboratory procedures, where they provide step-by-step guidance for laboratory personnel to follow when performing diagnostic procedures. Examples of such procedures (within a public health context) could include, the culture and identification of *Mycobacterium tuberculosis* (TB) or the detection of HIV using serological assays. As such the evolution of SOPs has historically been closely tied to physical laboratory workflows.

---

## Why bioinformatics needs a different approach

As genomics becomes an ever more integral part of disease diagnostics and pathogen surveillance, there is an increasing need for SOPs tailored specifically to bioinformatics pipelines.

```{figure} ../../_static/images/sop_lab_vs_bioinf.svg
:align: center
:alt: A laboratory SOP describes physical steps, equipment and reagents, specimen handling and laboratory safety. A bioinformatics SOP describes digital workflows, software versions and dependencies, data management and the compute environment.
:width: 100%

*Figure 1:* What laboratory and bioinformatics SOPs typically need to describe.
```

Unlike laboratory SOPs, which focus on physical procedures and equipment, bioinformatics SOPs must describe digital workflows, computational tools, data management processes, and software dependencies. Consequently existing SOP structures and formats designed for wet-lab procedures may not be fully appropriate for documenting bioinformatics workflows.

---

## Other procedures need SOPs too

Existing SOP templates are also unsuited to the diverse range of other procedures that may require SOP documentation within a modern clinical laboratory setting. For example, SOPs may be needed to document:

::::{grid} 1 1 3 3
:gutter: 3

:::{grid-item-card} {octicon}`mortar-board;1.6em`
:text-align: center
:class-card: card-accent accent-green

**Staff training procedures**
:::

:::{grid-item-card} {octicon}`git-pull-request;1.6em`
:text-align: center
:class-card: card-accent accent-blue

**Code update and review procedures**
:::

:::{grid-item-card} {octicon}`checklist;1.6em`
:text-align: center
:class-card: card-accent accent-purple

**Verification and validation procedures**
:::

::::

---

## Where next

In the following pages we will introduce: 

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} {octicon}`stack;1.2em` A modular alternative to SOP writing
:link: modular_alternative
:link-type: doc
:class-card: card-accent accent-blue

How SOPs can be built from a standard set of building block sections, choosing only those each procedure needs.
:::

:::{grid-item-card} {octicon}`beaker;1.2em` Case study: Pathogen Agnostos
:link: case-study-service-x
:link-type: ref
:class-card: card-accent accent-green

A fictional pathogen followed from sample receipt to issuing an authorised report, used for the examples throughout this guide.
:::

::::
