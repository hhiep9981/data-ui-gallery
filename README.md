# Data UI Gallery

Charts, tables and dashboard layouts for economic data. The visual DNA comes from macrodatahub.com and dulieukinhte.com, cleaned up with the unslop rules.

- `chart-gallery.html`: the live gallery (ECharts 6.1.0). Each card has a **Prompt** button that copies a self-contained prompt for an AI to rebuild that component, with ECharts or with no dependency.
- `DESIGN-SPEC.md`: tokens, rules, components, table features, period aggregation and dashboard layouts.

The page loads ECharts 6.1.0 from `vendor/echarts.min.js` (unmodified build from cdnjs; Apache-2.0, see `vendor/LICENSE` and `vendor/NOTICE`). Copied prompts still point to the cdnjs URL, so they work anywhere.

The page makes no request to other sites, so it also works offline. Everything it loads is in `vendor/`:

| Files | Version | Source | Licence file |
|---|---|---|---|
| `echarts.min.js` | 6.1.0 | cdnjs | `LICENSE`, `NOTICE` |
| `lucide.min.js` | 0.468.0 | jsDelivr (npm) | `lucide.LICENSE` |
| `echarts-gl.min.js` (3D card C42, loaded when scrolled into view) | 2.1.0 | jsDelivr (npm) | `echarts-gl.LICENSE` |
| `fonts/` (8 families; latin, latin-ext, vietnamese) | as served on 2026-12-01 | Google Fonts | `fonts/OFL-*.txt` |

Run it locally with `python3 -m http.server`, then open `/chart-gallery.html`.
