# Generating and checking PowerPoint figures

For existing figures use [source comparison](fidelity.md) and the optional [overlay tool](../scripts/compare_figure.py).

These optional Python tools work on local .pptx files. Choose only the relevant check. For original panels, go straight to landmark measurement if needed. No chart specification or embedded workbook is needed for an image. The combined demo below is for testing the tools only. If another editor is required, follow the same checks on its editable chart data and rendered output. The assistant prepares the specifications and runs the checks. No manual coding is expected from the presenter.

## Setup

Use Python 3.10 or newer with the [dependencies](../scripts/requirements.txt). In an approved environment, install missing packages with `python3 -m pip install -r scripts/requirements.txt`. Run examples from the skill root with user files and outputs in a separate working directory, using full paths as needed. Render using the target editor when possible. A compatible alternative such as LibreOffice can export a PDF or PNG. Check the actual target editor if results depend on renderer behavior. Outputs require new filenames. Never test with sensitive material in a shared directory.

## Add editable charts and verify the underlying values

[charts.py](../scripts/charts.py) adds charts to an existing slide with reserved space. Start with a blank slide for a test. The [synthetic chart specification](demo-charts.json) deliberately offsets four charts for the alignment exercise below. Only use example data for testing.

```sh
python3 scripts/charts.py blank.pptx references/demo-charts.json --add draft.pptx
python3 scripts/charts.py draft.pptx references/demo-charts.json
```

For production, prepare a fresh JSON file from verified data. Each chart takes a 1-based slide index in file order (including hidden pages), unique name, initial box [left, top, width, height], source, visible axis titles, x values and one to three named series. All coordinates use a 1280-unit slide width. The height follows the source aspect ratio. Boxes reserve space. Validate final alignment against the actual plotted axes.

- Use `scatter` for numeric x coordinates. All series share the x values. Use `line`, `column` or `bar` for categorical labels stored as strings. For horizontal bars the physical x-axis is the numeric axis. Specify optional `limits` as [minimum, maximum] on the numeric response axis. Match units and scale limits across comparable panels. Use another authoring method when missing observations, error bars, fitted lines or complex models are required. Do not fill missing cells with zeros.
- Choose a palette preset or hex via `theme`. To apply a companion combination, set a top-level integer `combo` from 1 to 9 alongside `theme`, for example `"theme": "kyoto", "combo": 6`. For an adjusted or original design, the same field accepts a string such as `"combo": "F3EDE1,A26950,224D73"` (fill, comparison, focal, optional third). Omit it to keep the original preset. See [color choices](color.md). Optionally give each series a palette `role` such as `primary` or `neutral`. Use contrasting markers for line or scatter series. For crowded charts, reduce panels or use separate slides.
- Add a visible figure credit and appropriate notes in the slide editor. The script stores provenance in the embedded workbook and chart description. It leaves surrounding content to the author. It does not add a visible source line or check available space against existing objects.
- The verifier follows each named chart to its chart part and embedded workbook. It compares series names, category or x values and numeric values in both caches and linked cells to the specification. It rejects a picture, missing workbook or mismatched values. It covers simple rectangular ranges, not arbitrary Excel expressions. Independently check the specification against the source. On the final export, run verification and test the chart editor if available.

## Measure internal landmarks and place objects

[align.py](../scripts/align.py) reads the saved deck and an uncropped full-slide PNG. Use a fresh render of the exact slide and revision at 1280 px wide or larger, preferably 2560. Do not include editor chrome or letterboxing. Check slide identity visually. The script can check aspect ratio but cannot detect an old render with the same dimensions.

```sh
python3 scripts/align.py draft.pptx references/demo-grid.json --list
python3 scripts/align.py draft.pptx references/demo-grid.json draft.png --overlay detected.png
```

For the first test, expect an alignment failure. Inspect the orange origins and pink strokes on the diagnostic PNG. Confirm they cover the intended landmarks. The overlay is a diagnostic, never slide content. The assistant uses `--confirm` only after visual verification, without another flow approval.

```sh
python3 scripts/align.py draft.pptx references/demo-grid.json draft.png --fix aligned.pptx --confirm
```

Render the new slide as aligned.png. In this demo the second check applies only because the example contains native charts.

```sh
python3 scripts/align.py aligned.pptx references/demo-grid.json aligned.png --overlay verified.png
python3 scripts/charts.py aligned.pptx references/demo-charts.json
```

For new work, edit a copy of the [grid specification](demo-grid.json). Choose only meaningful constraints.

- **Free placement.** Give two or more objects the same `y` name for a common baseline, or the same `x` name for a common spine. Omit the unconstrained direction. Use a second pass to check other landmarks if needed.
- **Grid.** Use one `x` guide per column and one `y` guide per row. Targets default to the median of measured positions within each group. For exact positions or evenly spaced columns, supply explicit targets, for example `"guides":{"x":{"left":120,"right":738},"y":{"upper":298,"lower":610}}`. Use consistent targets across companion slides. Each singleton needs a target.
- **Plot dimensions.** Add `"plot_width":"matched"` or `"plot_height":"matched"` to each comparable automatic panel to require equal visible spans. A number instead of a name checks a particular span. The stroke ends may include ticks. Inspect the overlay before interpreting the span. For originals, resize proportionally and render again. If spans cannot match without distortion, separate the panels or explain the different scales. Translation cannot fix unequal sizes.
- **Automatic detection.** Works best with continuous dark axes on a white field meeting at lower left. Specify `"roi":[0.05,0.10,0.95,0.94]` to restrict the search to a rectangle within the object, in fractional left, top, right, bottom coordinates. Keep space on every side of the origin. Optional `threshold` is the grayscale cutoff (default 170 of 255). Multiple or absent candidate pairs stop correction. A single candidate can still be wrong, particularly near borders, table rules or reference lines.
- **Explicit landmarks.** For a table row, label baseline, blot lane, specimen center, rotated-axis plot or ambiguous detection, measure the intended point in the rendered object. Give a named point, for example `{"name":"Result table","feature":"first estimate center","point":[0.62,0.27],"y":"estimate1"}`. Each component is the distance from the object's left or top to the feature divided by its rendered width or height. Use the same guide name on the corresponding chart mark. Record the actual measured fractions. A manual point checks geometry only. Remeasure on the final render, especially if text reflows.
- **Moving objects.** Only unrotated, unflipped top-level objects with explicit geometry are supported. A group moves as one. Move associated labels, leaders and credits with their evidence. If independent components in a flattened composite need different shifts, repair the source or split at verified whitespace. Never warp data to fit a grid.

The default tolerance is 2 units at 1280 width. Both the group spread and the largest target error must pass. Read-only validation exits zero on success and nonzero on failure or inability to verify. A successful fix writes a draft, never a verification result. Review reported frame intersections, check unrelated objects for collisions, and look for clipping, missing labels and misleading scale comparisons. In the [padded-image example](axis-check.png) the outer frames initially match. Only the second row aligns the plotted baselines.
