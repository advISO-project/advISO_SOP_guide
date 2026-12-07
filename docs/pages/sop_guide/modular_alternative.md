(sop-guide-modular-approach)=
# A modular alternative to SOP writing

```{admonition} In brief
:class: tip

- Every SOP is built from the same set of 21 building block sections.
- Some blocks are required in every SOP, some come in pairs where you pick the one that fits, and the rest are optional.
- Blocks that are not relevant to a procedure are left out.
```

Defining a single SOP structure that will work well for all possible applications within a laboratory can be challenging. As outlined in the {doc}`introduction`, SOPs detailing wet-lab procedures will have very different requirements and content compared to those describing bioinformatics workflows, training procedures, verification and validation processes, or the myriad of other processes that may require SOP documentation. Likewise, defining a universal SOP template that fits all organisations is impractical due to variations in organisational structure, regulatory environments, and specific operational needs. Creating a one-size-fits-all SOP template would therefore lead to sections that are irrelevant or redundant for certain types of procedures, making the SOP cumbersome and difficult to use.

---

## The building blocks

To overcome these challenges, we propose a modular approach to SOP writing (Figure 2). This approach recognises that while certain sections are universally applicable across most SOPs (e.g., Purpose, Scope, Roles & Responsibilities), other sections may only be relevant for specific types of procedures (e.g., Data Type & Analysis Selection for bioinformatics pipelines, Equipment & Reagents for laboratory protocols). Each building block represents a distinct section of an SOP, and blocks always appear in the same order, so that SOPs remain consistent in structure regardless of the procedure they describe.

```{figure} ../../_static/images/SOP_building_blocks.*
:align: center
:alt: The 21 SOP building blocks, in the order they appear in an SOP and coloured by type. Required blocks are included in every SOP; for pick-one pairs, the block that fits is used, or neither; optional blocks are included if the procedure needs them.
:width: 75%

*Figure 2:* The SOP "building blocks". Required blocks are included in every SOP. For pick-one pairs, use the block that fits the procedure being documented, or neither if the pair is not relevant. Optional blocks are included only where the procedure needs them.
```

---

## Building an SOP from the blocks

Using these building blocks, organisations can tailor the SOP structure to suit the specific needs of each procedure while maintaining consistency in format and style across all SOPs. Users of our approach will need to select building block sections that are relevant to the procedure being documented, allowing organisations to create SOPs that are better fit for purpose (Figure 3). In practice, this means:

1. Starting with the required blocks.
2. Choosing one block from each pick-one pair that applies (for example, Equipment & Reagents for a laboratory procedure, or Resources & Tools for a bioinformatics procedure).
3. Adding any optional blocks the procedure needs, and leaving out any that are not relevant.

```{figure} ../../_static/images/SOP_example_structures.*
:align: center
:alt: Example SOP structures for a laboratory procedure and a bioinformatics procedure. Each stack shows the blocks used, with the blocks that are not relevant shown pale beneath it.
:width: 75%

*Figure 3:* Example SOP structures for (A) a laboratory procedure and (B) a bioinformatics procedure. Blocks that are not relevant to each procedure, and so are left out, are shown beneath its stack.
```

Detailed writing guidance for each block is given in {ref}`SOP building blocks <sop-building-blocks>`, and a blank SOP template is available in {ref}`Putting it into practice <putting-into-practice>`.
