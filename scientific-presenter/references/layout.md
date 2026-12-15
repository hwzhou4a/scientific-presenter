# Layout and figures

## Set the frame once

For layout references, follow the [template guide](templates.md) first. For unspecified geometry, use the coordinates below as starting points on a 1280 × 720 canvas. The origin is the upper left. Scale the layout proportionally for other sizes and preserve the aspect ratio of the selected layout template. Font sizes are in points for a conventional widescreen slide.

[View the two-panel example](two-panel.png). Both plots have the same axis limits and their horizontal axes sit at y = 548. The section label and title share a left margin. The shared legend sits above the data, with the source below. The dashed line indicates perfect agreement (y = x), independent of the sample points. This example uses synthetic measurements to demonstrate layout. Never present its numbers or findings as evidence.

| Element | Position and treatment |
|---|---|
| Section tab | Flush top left, about 60 high, 24 horizontal padding. Use the shortest stable chapter name. Keep width fixed within chapter. Use the topic alone on supplementary slides. Hidden status and distinct numbering already identify their role. White semibold text on the dark anchor. |
| Title | Left 26, top 66, width up to 1228. Aim for one line at 23–28 pt. Shorten before wrapping. If two lines are essential, move the whole plot row down together. |
| Context | Omit by default. Keep only a necessary contrast, sample identifier, caveat or first-use expansion. Move the rest to notes. |
| Evidence | Typically x 38–1242, y 154–615. Recover unused context or footer space for the figure. Align internal axes or specimen areas, allowing for unequal image margins. |
| Footer | Align citations to the associated figure. Reserve the lower right for the folio, clear of citations. |

Use one familiar sans serif such as Arial, regular and semibold or bold. Start at 16–19 pt for panel headings, 13–16 pt for data labels and context, 14 pt for figure credits. Increase for a lecture hall. Test the final size after chart scaling. Use a compatible CJK font when needed. Keep minus signs, Greek letters and superscripts intact. Align decimal places and use precision justified by the measurement.

