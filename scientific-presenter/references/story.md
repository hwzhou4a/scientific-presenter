# Story and language

## Match the field before planning

Start with the source’s research question and vocabulary. Keep biomedical detail for biomedical audiences. Use the following questions to identify the role of each item. Omit roles that do not apply.

| Question | Biomedical study | Computing or engineering study |
|---|---|---|
| What was studied? | Cohort, tissue, sample source | Dataset, workload, device or operating conditions |
| How was performance measured? | Assay, readout, units | Task, evaluation protocol, metric, units and whether higher is better |
| What varies independently? | Donor or experimental unit, with nested replicates | Independent test cases, sites or runs as justified by the design. Report seeds, folds and splits separately. |
| What changed? | Treatment, dose, timing | Model variant, component removed, parameter or load |
| What supports the comparison? | Positive and negative controls, reference group | Baseline for relative performance, ablation for component contribution, sanity check for a specific failure mode |

A baseline alone does not establish a positive or negative control. Never infer independent replication from the number of folds or seeds. For a clinical prediction paper, distinguish patient-level separation from variation across model runs.

## Choose a route through the evidence

**Computing paper.** Motivate the task and gap. Show the original architecture diagram and trace one input to its output. Establish dataset splits, metrics and baselines before the original benchmark table. Use the paper’s ablation panel to examine a component and examples to show failure cases. End with generalization limits. Skip unsupported steps. For a dense table, enlarge the key rows with headers, preserve the full table in backup and cite both views. Use the conference name and year when appropriate.

**Theory.** State the problem and assumptions, give the precise result, illustrate the key proof step with the source’s notation or diagram, then show a boundary case. Separate proof from empirical illustration.

**Discovery or method talk.** Open with the phenomenon and the measurement that is missing. Show why the existing approach falls short on the dimension that matters. State the criterion for success before showing a design. Follow the simplest validation with a control for the most plausible artifact. Move to more complex settings only when each setting answers a new question. Finish with the observation the method made possible.

**Comparative or multi-omics analysis.** Start with the cohort and timeline. Show which samples actually contribute to each assay and contrast. Establish the global distribution, place the focal feature in that distribution, then test concordance in matched material. Keep discovery, independent replication and sensitivity checks identifiable. Show disagreement in a matched view. A missing measurement does not establish absence. Distinguish transcript, protein, turnover and modification site. Do not infer activity from abundance alone.

**Journal club.** Define the paper's central claim and one competing explanation. Reorder panels into research questions when helpful, retaining figure letters and attribution. Before each pivotal result, identify the comparison, check or argument that would distinguish explanations. Mark author conclusions, presenter critique and proposed experiments separately. End with the most consequential unresolved test.

**Short update.** Lead with the decision or uncertainty from the last meeting. Briefly restore the design, show the new comparison and end with what can now be decided. Skip a full background section for a familiar audience.

## Connect one result to the next

- **Repeat a design when the comparison changes.** Suppose a team tests a sensor on the bench and then outdoors. Show the instrument and reference standard once. On returning to the diagram, keep their positions fixed and highlight the change in lighting. The next plot asks whether the calibration holds outdoors.
- **Use a limitation to motivate the next test.** Suppose a detector responds to a mixture. The first plot establishes detection. Ask “Which component produced the signal?” before showing the response to each component separately. If the data cannot separate them, keep that limitation visible.
- Rehearse the visible path, counting incremental reveals as speaking time. Keep alternate analyses and technical depth in backup unless they change the conclusion. A talk should still make sense in static export. Keep the complete state of each essential build.
- At the close, return to the opening question with a compact synthesis figure. Use solid links for demonstrated relationships and labeled dashed links for hypotheses, with no causal arrow for association. Keep a decisive caveat visible. Follow the conclusion with a visible closing slide. Unless the chosen layout specifies otherwise, center “Thanks for your attention!” in bold theme text with “Questions are welcomed” below it in smaller, regular muted text. Start with 48 pt and 24 pt on widescreen slides. Keep the two lines together near the center of a white canvas, without a tab or folio. Adapt both lines to the presentation language.

## Write the title after choosing the evidence

Use sentence case, a concrete subject and a specific verb. Move recurring context into the section tab and keep essential measurement details near the figure. Keep a qualifier in the title if removing it changes the claim. Preserve established gene symbols, species conventions and the user's language. Avoid vague emphasis, unexplained acronyms, and “significant” without a defined test.

Illustrative sequence only, assuming the corresponding data support each title.

| Role | Slide title | What the audience sees |
|---|---|---|
| Gap | Can the assay distinguish the two signals? | Overlapping responses in the original assay |
| Design | Two reporters measured in the same samples | Matched sample map and readout |
| Validation | Reporter A responds more strongly to X than to Y | Matched dose curves with uncertainty |
| Boundary | The responses overlap at low concentrations | Enlarged low range with original scale identified |
| Next test | Does the separation persist in tissue? | Tissue comparison and control |
| Answer | Only the high-dose responses separate in tissue | Overview with the supported range marked |

Prefer “Protein X was higher in chronic than acute samples” for independent groups. Reserve “rose” for observed change over time. Use “X tracks Y across samples” for association. Reserve “requires” for evidence testing necessity. If estimates are imprecise, use “The paired estimate remains uncertain” and show its interval. A difference in significance between groups cannot establish a difference between effects.

Example speaker note for a pooled association, assuming repeated donors. “The pooled trend could reflect differences between conditions. Each donor contributes repeated observations. We therefore examine the conditions separately and then compare paired changes.” Add the actual estimator, transformation, exclusions, source figure or dataset, and multiplicity correction where relevant.

## Plan two paths through one deck

Inspect which slides are hidden, any custom presentation sequences and any animations in the supplied file. Work in presentation order. A hidden slide is still in the file and available to recipients. Never treat hiding as redaction.

- Keep the shortest coherent argument visible. Include the decisive control, negative result, alternative explanation and caveat wherever they constrain the claim. Never shorten a talk by hiding contradictory evidence.
- Place a brief optional control, method detail or alternate build immediately after the result it explains, hidden in place. Record the optional detour and the return point in presenter notes when useful. A branch must rejoin the same next visible slide without a verbal repair.
- Keep longer technical sequences, tangential background and likely Q&A after the closing slide, grouped by question. Label backup pages A1, A2 and so on and give the presenter a compact lookup in the closing notes. Preserve supplied hidden material unless removal is requested.
- Use native hidden-slide flags. For a format that cannot skip pages, supply the live sequence separately from backup. Count only shown slides in visible folios. After reordering, check links, builds, notes and slide numbers. Read the talk once skipping every hidden page and once with each detour. Confirm no definition or necessary design step disappeared.

## Introduce terms without interrupting the result

Track first **visible** use, including terms inside the evidence that the audience must read. Expand an unfamiliar, recurring or ambiguous abbreviation once where the audience first needs it. Use the full name alone for a one-off term. Leave familiar units and standard gene symbols intact. Verify expansions against the source and distinguish domain-specific meanings, including genes, proteins, assays and readouts in biomedicine.

Prefer a single short expansion such as “NK, natural killer” near the figure. Omit the subtitle if the slide reads clearly without it. If the title becomes crowded, keep the short form in the figure and put its expansion in a quiet aligned caption. Limit this to one or two terms per view. Use readable muted text and leave a gap before the citation. Move incidental reagents, full chemical names and extended glossaries to notes. Do not make a reader decode an essential abbreviation from notes alone. Reintroduce a term on a standalone backup page or after a long gap if needed. Check spelling, Greek letters and capitalization in titles, figure keys and notes together.
