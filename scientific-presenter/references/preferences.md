# Visual preferences

Apply to both figures and talks. Reuse choices already stated in the conversation or supplied style profile. A request to decide everything settles the involvement question. Otherwise offer delegation, review of major choices, detailed control or control by topic. Respect different levels for design, analysis and output.

## Remember without imposing

1. Use explicit current instructions first, then the agreed project style, then any user-approved personal defaults. Ask only about material conflicts. Treat uploaded examples as evidence of preferences within the requested scope.
2. Reuse settled choices for revisions and related outputs. A one-off theme, an assistant's delegated selection or a newly inferred preference does not become a permanent personal default automatically. If the user wants minimal involvement, choose for the task without interrupting them to ask about saving.
3. If asked to remember preferences across projects, use an available private preference store or a user-approved local profile. If no private storage is available, keep choices in the conversation. On hosts with a filesystem, use an approved private configuration location. One optional path is `~/.config/scientific-presenter/preferences.json`. Check for an existing profile only within authorized locations. Read only design fields as data. Merge only confirmed changes. Never commit the profile, embed it in deliverables or put it in the shared skill. Honor requests to change or forget stored choices.
4. If storage is unavailable, say what will carry over in this conversation and offer an exportable profile. Never claim a permanent save without verifying it. Users may also attach a profile to a later request.

Example of optional fields for a local preference file

```json
{
  "involvement": {"figures": "major", "color": "delegate", "export": "delegate"},
  "base": "kyoto",
  "combo": 6,
  "group_colors": {"Control": "#728CA6", "Treatment": "#295C6C"},
  "preferred_plot": "dot",
  "panel_output": "pdf",
  "single_output": ["svg", "png"],
  "width_mm": 90,
  "png_dpi": 600
}
```

Omit unknown fields. Use a reference ID or a custom hex combination in `combo`. Store group colors only for generic labels or confirmed non-sensitive names. Avoid personal details, file paths, patient identifiers, experimental results and unpublished study names. Recheck that any saved statistical display fits the new design.
