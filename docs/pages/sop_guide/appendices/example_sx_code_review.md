```{raw} html
<p class="sx-src"><svg class="sx-src-icon" viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path fill="currentColor" d="M2 1.75C2 .784 2.784 0 3.75 0h6.586c.464 0 .909.184 1.237.513l2.914 2.914c.329.328.513.773.513 1.237v9.586A1.75 1.75 0 0 1 13.25 16h-9.5A1.75 1.75 0 0 1 2 14.25Zm1.75-.25a.25.25 0 0 0-.25.25v12.5c0 .138.112.25.25.25h9.5a.25.25 0 0 0 .25-.25V6h-2.75A1.75 1.75 0 0 1 9 4.25V1.5Zm6.75.062V4.25c0 .138.112.25.25.25h2.688l-.011-.013-2.914-2.914-.013-.011Z"/></svg> Extract from <code>BIO-SOP-004</code> Pipeline code review <a class="sx-src-dl sx-dl-acc" href="../../../_static/downloads/BIO-SOP-004.pdf" target="_blank" rel="noopener">Full SOP (PDF)</a></p>
```

::::{container} sx-extract sx-acc

**Appendix**

```{rubric} Appendix 1: Developer checklist for a merge request
:class: sx-sub
```

Copy this checklist into the merge request description and complete every item.

- **Context.** What was changed and why, with a link to the issue. Which pipeline steps are affected, and whether results could change.
- **Proposed version change.** MAJOR, MINOR or PATCH, with a one-line reason.
- **Tests run.** The automated tests and the test dataset run, with their results and where the outputs are saved. Any edge cases not tested.
- **How to test.** The environment, test data location and command needed to repeat the tests, if not already in the README.
- **Tests for the Reviewer.** Any tests you want the Reviewer to run, with the expected result.
- **Areas to check.** Parts of the change you want the Reviewer to look at closely.
- **Checks.** Confirm that:
  - the change does what the issue asks;
  - the code follows the coding standards and is free of unnecessary duplication;
  - there are no hard-coded paths, credentials or patient data;
  - errors are handled and reported clearly;
  - dependencies are listed with their versions;
  - the README, CHANGELOG.md and any affected documentation are updated.

```{rubric} Appendix 2: Reviewer checklist for a merge request
:class: sx-sub
```

Copy this checklist into the summary review comment and complete every item.

- **Summary.** Two or three sentences on the change overall, including anything done well.
- **Required (R) and Suggested (S) improvements.** A list of every R and S comment, by number, with a link to each.
- **Tests run.** The tests you ran, the data and resource versions used, where the outputs are saved and whether the results were as expected.
- **Version change.** Whether you agree with the proposed MAJOR, MINOR or PATCH change. If you think results could change, the change is at least MINOR and needs verification under BIO-SOP-006.
- **Checks.** Confirm that:
  - the change does what the issue asks;
  - the code follows the coding standards and is readable;
  - there are no hard-coded paths, credentials or patient data;
  - errors are handled and reported clearly;
  - new or changed plots and tables are clear and correctly labelled;
  - the documentation matches the change.

::::
