# Scientific illustration

## Start with the scientific point

Ask what the reader needs to compare or understand only if it is unclear. Inspect the supplied data, plots, tables, sketches, paper or style sample. For an existing illustration, change only the requested features. Keep source images intact and preserve any original table when adding a plot. Plot only supported values. Never infer individual observations from a summary, digitize values silently or invent sample sizes, significance or uncertainty.

Use the [preference rules](preferences.md). Group unresolved choices in one short exchange. Show the recommended option first with a brief reason. Give selectable options and allow a free-text alternative. Skip questions answered by the brief or delegated to the assistant.

- **Delegate.** Choose a defensible display, palette and output. Ask only for information that materially affects scientific validity or an explicit requirement.
- **Major choices.** Offer two or three suitable displays, the base or palette, and the output together. Wait for decisions the user reserved.
- **Detailed or by topic.** For retained decisions, compare the same data at the same scale, then refine group order, summary, points, error bars, axes, colors, typography, legend, dimensions and export. Provide a small preview before extending a style across many panels. Use [templates](templates.md) for supplied examples. No slide-by-slide planning.

## Select the display from the evidence

| Data or question | Useful options | Important distinction |
|---|---|---|
| Independent observations by group | Dot plot with summary, box with dots, bar with dots | Prefer showing actual observations. Define the bar height and interval. Start magnitude bars at zero. |
| Distribution shape | Violin with points, box plot, empirical cumulative distribution | Use a violin only when sampling supports density estimation. Check smoothing and data bounds. With sparse, discrete or constant data, show the values directly. |
| Matched samples | Paired dots with lines, change plot | Connect verified IDs only. Report complete pairs, missingness and subtraction direction. |
| Summaries alone | Bar plot, point and interval, forest plot | Use the reported estimates and uncertainty. Never add synthetic dots or a violin. |
| Continuous relationship or time course | Scatter with fit, trajectory, line with interval | Preserve numeric spacing, repeated measurements and independent units. Distinguish a fitted model from observed values. |
| Matrix, differential result, image or survival | Heatmap, volcano, matched image fields, survival curves | Follow the applicable evidence rules in [layout](layout.md). Preserve scale bars, channel identity, censoring and group keys. |
| Concept, mechanism or process | Scientific schematic, workflow, graphical abstract | Clarify the components and direction. Distinguish a proposed link from an observed one, define symbols and avoid causal arrows for associations. Do not substitute generated observations for measured evidence. |

Always give dots and their legend symbols an explicit, nonzero outline. Use a darker shade of the fill for every filled dot, including dark fills. Never switch to a light rim. Reserve black for the edge when a near-black fill would leave no room for a darker stroke. Preserve hollow symbols and use fill opacity independently of edge opacity. Check the palest, darkest and overlapping dots at final export size.

For bar-and-dot plots, label the summary explicitly. Keep horizontal jitter deterministic and avoid occlusion. Never use jitter to alter quantitative values. For biomedical data, distinguish biological units from technical repeats. For other fields, identify the unit justified by the design. Do not run an inferential test just to decorate a plot.

## Design for the final size

Use [mark outlines](color.md#mark-outlines) for bars and selected thick strokes. At final size, verify that an outline leaves the fill, endpoints and adjacent data clear.

Define recurring shorthand where readers first need it. A standalone panel needs its own key even when a talk introduces the terms earlier. Preserve the established publication style when adapting a separate version for projection.

Use a restrained Nature-inspired style. The target journal's actual instructions and the user's physical dimensions take precedence. Check legibility at final print size. When unspecified, start around 90 mm for one plot and 180 mm for a wide composite, with 7–9 pt type and 0.6–1 pt strokes. These are working defaults. Do not import presentation-scale typography. Use consistent sans-serif text, clear units, short ticks, open plot frames and white space. Avoid excessive gridlines and repeated captions.

Follow [Color roles](color.md) for the figure itself. Offer a template, existing palette, Kyoto, PKU, Harvard, CUHK, custom hex or delegation. A base guides newly drawn marks without adding a slide tab. Derive a palette freely from the nine examples. For detailed color control, show a small comparable selection after the base is settled. Preserve semantic roles and direction colors across all outputs. Use shape, line pattern or labels as redundant cues. Test grayscale, contrast and color-vision accessibility.

For composite panels, guide the eye in reading order with consistent panel letters. Align internal data axes, homologous image features, row centers and labels across the grid. Check at final export size. Do not distort images, erase data or force unrelated axes to share limits.

## Choose deliverables

- Apply the [format defaults and text checks](../SKILL.md#keep-text-editable-and-movable). For PowerPoint, use one clean figure page with movable panels, no cover or closing. Distinguish editable layout from editable data. Embed PDF fonts and preserve vector marks, image resolution and aspect ratios. Offer TIFF, transparency, separate legends or source files as needed.
- **Composites.** Include the publication legend in each format. In PowerPoint keep the full caption in one editable box with inline styles. Use a linked legend page or companion file if needed for readability.
- **Legend.** Write a short descriptive heading, then explain each letter in order. Identify the system, comparison, readout, units, sample size per group, independent unit, replicates, symbols, summary and uncertainty. Include the actual test, sidedness, adjustments and significance notation when used, plus scale bars, abbreviations and source credits where relevant. Define error bars even when there is no test. Omit irrelevant items. Request essential missing information or label the legend as a draft. Keep conclusions proportional to the evidence.

Apply [source verification and credits](citations.md) to external inputs and derived plots. For a journal figure place attribution in the legend as required.

## Produce and verify

Use the available figure tools. If the host offers a plot editor but no Python, use that editor with the same data, color roles and output checks. If neither plotting nor file generation is available, give the chart specification and legend plus reproducible source when useful. The numerical helper accepts individual observations only. Its supported values for `kind` are `dot`, `bar`, `bar-dots`, `box` and `violin`. Specify hex colors by group in `group_colors` or apply the selected base and combination with `theme` and `combo`. Give groups identical names across panels. Keep input files and generated outputs in a project directory outside the skill. For common grouped plots, [the optional plotting helper](../scripts/figure.py) accepts [a synthetic example](example-figure.json) and shares the skill palette. Run from the skill root with Python 3.10+.

```sh
python3 -m pip install -r scripts/figure-requirements.txt
python3 scripts/figure.py references/example-figure.json output/panel
python3 scripts/figure.py references/example-figure.json output/plot --only 1
```

Use `--formats pptx` for PowerPoint alone or `--formats svg pdf png` for a custom set. Composites include a text legend by default. Scale linked text boxes and fixed panel images together. Regenerate from data for value changes. Check DejaVu Sans, literal Unicode, rotation and long lines. Use other tools for matched data, models, complex arrangements or diagrams.

Compare every mark, sample count and label against the source. Review symbol consistency, legends, line breaks, clipping, outliers and image resolution. Open exported files, check pixel dimensions or page size and confirm the SVG contains real vector content where intended.
