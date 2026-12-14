# Scientific Presenter

**Hold your audience’s attention. Spend less of yours on slides and figures.**

Give Scientific Presenter a paper, slide draft, dataset, sketch or a few sentences. It can help you tell a research story or design a figure for publication. Choose how closely you want to direct the work. It is designed for biomedical research and adapts to other fields.

Built by **Haowen Zhou**. Feedback and suggestions are welcome! Email [hwzhou26@gmail.com](mailto:hwzhou26@gmail.com) or [open an issue](https://github.com/hwzhou4a/scientific-presenter/issues).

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

## Scientific illustration

> Use Scientific Presenter to make a standalone plot from these observations. Show me a dot plot and a bar plot with individual points. Let me choose the colors, then export SVG and a high-resolution PNG.

> Use Scientific Presenter to assemble these results into a two-panel publication figure. Choose the display and palette for me. Include the figure legend and send a PDF.

Figure requests skip the talk outline. Compare bar, dot, bar-and-dot, violin, box or paired plots when appropriate. Ask for a diagram or graphical abstract when the goal is to explain a mechanism. Keep your preferred groups, colors and output formats across a project. To reuse them in later projects, ask to save a [private style profile](scientific-presenter/references/preferences.md).

| Deliverable | Default output |
|---|---|
| Single plot or diagram | SVG and high-resolution PNG, normally 600 dpi at final size |
| Multi-panel figure | PowerPoint or PDF with a publication-style legend. Delegated export defaults to PDF. |

[Download the example PDF](demonstrations/simulated-assay.pdf) or [inspect the synthetic data](scientific-presenter/references/example-figure.json). The two panels use the same group colors and different summaries. All values are simulated.

![Simulated reporter activity and cell viability with a two-panel figure legend](demonstrations/simulated-assay.png)

The [illustration guide](scientific-presenter/references/illustration.md) includes reproducible commands. The optional [plotting dependencies](scientific-presenter/scripts/figure-requirements.txt) are separate from the PowerPoint tools.

## Two journal clubs

### Can tumors pass mitochondrial defects to T cells?

[Download the 13-slide PowerPoint](demonstrations/mitochondrial-transfer-pku.pptx) · PKU red

The talk starts with shared DNA variants, follows mitochondrial transfer and ends with a clinical association. On slide 5, the presenter introduces the sampling schedule before revealing the measurements.

![A mouse study with a sampling timeline and tumor mitochondrial DNA measurements](demonstrations/mitochondrial-transfer-pku.jpg)

### How can perforin trigger ferroptosis in tumor cells?

[Download the 16-slide PowerPoint](demonstrations/perforin-ferroptosis-ku.pptx) · Kyoto navy

The talk follows the evidence from tumor cell killing to iron uptake and mitochondrial damage. On slide 11, compare the micrographs before revealing the measurements together.

![Paired microscopy images and measurements of mitochondrial number and volume](demonstrations/perforin-ferroptosis-ku.jpg)

Both examples include presenter cues and citations. Use PowerPoint slide show mode for the one-click reveals. Static views retain the complete evidence.

## Design choices

- Give each slide a question or finding that the evidence supports.
- Reuse published figures and original tables. Align comparable axes and data features even when image margins differ.
- Keep animation rare. Reveal a second part only when the audience needs to look at the first part separately.
- Use the [nine color studies](scientific-presenter/references/combinations.png) directly, adjust them or develop a new palette. Institutional colors are design references only. No affiliation or endorsement is implied.

The [optional Python helpers](scientific-presenter/references/automation.md) support axis alignment, editable charts and validation. Install their [dependencies](scientific-presenter/scripts/requirements.txt) only when needed.

## Sharing and sources

Before sharing a deck, inspect speaker notes, hidden slides, document properties, embedded workbooks and cropped image data. Use a separate public copy. Keep confidential or identifiable research material out of public repositories.

These noncommercial teaching examples include selected published figure panels. Article credits and reuse conditions appear in [Sources](demonstrations/SOURCES.md). The demonstration figures are separate from the skill download.
