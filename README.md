# Scientific Slides

**Hold your audience’s attention. Spend less of yours on slides.**

Start with a paper, a rough PowerPoint, a folder of figures or a few sentences. Scientific Slides helps you decide what to show, when to show it and what to leave in the speaker notes. It is designed for biomedical talks and journal clubs, with guidance for other research fields.

Built by **Haowen Zhou**. Feedback and suggestions are welcome! Email [hwzhou26@gmail.com](mailto:hwzhou26@gmail.com) or [open an issue](https://github.com/hwzhou4a/scientific-slides/issues).

## Try it

[Download the skill ZIP](scientific-slides.zip) and extract the `scientific-slides` folder into `~/.codex/skills/`. Alternatively, copy the [skill folder](scientific-slides/) from this repository. Start a new Codex conversation and attach your materials. PowerPoint editing and rendering depend on the tools available in your environment.

> Use $scientific-slides to turn this paper into a 12-minute journal club. Show me the main story and which figures you would keep in reserve. Once we agree on the flow, handle the design.

> Use $scientific-slides to refine my draft. Keep my lab’s template and all the original figures. Let me choose between two color combinations before you finish.

Choose how much to direct. Delegate the details, review major decisions, work slide by slide or keep control of one topic. Upload a template to borrow its layout, colors or both.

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
- Use the [nine color studies](scientific-slides/references/combinations.png) directly, adjust them or develop a new palette. Institutional colors are design references only. No affiliation or endorsement is implied.

The [optional Python helpers](scientific-slides/references/automation.md) support axis alignment, editable charts and validation. Install their [dependencies](scientific-slides/scripts/requirements.txt) only when needed.

## Sharing and sources

Before sharing a deck, inspect speaker notes, hidden slides, document properties, embedded workbooks and cropped image data. Use a separate public copy. Keep confidential or identifiable research material out of public repositories.

These noncommercial teaching examples include selected published figure panels. Article credits and reuse conditions appear in [Sources](demonstrations/SOURCES.md). The demonstration figures are separate from the skill download.
