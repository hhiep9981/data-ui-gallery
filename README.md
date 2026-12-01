# Data UI Gallery

Charts, tables and dashboard layouts for economic data. The visual DNA comes from macrodatahub.com and dulieukinhte.com, cleaned up with the unslop rules.

- `chart-gallery.html`: the live gallery (ECharts 6.1.0). Each card has a **Prompt** button that copies a self-contained prompt for an AI to rebuild that component, with ECharts or with no dependency.
- `DESIGN-SPEC.md`: tokens, rules, components, table features, period aggregation and dashboard layouts.

Run it locally with `python3 -m http.server`, then open `/chart-gallery.html`.
