# Color roles

For standalone figures, skip slide-specific elements. Apply the same palette logic to the marks, fills, labels and any diagram components. Preserve existing scientific color mappings. When color choices are delegated, use the [preference rules](preferences.md) and proceed without a palette interview.

When the [design reference](templates.md) leaves the base open, offer Kyoto University navy and Peking University (PKU) red as the two default themes. Use template colors only when the user wants them. Keep all agreed roles fixed. When the user delegates the choice without a color reference, retain the theme of an existing deck or use Kyoto University for a new one. For a named color, choose a suitable digital value and share the hex for reproducibility. Additional presets include Harvard University and the Chinese University of Hong Kong (CUHK). For another institution, use its verified digital color or the user’s hex value. Resolve ambiguous names from the supplied context first. Ask if an exact institutional match is required and the institution remains unclear. Never silently assign a different institution.

For a JSON palette, run `python3 scripts/palette.py pku` from the skill folder. Valid names are `kyoto`, `pku`, `harvard` and `cuhk`. You can also supply a quoted hex value such as `'#165B45'`. The table gives the base presets when no companion combination is specified. Only the anchor represents the institutional choice. Companion hues are designed for scientific graphics. They are independent of official branding and do not imply journal endorsement.

| Theme | Tab | Primary | Comparison | Third | Higher | Lower |
|---|---|---|---|---|---|---|
| Kyoto University, default choice | #00205B | #305C98 | #876199 | #997023 | #CE4A34 | #00877D |
| [PKU, default choice · web value](https://vim.pku.edu.cn/docs/20240527144814943256.pdf#page=4) | #94070A | #445E86 | #905C80 | #926B24 | #C6492C | #007E78 |
| [Harvard](https://www.harvard.edu/guidelines/wp-content/uploads/sites/10/2025/12/2025_11_24_Harvard_Graphic_Identity_Guidelines-1.pdf#page=37) | #A51C30 | #365F80 | #84588A | #916B32 | #BF492A | #007D76 |
| [CUHK, anniversary guide purple](https://60.cuhk.edu.hk/wp-content/uploads/60-logo-guidelines-20221117.pdf#page=8) | #72246C | #714681 | #31698E | #956D0B | #C34E33 | #007F79 |

## Mark outlines

On newly drawn figures, use a deeper shade of each fill. Check the rendered edge against the visible interior at final size, including the darkest shade, transparency and legend keys. Keep dot outlines opaque and distinct. Match outline treatment across panels for the same role.

- **Bars and columns.** Start with a thin, continuous border, about 0.5–0.75 pt in print or 0.75–1 pt on slides. For pale fills use the parent hue. For saturated fills darken it moderately. Keep overlaid points more distinct than the bar. Reduce the stroke on narrow bars and use a single shared boundary on stacks. Omit borders if they hide small segments or make neighboring bars merge.
- **Thick lines.** Add a narrow darker rim only when it clarifies a broad, pale or crossing stroke. Draw a darker stroke underneath and a narrower core on the identical path. Preserve total width, end positions, joins and dashes. Start with roughly 10% of the total width per side. Leave fine curves, fit lines, whiskers and error bars plain. Never let a rim resemble a confidence band or imply extra data.

## Choose a companion palette

Keep the selected institutional or custom base fixed for the section tab. Inspect the largest source figure and the type of comparison before choosing or designing the palette. A user may select a numbered reference directly. For delegated choices, freely adapt or invent colors wherever this improves readability or continuity. Use the [nine reference combinations and plot previews](combinations.png) as design examples. The [original hex values](../scripts/combos.py) are in supplied order. These are independent, Nature-inspired choices for presentations, with no claim of official journal palettes.

- **Detailed color review.** When several options fit, show two or three with the same base, data, scales, layout and original evidence. Recommend one and give a short visual reason for each. Include a tailored option when useful. Label alternatives as original reference, adjusted or newly designed. Offer all nine references on request. Wait for a reserved decision. Skip a second question if the user already picked a combination.
- **Major decisions.** Include a recommendation in the planned review. Offer alternatives there if they materially change the display. **Delegated styling.** Choose and proceed. For topic-specific involvement, follow the color preference independently of story control.
- **Starting points.** For Kyoto try 05 for a strong focal series, 06 for quieter plots or 08 for a softer comparison. For PKU or Harvard try 04 for warm emphasis, 07 for muted context or 01 for pale supporting diagrams. For CUHK try 03, 07 or 08. For custom bases compare lightness and temperature with existing figures. Try 02 for understated earth tones or 09 for a cool tonal sequence. These are suggestions. A stable existing key or required template takes priority.

### Design beyond the examples

Read the references as relationships. In 01, warm pale areas surround a cool accent. In 05 and 08, a warm tint balances a family of blues. In 06 and 09, differences in lightness carry much of the hierarchy. Borrow the relationship that serves the figure. The hue, saturation, spacing between tones and number of colors can all change.

1. Decide what viewers need to distinguish. For a single comparison, use one focal hue with a quiet peer. For equally important groups, match visual weight and separate them by hue and marker shape. Keep ordered intensity for ordered values.
2. Choose a hue compatible with the base and any fixed source keys. Adjust the lightness of small marks on white first. Soften large fills separately. If two groups still merge, change hue or marker shape. Never recolor published evidence to fit the new palette.
3. Test the result beside the source figure and a neighboring slide. Keep the simplest successful version. Once chosen, carry its roles across the deck. Respect exact user specifications and flag any readability issue before altering a locked color.

For example, to adapt 06 beside an existing blue figure, keep its pale mist and shift the comparison toward cooler slate. To design from scratch for Kyoto, try a pale linen fill, muted copper peer and deep blue focal mark. Use warmth to separate categories only where it cannot be mistaken for direction. These examples are starting points.

### Build visual continuity

Keep white space dominant. Let one dark or saturated mark carry the finding. Pair it with a quieter midtone or an open marker. Reserve pale colors for small supporting areas, comparator fills or genuine uncertainty intervals. A neighboring hue links related conditions. A restrained warm–cool contrast can separate distinct groups. Use only the colors needed, often one or two. Do not cycle through all four swatches or change palettes by slide.

Read the slide at thumbnail size beside its neighbors. If the tab and plot compete, reduce the area of accent fills. If a supplied panel is already colorful, keep adjacent elements mostly neutral. Repeat the same role for a group across plots, diagrams and workbooks. Never infer an ordered scale from swatch order. For continuous data, use a perceptually ordered scale. When an ordered measurement helps explain several scatterplots, map each observation to the same shade across panels, including plots where the measurement is absent from both axes. Use distinct steps for grades and a continuous ramp for quantities. Label a shared key with the measured variable, ticks, units and any transformation. Identify proxies by what was measured. Use separate keys when endpoints differ. Keep fit direction visually independent of point color. For filled markers, darken the fill hue for the stroke or use one neutral stroke darker than every fill. Check that stroke luminance stays below fill luminance across the whole scale, including the darkest endpoint and legend marks. Verify the mapping against observation IDs before jitter or sorting and check the lightest marks at final size. Signed direction, established group keys and original evidence override decorative choices. Avoid a second red/green coding system beside direction colors.

### Reproduce the choice

From the skill root, run `python3 scripts/palette.py kyoto --combo 6` for the actual role colors. Use `python3 scripts/preview.py kyoto preview.png 6 5 8` with Pillow for a shortlist, or omit the numbers for all nine. Substitute a preset or quoted hex for the base. The preview uses illustrative data only. For a decision about a real slide, use the same representative panel when available. Without tools, use the reference image and choose legible marks by hand.

For custom colors, pass comma-separated hex values in role order, pale fill, comparison, focal and optionally third. This order applies only to custom input. The helper uses neutral gray for an unspecified third. Design as many or as few colors as the content requires. Use only relevant roles. The helper covers up to three mark colors.

- Adjusted 06 example: `python3 scripts/palette.py kyoto --combo 'D5DBDC,728CA6,295C6C,0D334A'`
- Compare 06, the adjustment and a new design: `python3 scripts/preview.py kyoto preview.png 6 D5DBDC,728CA6,295C6C,0D334A F3EDE1,A26950,224D73`

Record the base plus ID or custom hex values and final role assignments with the working specifications. Keep the original reference library unchanged. The script preserves the base and signed colors. It darkens light series colors toward ink only as needed for 3:1 on white. Use peer_fill with a comparison outline and accent_fill sparingly. Recheck contrast on actual backgrounds and distinguish close hues with symbols, patterns or labels. The preview and color ratios alone cannot establish accessibility.

## Scope

Style the slide and authored graphics. Preserve published diagrams, plots, tables, microscopy channels and external scales exactly. Even with source values available, keep the original. If its colors differ, use neutral surroundings and local legends. Never use a shared key for incompatible encodings.

## Apply by meaning

1. Default to white unless the chosen design specifies another canvas. Use tab and tab_text together. Use ink for titles, ticks, legend text and labels, muted for context, axis for essential strokes and grid only for optional guides. For a very light brand, define the tab edge with a dark rule. Use diagram_fill for a restrained highlight with diagram_stroke for the outline.
2. Assign categorical roles by group once across the project. Use primary for a focal series or fit context, comparison and third for peers, neutral for background. Use fit for a single fitted line and interval only for a real uncertainty band. When several fits coexist, match their groups and differentiate line styles. Avoid using a red institution's identity color as a control in a signed plot.
3. Encode direction relative to the named reference. Higher is vermilion and lower teal regardless of whether the change is beneficial. Use a lighter secondary fill with a full-strength outline and different marker for secondary evidence. Use neutral for tested background and an explicit missing symbol for unmeasured values. Use a single hue ramp for unsigned magnitude.
4. Apply the same roles to chart data series, highlights, legends, workflow diagrams and workbook conditional formatting. For workbook fills use increase_cell or decrease_cell with dark signed numbers. Keep cutoffs identical. Preserve supplied logos and original image evidence.
5. In a theme change, audit hard-coded colors in master layouts, embedded charts and workbook rules as well as slide objects. Keep data, scales, group identity and order fixed. Check a slide and its workbook side by side.

Adapt [Nature's figure guidance](https://research-figure-guide.nature.com/figures/preparing-figures-our-specifications/) for projection. Use dark text beside colored keys. Pair hue with shape, sign, line pattern or direct labels. Aim for 4.5:1 text contrast and 3:1 for key marks on their actual backgrounds. Check grayscale and red–green deficiency views, especially for custom colors. Use dark outlines when pale fills touch white.