Apply the [Apple layout guidance](https://developer.apple.com/design/human-interface-guidelines/layout) through hierarchy, alignment and space. Let the eye land first on the finding and then on the relevant marks. Leave about twice as much space between groups as between a label and its plot. Align optically after trimming empty image margins. Remove decorative rules, shadows, rounded containers and repeated logos. A white gap can separate panels. Leave the space around a single important result open.

## Arrange by the task of the viewer

- **Opening.** One legible research question or topic, presenter and affiliation, optionally one meaningful specimen or readout. Keep a quiet area for the title.
- **Biomedical design.** Introduce recurring abbreviations beside their full names on the first design overview. Distinguish the population, intervention and outcome so readers can follow later shorthand. Read left to right from source to groups to time points to assay. Align shared harvests vertically. Mark pairing, independent n and missing branches. Carry the same group order and labels into the plots.
- **One result.** One large source panel, table or plot with a direct label. For context plus evidence, give a schematic about one third and the decisive readout two thirds. If setup needs its own explanation, put it on the previous slide.
- **Paired views.** For equal comparisons use two 586-wide panels at x 38 and 656. Match axis limits, baseline, ticks and categorical order where measures are comparable. Explicitly mark different units or scales. Keep a shared legend in a stable location.
- **Several conditions.** Three columns at x 38, 448 and 858, each 384 wide. Prefer one row for a talk. Add a second row only if labels and observations remain legible. Repeat panel titles and stats in fixed bands. Split by assay or comparison before shrinking.
- **Reveals.** Follow [When to reveal a panel](#when-to-reveal-a-panel).
- **Numbering.** Count visible slides consecutively, respecting any unnumbered cover. Hidden slides must not introduce gaps. Keep backup numbers distinct, for example A1. Recheck after reorder or export.

## Place original evidence

Extract a complete panel with its identifier, shared legend, units, scale bars, footnotes and relevant comparison. Check the crop against the rendered source page for lost vector layers, text or symbols. Prefer a tight crop over a full page. Split dense tables by coherent rows or columns with headers and footnotes repeated. Retain the full table in the deck. Keep architecture arrows, module names and input/output examples together. Place a short credit beneath the evidence and record the page and panel in notes. Annotate beside the original without covering marks.

## Nature-inspired plots for projection

The following plot rules apply to newly made or explicitly revised graphics. Keep original figures intact.

Adapt [Nature’s figure specifications](https://research-figure-guide.nature.com/figures/preparing-figures-our-specifications/) to the viewing distance. The dimensions below are starting points for a widescreen talk. Journal submission sizes are separate.

- Use white plot interiors, dark sans-serif labels, visible axis lines and short outward ticks. Include units in parentheses when applicable. Start with 1–1.25 pt strokes, 4–5 pt ticks and 14–16 pt tick labels. Check the actual exported size beside the other plots. Keep only the spines needed to read the scale. Remove chart frames, background grids, shadows, gradients and redundant in-chart titles.
- Give every dot a visible edge, including points over bars, paired observations, fitted lines and summary markers. Use an opaque edge darker than the fill for every filled point and matching legend symbol. Keep the outline darker even for deep colors. Reserve enough tonal range below the darkest fill for a distinct edge. Check that touching points remain distinct at projection size and that small markers retain visible interiors.
- Use the theme’s scientific primary hue for the focal estimate. For a comparator, use an open marker or pale fill with a darker outline from the agreed [combination](color.md). Keep type dark. Make model identity readable in grayscale through position and direct labels. Reserve vermilion and teal for explicit directional coding. Adjustment alone does not make an estimate primary.
- Apply [mark outlines](color.md#mark-outlines) to new bars and selectively to thick strokes. Check the shortest bar, tightest gap and legend at projection size.
- For grouped bars, leave a visible gap within each pair and a larger gap between groups. Start with an inner gap of about half a bar width and an outer gap of 1–2 bar widths. Use a zero baseline. For measurements with replicates, show individual observations and a defined summary or interval. Model estimates are not replicates.
- For a small number of estimates, align each estimate and any reported *P* or *q* value with its mark. Keep a common precision for comparable estimates, preserve reported statistical precision, and avoid adding a second summary of an existing table. Keep the model definition and source in notes. Use a shared, compact key only when direct labels crowd the marks.
- For hazard ratios, odds ratios and risk ratios, show the null at 1. Prefer a point and interval plot on a log scale when confidence intervals are available. If the user wants bars, use a linear scale from zero, give the largest estimate and the null room, and mark 1 with a fine dashed line. Never derive error bars from rounded *P* values or invent sample points. State missing uncertainty in notes or visibly if essential.
- For biomedical hazard ratios displayed as bars across markers, outcomes or subgroups, group horizontal bars by marker. Place the model names immediately left of their bars and align the hazard ratios and *P* values in two narrow columns on the right. Use one shared numeric axis. When the user supplied a table, preserve it by default. Match its row order, omit duplicate numeric columns, and align mark centers with the corresponding values. If the pair cannot fit legibly, propose a linked full-size table slide during flow review. Replace or remove the source only at the user’s request. Keep estimates and labels linked to the same source rows when sorting. Use the appropriate null for each effect scale, such as zero for differences and one for ratios. For other plot types, carry over the typography, contrast and alignment while choosing the marks appropriate for the evidence.
- For editable output, retain the underlying data, including statistical labels when available. Align the middle of each text row with its bar or point in the final render. If separate text or reference lines are required, verify them against the chart after export and tell the user what must be updated manually when data change.
- Inspect the exported chart against its neighbors. Confirm no marks touch by accident, the null stays visible near estimates close to 1, and the keys agree with the underlying data. Preserve published evidence regardless of data availability.

## Plot decisions for new analyses

- Show raw observations where available. Connect only matched units. Describe summary, interval type, replication structure (biological versus technical in biomedical studies) and any exclusions. Use a zero baseline for magnitude bars. Show ratios against 1 and log differences against 0. Distinguish missing values from zeros.
- For correlations, plot actual observations and a fitted line over the observed range when estimable. Label each panel with n, Pearson r or Spearman ρ as appropriate, and the valid p or q. Identify a descriptive fit if it differs from the estimator. Separate pooled observations, within-condition estimates and within-unit changes (such as paired donors). Name the subtraction order on both change axes. Count independent units as well as observations. Do not assign an independent-sample p to repeated observations. Mark descriptive-only or unavailable tests explicitly.
- For volcano plots show the contrast and sign on x, the actual transformed p or q on y, and only thresholds used. When y uses p and calls use q, avoid drawing a q threshold on the p scale. Show paired estimates first when pairing is the primary design. When an effect appears only in an analysis that ignores pairing, use lighter open symbols and explain that distinction in the legend. Do not assign direction to untested points.
- For heatmaps center a signed scale on the null, share comparable ranges, label transformations and use an explicit missing key. For microscopy retain scale bars, channel identities and matched display settings. Preserve original data colors and pixel geometry. Pair representative fields with quantification when available.
- Place focal labels first, then meaningful outliers. Reserve space around the marks. Route short leaders to the correct point without crossing text or other marks. Inspect the densest areas at actual size. Move labels to an outer rail or use a linked detail panel if needed. Never remove observations to make room.
- For native charts, keep fitted lines as separate series, preserve numeric x spacing and verify series ranges. Follow the format decision in SKILL.md.

## Check what the audience must read

At the intended viewing size, read the smallest essential tick, legend, panel label, unit and statistic without zooming. Check embedded artwork as well as editable type. On a conventional widescreen slide aim for an apparent 14–16 pt for key labels, larger for a large room. Compare to live type at the same zoom. Pixel resolution alone cannot make a small label readable.

If a label fails, remove unused margins and redundant explanation first. Enlarge the decisive view or split by question while keeping essential comparisons together. For a dense original, pair a faithful enlarged detail with the complete credited source in backup, preserving relevant keys, axes, scale bars, units and context. Alternatively set a few verified labels in editable type or replot verified values when allowed. Never extrapolate missing characters. If the source itself is blurry, request a sharper copy or flag the limitation.

Keep an overview at a smaller scale only when the audience needs its pattern alone. Make every detail you expect them to read accessible on the live path. Do not rely on presenter zoom. Restore alignment and compare adjacent slides after resizing. Allow purposeful scale changes when uniform size would obscure evidence.

## Keep related slides visually continuous

Set a reference slide per comparison. Record group names, order, hue, marker, line, secondary tint, units, axis range and tick interval once. Keep these stable across plots, diagrams, legends, tables, notes, workbooks and backup. Keep related contrasts in the same family. Distinguish conditions from directions of change. Preserve published encodings and add a local key if they conflict with the surrounding deck.

Compare the preceding, current and following slides at the same zoom. Measure the internal plot height, apparent tick text, marks, scale bars, main baselines and occupied evidence area. Treat a conspicuous size jump as a review prompt. Keep a single panel near the established scale with breathing room or meaningful context. Split an overloaded grid at a scientific boundary, share repeated keys or move secondary views to backup before shrinking. Combine sparse slides only if they answer one question. Preserve useful emphasis and explain necessary changes of scale. Check live and backup sequences separately.

Use [figure credits](citations.md) under the visible evidence. Reserve space before sizing the panels.

### Align the evidence

For any layout, identify the feature the viewer needs to compare. A row of plots may share an x-axis baseline. A column of panels may share a y-axis spine. Align a table’s numeric rows to the centers of the corresponding marks. Align a label and its leader to the actual data point. Use the same rule in free placement, grids, grouped objects and consecutive builds. The coordinates above describe available space only. See [a rendered before and after comparison](axis-check.png) and [the measurement workflow](automation.md).

For Cartesian plots, identify the left y-axis spine, x-axis baseline and top of the plotting region inside each panel before sizing it. Measure offsets from image corners at the final scale. For a shared baseline, place each image at the target baseline minus its scaled internal offset. Repeat horizontally for aligned columns. Match plot heights when units and ranges permit. Allow image edges and tick-label margins to differ. Compare histograms by axis origins, blots by corresponding lanes or bands, micrographs by specimen windows and scale bars, and diagrams by homologous structures. Preserve aspect ratio, scale cues and all labels. Never stretch a panel to force a match.

Render and compare the landmarks again. If a composite contains misaligned panels, separate only at verified whitespace with every label, key and statistic intact. Otherwise align the composite by its principal landmarks and disclose any material unresolved misalignment.

## When to reveal a panel

Start with the complete static slide. Identify the question the audience should answer first and where their attention should go next. If showing both parts immediately supports that task, leave the slide static. Most slides should need no clicks beyond advancing.

- Show the study design first, then reveal the result. Or let the audience examine paired micrographs before showing the corresponding quantification. A final discussion slide can show findings first and open questions second.
- Keep controls and treatments, paired observations, competing explanations and any essential caveat together when the audience needs them to judge the same claim. A title, a legend or several bars in a single plot do not count as separate ideas.
- Use one simple native **Appear** on presenter click for the second part. Show the first part on entry and leave it visible. Group each reveal with its labels, panel-specific credit and annotations. Keep shared axes, legends, titles and positions fixed. Skip automatic playback, decorative transitions, exits, motion paths, zooms and item-by-item builds. Keep covers and thank-you slides static.
- On edits, inspect existing timings. Preserve useful simple reveals, simplify unnecessary clicks within scope and leave unrelated media controls alone. Respect any request to preserve existing animations. Add a brief cue in speaker notes for each new reveal. Keep the cue off the slide.
- Verify the entry view and completed view. Test presenter advance and back navigation in the target editor when available. Check that targets still exist after export and static handouts show all evidence. Report any playback limits. If native effects cannot be preserved, keep the complete static slide and flag the limitation. Avoid adding duplicate slides or changing hidden flags to simulate a build.
