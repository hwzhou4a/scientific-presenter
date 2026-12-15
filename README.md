# Scientific Presenter

**Hold your audience’s attention. Spend less of yours on slides and figures.**

Give Scientific Presenter a paper, slide draft, dataset, sketch or a few sentences. Build a scientific talk, design a publication figure or **convert an existing figure between PowerPoint, PDF, SVG and high-resolution PNG**. Choose how closely you want to direct the work. It is designed for biomedical research and adapts to other fields.

I’ll keep updating Scientific Presenter as researchers test it on new figures and presentations. [Follow the releases](https://github.com/hwzhou4a/scientific-presenter/releases) for changes.

Built by **Haowen Zhou**. Feedback and suggestions are welcome! Email [hwzhou26@gmail.com](mailto:hwzhou26@gmail.com) or [open an issue](https://github.com/hwzhou4a/scientific-presenter/issues).

[Convert figures](#convert-figures) · [Presentation examples](demonstrations/SOURCES.md) · [TCGA figure gallery](demonstrations/tcga/) · [Download the skill](scientific-presenter.zip)

## Get started

**Using a chat assistant?** [Open the standalone prompt](https://raw.githubusercontent.com/hwzhou4a/scientific-presenter/main/scientific-presenter/references/portable.txt). Paste its contents before your request or attach the [text file](scientific-presenter/references/portable.txt) and ask the assistant to follow it. This shorter guide works without an installer.

**Using an agent with skills?** [Download the full skill ZIP](scientific-presenter.zip) and extract the folder into your agent’s skills directory. For an existing Codex installation, use `~/.codex/skills/`. For project installs with a recent [GitHub CLI](https://cli.github.com/manual/gh_skill_install), run this example from your project root.

```sh
gh skill install hwzhou4a/scientific-presenter scientific-presenter --agent claude-code --scope project
```

Replace `claude-code` with your target, such as `codex`, `cursor`, `gemini-cli`, `github-copilot` or `opencode`. See the [compatibility guide](COMPATIBILITY.md) for 49 tested installation targets, project instructions and a quick check. File creation, rendering and memory depend on the host.

If you previously installed `scientific-slides`, replace the old skill folder with `scientific-presenter`. Start a new conversation.

## Try it

> Use Scientific Presenter to turn this paper into a 12-minute journal club. Show me the main story and which figures you would keep in reserve. Once we agree on the flow, handle the design.

> Use Scientific Presenter to refine my draft. Keep my lab’s template and all the original figures. Let me choose between two color combinations before you finish.

Choose how much to direct. Delegate the details, review major decisions, work slide by slide or keep control of one topic. Upload a template to borrow its layout, colors or both.

## Convert figures

Bring an existing figure and name the format you need. Scientific Presenter uses the original layout, including panel positions, labels, line breaks and scientific notation. Ask for a rendered comparison to check the result.

> Convert this PDF figure to editable PowerPoint. Keep the entire legend in one text box, preserve superscripts and subscripts, and tell me which parts remain fixed.

> Export slide 3 as a live-text SVG and a 600 dpi PNG at 180 mm wide. Check that the smallest labels are legible.

| Output | What you can edit |
|---|---|
| PowerPoint (.pptx) | Move and edit native text boxes and supported shapes. A plot image has no underlying data workbook. |
| SVG | Edit live text and vector paths in a vector editor. |
| PDF | Edit live text in a compatible PDF editor when the required fonts are available. |
| PNG | Use a flat image at the requested print size, normally 600 dpi. |

**Starting with a flattened PNG?** Include the original plot or data and plotting settings if available. With verified labels and clean artwork, Scientific Presenter can reconstruct editable text. A screenshot alone cannot recover hidden data or guarantee an exact match.

[Conversion guide and local setup](scientific-presenter/references/fidelity.md) · [Try the sample PDF](demonstrations/simulated-assay.pdf) · [Open the editable PowerPoint example](demonstrations/simulated-assay.pptx)

## Scientific illustration

> Use Scientific Presenter to make a standalone plot from these observations. Show me a dot plot and a bar plot with individual points. Let me choose the colors, then export SVG and a high-resolution PNG.

> Use Scientific Presenter to assemble these results into a two-panel publication figure. Choose the display and palette for me. Include the figure legend and send a PDF.

Figure requests skip the talk outline. Compare bar, dot, bar-and-dot, violin, box or paired plots when appropriate. Ask for a diagram or graphical abstract when the goal is to explain a mechanism. Keep your preferred groups, colors and output formats across a project. To reuse them in later projects, ask to save a [private style profile](scientific-presenter/references/preferences.md).

| Deliverable | Default output |
|---|---|
| Single plot or diagram | Editable PowerPoint, live-text SVG and publication PDF |
| Multi-panel figure | Editable PowerPoint, live-text SVG and publication PDF, each with a figure legend |

### Four views of a TCGA cohort

The [TCGA gallery](demonstrations/tcga/) compares aneuploidy scores across pathologic stages in 499 lung adenocarcinomas. Each preview highlights one plot. Open any edition for all four panels and a figure legend.

| [Kyoto University](demonstrations/tcga/kyoto.pdf) | [Peking University](demonstrations/tcga/pku.pdf) |
|---|---|
| ![Case counts by stage](demonstrations/tcga/kyoto-panel.png) | ![Violin plots with medians and interquartile ranges](demonstrations/tcga/pku-panel.png) |
| **[Harvard University](demonstrations/tcga/harvard.pdf)** | **[Chinese University of Hong Kong](demonstrations/tcga/cuhk.pdf)** |
| ![Cumulative score distributions](demonstrations/tcga/harvard-panel.png) | ![Stage means with bootstrap intervals](demonstrations/tcga/cuhk-panel.png) |

[PDF, SVG and 600 dpi PNG downloads](demonstrations/tcga/) · [Aggregate results](demonstrations/tcga/summary.csv) · [Reproduce the analysis](demonstrations/tcga/render.py)

Data come from the [TCGA Research Network](https://www.cancer.gov/tcga) via [cBioPortal](https://www.cbioportal.org/study/summary?id=luad_tcga_pan_can_atlas_2018). This demonstration is independent of the GEO analysis in the Kyoto talk.

### Individual observations and group summaries

[Edit the labels in PowerPoint](demonstrations/simulated-assay.pptx), [open the live-text SVG](demonstrations/simulated-assay.svg), [download the example PDF](demonstrations/simulated-assay.pdf) or [inspect the synthetic data](scientific-presenter/references/example-figure.json). The two panels use the same group colors and different summaries. All values are simulated.

![Simulated reporter activity and cell viability with a two-panel figure legend](demonstrations/simulated-assay.png)

The [illustration guide](scientific-presenter/references/illustration.md) includes reproducible commands. The optional [plotting dependencies](scientific-presenter/scripts/figure-requirements.txt) are separate from the PowerPoint tools.

## Sources and slide consistency

[Figure credits](scientific-presenter/references/citations.md) distinguish original artwork, adaptations, replotted values and new analyses. The workflow checks each source against the actual claim and keeps full locators in speaker notes. If the origin is uncertain, the assistant should say so.

The [layout guide](scientific-presenter/references/layout.md) keeps each condition recognizable across slides. It compares the axes, label sizes and spacing on neighboring slides before resizing a panel or splitting a crowded comparison.

## Three scientific presentations

### Can gene expression distinguish tumors by recurrence status?

[Kyoto University navy · 12 slides](demonstrations/luad-ku.pptx)

The talk separates the original cohorts from the selected analysis set. Slide 10 enlarges two estimates from a dense Cox regression table. They describe associations that still need independent validation.

![Two hazard ratios on a logarithmic scale with reported intervals and P values](demonstrations/luad-ku.png)

### What changed when genome editing became RNA-guided?

[Peking University red · 16 slides](demonstrations/genome-editing-pku.pptx)

The talk connects early tools to RNA guidance and questions of governance. Slide 12 enlarges two details of a review figure so the audience can compare them.

![Two enlarged panels comparing base editing with prime editing](demonstrations/genome-editing-pku.png)

### How can one cell line keep making the same antibody?

[Harvard crimson · 9 slides](demonstrations/hybridomas-harvard.pptx)

The talk builds from the original hybridoma experiments to clinical history. Slide 3 pairs the original gel with a guide to its lanes.

![Hybrid cell antibody chains beside the original gel](demonstrations/hybridomas-harvard.png)

Each public deck contains the live sequence and scientific credits. See [sources and reuse notes](demonstrations/SOURCES.md).

## Design choices

- Give each slide a question or finding that the evidence supports.
- Reuse published figures and original tables. Align comparable axes and data features even when image margins differ.
- Read the smallest essential figure label at audience size. Enlarge a detail or split a comparison when needed, even if neighboring figures differ in size.
- Give dots and bars darker edges that match their fills. Use a fine rim on broad strokes only when it improves separation. See [mark outlines](scientific-presenter/references/color.md#mark-outlines).
- Keep animation rare. Reveal a second part only when the audience needs to look at the first part separately.
- Use the [nine color studies](scientific-presenter/references/combinations.png) directly, adjust them or develop a new palette. Institutional colors are design references only. No affiliation or endorsement is implied.

New slides and figures keep authored text individually editable and movable. Labels embedded in original source images stay intact. The grouped plot helper places native PowerPoint text over fixed plot marks. Select any subset with `--formats`, for example `--formats pptx` or `--formats svg pdf png`. PNG is optional.

The [optional Python helpers](scientific-presenter/references/automation.md) support axis alignment, editable charts and validation. Install their [dependencies](scientific-presenter/scripts/requirements.txt) only when needed.

## Sharing and sources

Before sharing a deck, inspect speaker notes, hidden slides, document properties, embedded workbooks and cropped image data. Use a separate public copy. Keep confidential or identifiable research material out of public repositories.

These noncommercial teaching examples include selected published figure panels. Article credits and reuse notes appear in [Sources](demonstrations/SOURCES.md). The demonstration figures are separate from the skill download.
