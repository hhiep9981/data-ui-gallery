# Economic Data UI — Design Spec

Extracted 2026-11-30 from:

- macrodatahub.com/economy/united-states, /china → **Variant A "Editorial"** (country overview / dashboard)
- dulieukinhte.com/du-lieu/lai-suat-huy-dong-vietcombank-376 → **Variant B "Terminal"** (data-table page)
- dulieukinhte.com/doanh-nghiep/TCB → **Variant B "Terminal"** (company / financials page)

Both sites share one design family (same token names, same plum accent, same warm-grey paper).
Use this file as the single reference when asking an AI to build a page.

**Authority (decided 2026-12-01):** where the source sites and the unslop rules disagree, **unslop wins** — see §1b. The accent is **teal**, not the sites' plum. Layout patterns for every dashboard type are in §11.

---

## 0. How to prompt an AI with this file

> Build a **<dashboard type from §11, e.g. Overview / Detail / Comparison>** following `DESIGN-SPEC.md` (rules §1b win over the source-site notes).
> Data: `<describe or attach>`. Use gallery components `<IDs from chart-gallery.html, e.g. K01, C01, T03>`.
> Light theme by default, dark via `[data-theme="dark"]`. Palette: `<teal | cobalt | plum | graphite>` (§2.3).

Faster: open the gallery, set the header toggle to **Có ECharts** or **Không dependency**, and press **Prompt** on a card (or select several cards and press **Copy prompt**). The copied text holds the tokens, the rules and the chart's option, so the AI needs no other file (§8.4e).

Short form the AI understands: **"quiet warm-neutral data UI, one teal accent, green-up / clay-down, serif page titles + sans UI + mono figures, sentence case, hairlines, one main chart per screen, stat cards are numbers only."**

---

## 1. Design DNA (principles)

1. **Warm neutrals, not cool grey.** Backgrounds are brown-tinted blacks (dark) or off-white paper (light). Never pure #000 / #fff for the page.
2. **One accent: teal.** Used for the primary series, active nav, selected chip, focus and the one figure that matters. Everything else is neutral. (Source sites: plum.)
3. **Semantic direction colours are separate from the accent:** yellow-green = up/positive, clay/orange-red = down/negative.
4. **Numbers are always monospace + tabular-nums.** Labels are sentence case, small, muted — mono only for meta (dates, units, counts).
5. **Hairline everything.** 1px borders in `--line`; almost no shadows; cards separated by border + slight surface shift.
6. **Charts are quiet:** thin 1.5–2px lines, faint gridlines, last point emphasised with a dot, area fill ≤ 20% opacity fading to 0.
7. **Every figure carries context:** date chip, unit, delta vs a stated period, source line.
8. Density: Variant A = airy editorial; Variant B = dense terminal.

### 1b. Overrides — unslop rules win over the source sites

The source sites are kept below as an extraction record. When building, apply these instead (from *unslop* by Damir Sokolovsky, [@heydamir](https://x.com/heydamir), CC BY 4.0):

| Source-site habit | Rule to apply |
|---|---|
| UPPERCASE mono eyebrows, card titles, table headers with wide tracking | Sentence case, normal tracking. Mono only for dates, units, counts. |
| Sparkline / mini bars inside every KPI card (macrodatahub "Headline indicators") | **Stat cards are numbers:** label, figure (28–32px mono 500), change with what it compares to. Sparklines live only in list/table rows (gallery C04–C07 as row visuals, K01 for the card). |
| Grid of equal cards, each with a chart of the same size | One main chart per screen (≥ ⅔ width, 280–360px tall). Other data blocks are smaller and of a different kind: a ranked list, a short table. Vary widths (8/4, 7/5, 12). |
| Plum accent, several accent shades in one chart (purple heat ramp, purple donut) | Teal accent used on one thing per chart. Other series use the quiet palette (§2.2). Sequential ramps run neutral → teal. |
| Teal = "up" | Up = yellow-green, so it never reads as the accent |
| `PRO`, `QUÝ`, "CHUYÊN SÂU · MIỄN PHÍ" badges | Remove, or one quiet text label where it changes what the user can do |
| Gradient promo button in the sidebar ("Kết nối AI qua MCP") | Plain raised surface button with a hairline, or remove |
| Emoji / glyphs as icons (🔖 🔒 ⚠ ⤓) | lucide line icons, 16px, stroke 1.5, colour of the text role |
| Bold 700 group rows, 600 serif headings | Weights 400–500, 600 only for rare emphasis. Hierarchy from size and colour. |
| Spacing like 13px, 9px, 14px radius mixes | 4px grid; radius controls 8, cards 12, panels 16, nested = outer − padding |
| Every card with a shadow | Dark: surface steps + hairline only. Light: `0 1px 2px rgba(0,0,0,.05)` at most |

Signature detail of this product: the **ring-and-dot** marker (ring = comparison point, dot = latest). Use it anywhere a value sits inside its own history, and nowhere else.

---

## 2. Colour tokens

Dark is the primary theme. Light theme switches via `:root[data-theme="light"]` (sites use `data-theme="dark"`; either way works).

### 2.1 Core (CSS — copy as is)

```css
:root { /* LIGHT */
  --paper:#fbfaf7; --paper-2:#faf7f0;
  --surface:#ffffff; --surface-2:#f6f4ef; --row-hover:#fcfaf4;
  --ink:#1b1a17; --ink-2:#56524a; --ink-3:#8c887d; --ink-4:#b3aea2;
  --line:#e9e5dc; --line-strong:#d8d3c8;
  --accent:#0f766e; --accent-deep:#115e59; --accent-fill:#0f766e; --on-accent:#ffffff;
  --accent-wash:#e6f2f0; --accent-wash-2:#d3e9e5;
  --up:#3f7d2c;   --up-ink:#3f7d2c;  --up-line:#6a9a4f;
  --down:#b4442c; --down-ink:#b4442c; --down-line:#c46b55;
  --clay:#b4442c; /* = down, kept for legacy class names */
  /* chart semantic */
  --pos:#4d8a2f; --pos-wash:rgba(77,138,47,.13);
  --neg:#c2512f; --neg-wash:rgba(194,81,47,.13);
  --grid:#eeebe3; --past:#b3ad9f; --mid:#c4bfb3;
  --fill-top:rgba(15,118,110,.14); --fill-bottom:rgba(15,118,110,0);
  /* heat ramps (table cell backgrounds) */
  --pos-1:#eef3ea; --pos-2:#dde8d2; --pos-3:#c4d9b4; --pos-4:#a7c78e;
  --neg-1:#f6ece7; --neg-2:#efd7cf; --neg-3:#e4beb1; --neg-4:#d39e8d;
  /* sequential ramp q0 (low) → q4 (high): neutral → teal */
  --q0:#e7e5df; --q1:#c9d9d5; --q2:#8fbab3; --q3:#4f978e; --q4:#0f766e;
  /* chart series: c1 leads (accent), the rest stay quiet */
  --c1:#0f766e; --c2:#a8844e; --c3:#687789; --c4:#7f9a78; --c5:#a29e94; --c6:#b0786a; --c7:#8b84a3;
  --shadow-card:0 1px 0 rgba(27,26,23,.03),0 18px 40px -32px rgba(27,26,23,.24);
  --shadow-pop:0 1px 2px rgba(27,26,23,.05),0 14px 34px rgba(27,26,23,.12);
}
:root[data-theme="dark"] {
  --paper:#161514; --paper-2:#1f1d1a;
  --surface:#1d1c1a; --surface-2:#242320; --row-hover:#221f1b;
  --ink:#f0efec; --ink-2:#c3c2b7; --ink-3:#8f8c83; --ink-4:#6b665c;
  --line:#2f2d29; --line-strong:#3d3a35;
  --accent:#45b5aa; --accent-deep:#7fd0c7; --accent-fill:#45b5aa; --on-accent:#0b1514; /* dark text on the fill: white fails 4.5:1 */
  --accent-wash:#16302d; --accent-wash-2:#1d3d39;
  --up:#9ccc7a;   --up-ink:#9ccc7a;  --up-line:#86b874;
  --down:#ef8a72; --down-ink:#ef8a72; --down-line:#e0897a;
  --clay:#ef8a72;
  --pos:#8cc56a; --pos-wash:rgba(140,197,106,.16);
  --neg:#e2704f; --neg-wash:rgba(226,112,79,.16);
  --grid:#2a2926; --past:#6b675f; --mid:#57534c;
  --fill-top:rgba(69,181,170,.18); --fill-bottom:rgba(69,181,170,0);
  --pos-1:#1c271d; --pos-2:#24361f; --pos-3:#2e4a27; --pos-4:#3d6332;
  --neg-1:#2b1e1a; --neg-2:#3d2620; --neg-3:#55322a; --neg-4:#714034;
  --q0:#2c2b28; --q1:#24403c; --q2:#2d6660; --q3:#3b8d84; --q4:#5cc2b7;
  --c1:#45b5aa; --c2:#b8955c; --c3:#8a96a8; --c4:#8fae91; --c5:#8f8b83; --c6:#c08b7b; --c7:#a397bf;
  --shadow-card:0 1px 0 rgba(0,0,0,.3),0 18px 40px -30px rgba(0,0,0,.6);
  --shadow-pop:0 1px 2px rgba(0,0,0,.35),0 14px 34px rgba(0,0,0,.45);
}
```

Source sites' accent was plum: light `#5d2a64`, dark `#c79ccd` (fill `#8f5a99`); up was teal `#008c82`/`#13a596`. Variant B dark is a touch darker: `--paper:#141311; --surface:#1c1a17; --surface-2:#23211d; --line:#2d2a25; --ink:#ece7dc; --ink-2:#bdb6a8; --ink-3:#8d877b; --accent:#cfa6d8; --accent-fill:#7d3f88`.

### 2.2 Chart series palette

**Applied (unslop): one series leads in teal, the rest stay quiet.** Use as many as the data needs; if only one series matters, colour the others `--mid` / `--past`.

| # | Dark | Light | Role |
|---|------|-------|------|
| 1 | `#45b5aa` teal | `#0f766e` | the series the screen is about |
| 2 | `#b8955c` muted ochre | `#a8844e` | second series |
| 3 | `#8a96a8` slate | `#687789` | ratio line on the right axis |
| 4 | `#8fae91` sage | `#7f9a78` | stack segment |
| 5 | `#8f8b83` warm grey | `#a29e94` | stack segment / "khác" |
| 6 | `#c08b7b` muted clay | `#b0786a` | stack segment |
| 7 | `#a397bf` dusty mauve | `#8b84a3` | stack segment |

Bar race / ranked bars: the focus entity in teal, every other bar `--mid`. Donut: the leading share in teal, the rest neutral steps.

**Source record — measured from the dulieukinhte canvas** (do not use as-is):

| # | Dark | Light (suggested) | Typical use |
|---|------|-------------------|-------------|
| 1 | `#cfa6d8` lilac | `#5d2a64` | main series (loans, net interest income) |
| 2 | `#c08a3e` ochre | `#a8742c` | 2nd series (deposits, fees, net profit) |
| 3 | `#3d6e8f` steel blue | `#36597d` | ratios / line on right axis (ROE, growth %) |
| 4 | `#6b8f5e` sage | `#5f9a6e` | 4th series (other income) |
| 5 | `#7a6f9b` muted violet | `#6a5f8b` | stacked extra |
| 6 | `#b8860b` dark gold | `#a87b0c` | stacked extra / reference |
| 7 | `#9c4a2c` clay | `#9c4a2c` | stacked extra / negative |

Other named accents seen: floor `#1b8aa0`/`#4fc0d6`, ceiling `#7a3c9e`/`#c08ad8`, reference `#a87b0c`/`#e0b54a` (VN stock price colours: TC = gold, Trần = violet, Sàn = cyan, up = green, down = red).

Chart chrome (dark): gridline `#2a2723`, axis line `#3d3933`, axis label `#8d877b`, tooltip text `#bdb6a8`.

---

### 2.3 Themes (palette templates)

The header picks the theme (`:root[data-palette]`), the light / dark mode and the font set (§3.1). All three are remembered in the browser; the default is **teal, light, Be Vietnam Pro**. Under the header, a theme sheet shows every role of the current theme.

**Each theme defines the full role set**, following impeccable "colorize" (roles, not a bag of swatches):

| Group | Tokens | Rule |
|---|---|---|
| Background | `--paper` page, `--surface` card, `--surface-2` raised / input, `--row-hover` | One neutral ramp (unslop graphite / warm / ink, or a tint at very low chroma) |
| Text | `--ink` primary, `--ink-2` secondary, `--ink-3` muted | Muted ≥ 4.5:1 on card (WCAG AA) |
| Lines | `--line` = text at ~9%, `--line-strong` ~16%, `--grid` ~5.5% | Explicit colours, not alpha, so contrast is stable |
| Highlight | `--accent` (= `--accent-fill`, `--c1`), `--on-accent`, `--accent-wash` | Exactly one; ≥ 4.5:1 on card and with its on-colour |
| Sequential range | `--q0…--q4` | OKLab blend from a near-neutral to the accent; chroma falls off at the light end |
| Diverging range | `--neg-4…--neg-1 · surface · --pos-1…--pos-4` | OKLab blend from the card to up / down |
| Series | `--c1…--c7` | c1 = accent; c2–c7 OKLCH L 0.58 (light) / 0.72 (dark), C 0.06, hues 70 / 250 / 140 / neutral / 30 / 300 |
| Direction | `--up` / `--pos`, `--down` / `--neg` | Text-safe (≥ 4.5:1); never the accent's hue |

| Theme | Neutral ramp (source) | Highlight light / dark | Up / down light |
|---|---|---|---|
| `teal` | warm grey (incumbent) | `#0f766e` / `#45b5aa` | `#3f7d2c` / `#b4442c` |
| `cobalt` | unslop **ink** `#f5f7fa` / `#0b0d14` | `#2952cc` / `#7d9cf0` | `#15803d` / `#dc2626` |
| `forest` | green-grey, design-taste **Forest** (deep green + bone + amber) | amber `#b45309` / `#f0a650` | `#15803d` / `#dc2626` |
| `graphite` | unslop **graphite** `#fafafa` / `#141415`, design-taste **monochrome** | ink `#171717` / `#ededed` | `#15803d` / `#dc2626` |
| `plum` | unslop **warm** `#f7f4ee` / `#161513` | `#5d2a64` / `#c79ccd` (source sites) | `#3f7d2c` / `#b4442c` |

**Not used:**
- a green or red highlight, because it clashes with up / down
- purple-to-blue glow
- the beige + brass + espresso family (design-taste ban)

**Adding a theme:** add 10 anchors to `THEMES` in `tools/themes_gen.py`: page, card, raised, 3 texts, accent, on-accent, up, down. Run it and paste the output into the palette block. Then add the name to `PALETTES`. The script prints the contrast checks.

## 3. Typography

### 3.1 Font sets (header picker)

All type reads three roles, `--font-ui`, `--font-num` (tabular figures) and `--font-display`; ECharts reads the same variables. Every set has a Vietnamese subset on Google Fonts. The gallery self-hosts them (`vendor/fonts/fonts.css`), and the browser downloads a face only when it is used. To add a set, add its woff2 files and `@font-face` rules there, then one entry in `FONTS`.

| Key | UI | Figures | Display | Character |
|---|---|---|---|---|
| `bvp` (default) | Be Vietnam Pro | IBM Plex Mono | Spectral | Vietnamese-first, editorial headings |
| `inter` | Inter | JetBrains Mono | Inter | neutral, standard |
| `plex` | IBM Plex Sans | IBM Plex Mono | IBM Plex Sans | precise, technical (unslop) |
| `jakarta` | Plus Jakarta Sans | JetBrains Mono | Plus Jakarta Sans | warm, friendly |
| `grotesk` | Space Grotesk | JetBrains Mono | Space Grotesk | bold, playful (unslop) |


> **Applied (§1b):** all labels sentence case with normal tracking; headings Spectral **500** (not 600); UI weights 400–500; mono only for figures, dates, units and counts. The tables below record what the source sites do.

### Variant A — Editorial (macrodatahub)

| Role | Font | Size / weight | Notes |
|------|------|---------------|-------|
| H1 page title | **Spectral** (serif) | 47px / 600, lh 1.04, ls -0.024em | 2 lines, e.g. "United States / economic data" |
| H2 section | Spectral | 23px / 600, ls -0.01em | |
| H3 card title | Spectral | 17–24px / 600 | |
| Body | **Be Vietnam Pro** | 14.2px / 400, lh 1.55, `--ink-2` | |
| Eyebrow / label | **IBM Plex Mono** | 10–11px / 400–500, UPPERCASE, ls 0.13em, `--ink-3` | "LEAD INDICATOR", "UPDATED · NOV 29, 2026" |
| KPI value | IBM Plex Mono | 25px / 500 (cards), ~44px / 400 (lead) | unit after in 11px `--ink-3` |
| Small data / axis | IBM Plex Mono | 10px | |

Google Fonts: `Spectral:wght@600`, `Be+Vietnam+Pro:wght@400;500;600`, `IBM+Plex+Mono:wght@400;500`. All support Vietnamese.

### Variant B — Terminal (dulieukinhte)

| Role | Font | Size / weight |
|------|------|---------------|
| H1 | system sans (`-apple-system, "SF Pro", Inter, "Segoe UI", Roboto`) | 33px / 600, ls -0.01em |
| Body / labels | system sans | 13.8px / 400; bold row labels 700 |
| Table numbers | `ui-monospace, "SF Mono", Menlo, Consolas` | 13px, `tabular-nums` |
| Table header | system sans | 10.9px / 500, UPPERCASE, ls 0.06em, `--ink-3` |
| Card title | mono | 11px UPPERCASE ls 0.1em |
| Headline figure | mono | 17px / 600 ("11,7 nghìn tỷ đồng") |
| Ticker | mono | 26px / 600 ("TCB"), price 20px |

---

## 4. Shape, spacing, elevation

- Radius: **4px** (chips, inputs, small badges) · **8–9px** (cards in B, buttons) · **12–14px** (cards in A) · **999px** (pills, segmented control).
- Border: `1px solid var(--line)` everywhere; `--line-strong` for inputs / hovered cards.
- Shadow: only `--shadow-card` on A cards; B has none. Popovers use `--shadow-pop`.
- Spacing scale: 4 / 8 / 12 / 16 / 24 / 32 / 48. Card padding 16–20px (A), 8×12 header + 12–16 body (B).
- Focus: 2px ring in `--accent` at 40% alpha.

---

## 5. Layout

### Variant A — top-nav dashboard
- **Sticky 2-row top nav**: row 1 = 52px (logo · country switcher pill with flag · search with "AI ⌘K" badge · theme / language / edit icon buttons); row 2 = 42px (category menus with chevron dropdowns · "All categories +11" button right).
- Container max-width **1280px**, 20px gutters.
- Page order: breadcrumb (mono uppercase) → "● UPDATED · date" → **economy switcher chip row** (selected = filled accent pill) → **hero** (vertical side tab with country code "US" rotated, 3px accent left rule; eyebrow; serif H1; 3–4 line intro) → **stat strip** (4 columns separated by vertical hairlines: label mono-uppercase / value mono 18px) → **The read-out** card → **Headline indicators** (lead card full width + KPI card grid) → **Cycle monitor** table → **Yield curve** panel → **Full catalogue** (bar list + donut, then 3-col list of category cards) → **Sources** → footer.
- Grid: KPI cards 3 columns for first row, then 4 columns; gap 12px. Collapse to 2 → 1 col.

### Variant B — sidebar app shell
- **Left sidebar 268px** (collapsible to 76px): logo, gradient promo button (clay→orange, the only gradient), segmented switch ("Dữ liệu vĩ mô / Cổ phiếu"), search, tree nav (icon + label + count badge right in mono; active item = `--accent-wash` bg + 2px accent bar at left edge; sub-items indented, no icon), "THÔNG TIN" group at bottom, status footer "● 108 bảng · miễn phí".
- Main: breadcrumb uppercase → top-right action buttons (outline pill 9px radius: "Đăng nhập", theme, "Góp ý") → H1 → meta line (Nguồn · Cập nhật cuối) → content.
- Content is full-width; tables and chart cards stretch.

---

## 6. Components

### 6.1 Chips / tabs
- **Selector chips** (economy, data form): pill, 1px line border, `--ink-2`; selected = `--accent-fill` bg (A) or `--ink` bg with `--paper` text (B).
- **Tabs with numeric index** (B): "Tổng quan 1 · Kỹ thuật 2 · Tài chính 3" — index in small mono `--ink-3`; active = `--ink` text + 2px accent underline. Premium tab = boxed with "QUÝ" accent badge + "PRO" outline badge.
- **Sub-tabs** + right **segmented control** (Năm | Quý): pill container `--surface-2`, active segment `--surface` raised.

### 6.2 Badges
- Date chip: mono 10px, `--surface-2` bg, 4px radius ("Oct 2026", "Q3 2026").
- Frequency tag: mono 9px UPPERCASE outlined ("QUARTERLY", "MONTHLY", "DAILY").
- Count badge: mono 10px in rounded box `--surface-2`.
- Exchange tag: "HOSE" mono, teal-wash bg.
- Feature tag: "◈ CHUYÊN SÂU · MIỄN PHÍ" mono uppercase, green-wash bg, green text.

### 6.3 KPI card (A — "Headline indicators")

> **Superseded by §1b / gallery K01:** a stat card holds label, figure and change-with-reference only. The sparkline variants below are kept as row visuals for watch lists and tables (gallery C04–C07).
```
┌───────────────────────────────┐
│ Title (sans 14 / 600)  [Oct 2026]│  ← date chip right
│ subtitle (12, --ink-3)            │
│                                    │
│ 4.1 %          ▲ +0.36 pp          │  value mono 25px; delta mono 12 / 600
│                vs previous month   │  delta context 10px --ink-3
│ ▁▂▃▅▆▇█▇▆▅ (sparkline 40px tall)  │
│ Source: FRED (…)  (10px, ellipsis) │
└───────────────────────────────┘
```
- Delta: `▲` in `--pos`, `▼` in `--clay`; units "pp" for rates, "%" for growth, "pts" for indices, "×" for ratios; "• unchanged" in `--ink-3`.
- Sparkline type is picked by data: line (levels), bars (rates/periodic changes, last bar highlighted in accent), diverging bars teal/clay (flows that can be negative), area teal/clay split at zero (oscillators).
- Whole card is a link; hover = `--line-strong` border + `--shadow-card` lift.

### 6.4 Lead indicator card (A)
Full-width. Eyebrow "LEAD INDICATOR" · serif title · subtitle. Right: huge mono value + unit, below "date ▲ +0.25 pp vs 3 months ago". Chart 220px tall (see §8.1). Footer strip of 4 stats separated by vertical hairlines: ONE YEAR AGO · LOW SINCE yyyy · HIGH SINCE yyyy · SOURCE.

### 6.5 "The read-out" summary card (A)
- Title serif; 2px accent top border.
- Stacked 100% bar (8px tall, 2px radius): Rising teal / Unchanged grey / Falling clay + legend with mono counts.
- Two lists "At the top of their recent range" / "At the bottom…": label left, mini range slider right (track gradient `--q0→--q3`, white dot = position).

### 6.6 Cycle monitor table (A)
Columns: INDICATOR (name 14/600 + date 10 mono) · LATEST (mono right-aligned + unit) · POSITION IN ITS RANGE · LAST 12 READINGS.
- **Range bar**: min label — track — max label (mono 10px), period "2021–2026" under. Hollow ring = value 1 year ago, white filled dot = latest; segment between them coloured teal (rising) or clay (falling).
- **Heat strip**: 12 small squares (10×14px, 2px gap), colour = quintile of value within those 12 readings (`--q0`…`--q4`); last square outlined.
- Legend above table: "○ One year ago  ● Latest  Low ▢▢▢▢▢ High".
- **Full-option version = gallery T03**:
  - Quick-filter pills with counts: Tất cả · Đang tăng · Đang giảm · Gần đỉnh (≥ P80) · Gần đáy (≤ P20); click again to clear.
  - Toolbar: search · **Khoảng** reference window (1 / 3 / 5 / 10 năm / toàn bộ) · **So với** comparison point for the ring (1 / 3 / 6 / 12 tháng trước) · **Dải** strip length (6 / 12 / 24 kỳ) + strip colour scale (rank within strip, or position within the window) · **Màu** segment colouring by direction (up teal / down clay) or by good/bad (each indicator carries "higher is good / lower is good / neutral") · sort (by group, position high→low / low→high, biggest move = |change| ÷ window span, A→Z) + "Nhóm theo danh mục" toggle · Mở tất cả / Đóng tất cả · CSV export.
  - Columns: indicator (+ date · category) · latest + unit · change vs comparison point (▲/▼, "pp" for % units) · range bar with window label and percentile "P78" · heat strip.
  - Category header rows when grouped. A ring that falls outside the window is drawn dashed at the edge.
  - Row click / Enter expands a detail row: window sparkline with min, max and mean lines, ring + dot, and stats (latest, comparison value, mean, min/max, percentile, good direction).
  - Change direction is taken from the rounded, displayed change, so "▼ −0" never appears.
  - **Gom kỳ** (same 3-step menu as §7): Theo tháng / quý / năm × giá trị kỳ × biến đổi. Default "Tự động": each indicator carries a kind. Policy rate, credit growth and M2 are `stock` (period end). FDI disbursement is `flow` (sum). Prices and growth indices are `mean` (period average). Everything after it (reference window, comparison point, heat strip, sparkline, percentile) runs on the aggregated periods.
    - Window stays in years and is converted to periods.
    - "So với" options that are not a whole number of periods are disabled (e.g. "1 tháng trước" under Quý). Switching period resets an invalid choice to "1 năm trước".
    - Sum-like values drop a partial latest period (FDI shows Q3/2026, not a 1-month Q4/2026). Other values keep it and mark it `Q4/2026*`.
    - Transforms such as "% so với cùng kỳ" switch the unit to % and the change to pp.

### 6.7 Catalogue (A)
- "Tables by indicator group": 2-column list — index mono `04` · label · horizontal bar (accent, 6px, rounded) · count mono right. Sorted desc.
- Donut "By frequency": thick ring (≈18px), centre = big mono total + "DATA TABLES" caption; sequential accent ramp; legend with square swatch + count right.
- Category cards: header `01  GDP  [9]` (index mono, serif title, count badge); rows = link text + frequency tag right, hairline separators.

### 6.8 Stock header (B)
Card: ticker mono 26px accent · company name · exchange tag + sector · search box "Tìm cổ phiếu khác". Price row: big mono price coloured by direction, "▲ 200 · +0,99%", then TC / TRẦN / SÀN columns (label mono uppercase 10px, value coloured gold / violet / cyan). Meta line 11px mono `--ink-3`.

### 6.9 Empty-state / onboarding banner (B)
Bordered card with icon box left: "**Biểu đồ đang trống.** Bấm **Vẽ biểu đồ** ở một chỉ tiêu…" + outline pill button "Xem hướng dẫn ⌄". Coach-mark tooltip: accent-filled pill "↗ Nhấn để vẽ biểu đồ" with connector line to the target checkbox.

---

## 7. Data table (Variant B) — features

Hierarchical **tree table** with indicators as rows and dates/periods as columns (newest first).

**Toolbar** (one row, items divided by vertical hairlines, icons + labels 12px):
| Control | Behaviour |
|---------|-----------|
| 🔍 search | filter rows by indicator name |
| GOM KỲ: Không ▾ | aggregate period: none (daily) / month / quarter / year |
| ⇅ Thứ tự gốc ▾ | sort: original · largest first · smallest first · A→Z · Z→A; toggle "Bỏ nhóm cha, xếp hạng chung" (flatten tree); note "children stay inside parent" |
| ☰ HIỆN TỚI CẤP: 2 ▾ | tree depth to expand |
| <> Nhúng bảng | embed code |
| 🕑🔒 | full history (paywalled) |
| ⤓ ▾ | export .xlsx / .csv / .json / .md |
| ⚠ (clay) | report data error |
| Mở rộng tất cả / Thu gọn tất cả | expand / collapse all (financial statements) |

**Data-form chips** above toolbar: "Giá trị · Ngày (Vietcombank)", "(MB)", "(BIDV)" — switch dataset/series family.

**Table anatomy**
- Header row: `--surface-2`, 38px, uppercase 10.9px `--ink-3`; date columns mono.
- Row height 38px, bottom border `--line`; hover `--row-hover`.
- Sticky first column (resizable via drag handle `‖`) + sticky header; table body scrolls inside its own container.
- Column 0: checkbox "add to chart" (selected rows become series in the chart above).
- Group rows: `▾ Tiết kiệm [14]` — caret, bold label, count badge; children indented 16px per level with tree guide lines (`└` connectors, `--line`).
- Financial statements: roman numerals for level 1 ("IV. Tiền, vàng gửi…"), arabic for level 2; long labels truncated with ellipsis.
- Numbers: mono, right-aligned, VN format `1.234,5`; negatives in `--down-ink` with minus sign (`-10.498,4`); empty cell blank (not "0" or "—").
- Units declared once above the table: "ĐƠN VỊ: TỶ ĐỒNG" (mono uppercase).

**Working references in `chart-gallery.html`** (filter chip "Bảng"):
- **T01** data table: search with match highlight · Gom kỳ = period (none / month / quarter / year) × method (table below); a caption under the toolbar states the active period, method and formula, and the linked chart plots the aggregated columns · sort (original, largest, smallest, A→Z, Z→A) + "Bỏ nhóm cha, xếp hạng chung" (flattened rows show "· group name") · Hiện tới cấp N · collapsible groups with child count · resizable sticky first column · sticky header · data-form chips switch dataset · checkbox per row draws a linked spline chart above (empty-state banner when nothing is ticked) · embed code popover · export CSV / JSON / Markdown (xlsx and full history shown locked) · report-error button.
- **T02** financial statement: tabs (Cân đối kế toán / Kết quả kinh doanh) · Năm/Quý segmented control · search · Mở rộng tất cả / Thu gọn tất cả · group rows show the sum of their children · negatives in `--down` · unit line above.
- **T03** full cycle monitor (§6.6), **C15** static cycle monitor, **C16** heat table.
- **Gom kỳ = 3 choices** (menu columns "1 · Gom theo kỳ / 2 · Giá trị kỳ / 3 · Biến đổi"). Each period is a calendar month / quarter / year with [start, end) bounds. Observations may be irregular dates (T01) or reporting periods (T02, where `cfg.span` says what one observation stands for).

  **2 · Giá trị kỳ** (how one period is reduced)

  | Base | Formula |
  |---|---|
  | Tự động theo loại chỉ tiêu | rows tagged `kind: 'stock'` (balance-sheet items) take the closing value, rows tagged `kind: 'flow'` (income / cash-flow items) take the sum. Disabled when rows carry no kind. Default for financial statements. |
  | Cuối kỳ / Đầu kỳ | last / first observation in the period |
  | Trung bình | Σ v ÷ n |
  | BQ gia quyền theo số ngày | Σ(v × days in effect) ÷ Σ days. A value stays in effect until the next observation, including a value carried in from the previous period. Never extrapolated past the latest date. |
  | BQ gia quyền theo số dư | Σ(v × balance) ÷ Σ balance over observations in the period. Needs a `bal` series per row; disabled otherwise. |
  | Nhỏ nhất / Lớn nhất / Tổng / Số quan sát | min / max / Σ v / count |

  **3 · Biến đổi** (applied across the resulting period series)

  | Transform | Formula |
  |---|---|
  | Lũy kế (cộng dồn) | running total from the first period |
  | Lũy kế từ đầu năm | running total, resets each calendar year |
  | 12 tháng gần nhất (TTM) | Σ of periods inside the 12 months ending at the period end. Blank until 12 months of data exist. |
  | Bình quân đầu – cuối kỳ | (previous + current) ÷ 2. Average balance for ROAA / ROAE. |
  | Chênh lệch / % so với kỳ trước | current − previous; (current ÷ previous − 1) × 100 |
  | Chênh lệch / % so với cùng kỳ | against the period exactly one year earlier |

  **Rules**
  - A grouped period holding fewer source periods than a full one (e.g. 2026 with 3 of 4 quarters) gets a `*` in the header, a tooltip "Chưa đủ kỳ: 3/4" and a note in the caption.
  - For sum-like values, comparisons (kỳ trước, cùng kỳ, bình quân) skip partial periods, so no "+353%" from comparing a full year with a single quarter. Closing balances stay comparable.
  - The caption under the toolbar always shows period · base · transform with the formula.
  - Display: averages get one extra decimal; differences and % get a "+" sign; % shows "%"; count has no decimals.
  - `chart-gallery.html?selftest` checks 26 hand-computed cases: every base method, every transform, quarterly flow vs stock, and partial years.
- **T02 aggregation**: source data is quarterly, Q4/2021 … Q3/2026. The "Năm" view is derived like a filing: flows = sum of 4 quarters, stocks = Q4 closing. In "Quý" mode, Gom kỳ → Năm with "Tự động" reproduces the annual view exactly; TTM at Q4 equals the full-year figure.
- Implementation: the aggregation engine is shared top-level code (`aggColumns(dates, {agg, span, fmt})`, `aggValues(series, dates, cols, {fn, tf})`, `aggMenu(st, …)`). It is used by `treeTable` (T01, T02) and the cycle monitor (T03). One `treeTable(root, cfg)` function; `cfg.tools` picks toolbar items (`search, agg, sort, depth, expand, embed, history, export, report`, with `|` = divider and `>` = push right).

---

## 8. Charts

Library: **A = hand-rolled SVG** (static, no tooltip); **B = Apache ECharts on canvas** (tooltip on hover). Either can implement all specs below.

### 8.1 Lead line / step chart (A)
- Line 2px `--accent`; step interpolation for policy rates, straight for others.
- Area fill linear gradient `--fill-top` → `--fill-bottom`.
- Y gridlines only, `--grid`, 1px; y labels mono 10px left; x labels = years only.
- **"1y ago" marker**: hollow circle on line + thin vertical line to x-axis + mono label "1y ago" above.
- **Last point**: 5px filled accent dot with 3px halo ring (`--accent` 25%).

### 8.2 Sparklines (A KPI cards)
40–48px tall, no axes, no grid. End dot. Bars: 2px gap, `--accent` 35% opacity, last bar full accent. Diverging bars: `--pos` above 0, `--clay` below.

### 8.3 Yield curve panel (A)
Left (2/3): line chart by maturity (1M…30Y) — current curve accent with dots, year-ago curve `--past` 1.5px no dots; below it a bar chart "Change over the year at each maturity, percentage points" (teal bars, value label on max bar). Legend: "— Nov 25, 2026  — One year ago   %/yr".
Right (1/3, `--surface-2`): status pill "NEAR FLAT", one-sentence interpretation, "TERM SPREADS" list — label mono, value mono bold signed, a centred-zero bar (teal positive / clay negative).

### 8.4 ECharts panels (B, company KPIs)
Panel = card with header row: title mono UPPERCASE left, unit/frequency "tỷ đồng · quý" right `--ink-3`. Body: "Lãi thuần · Q3/26" caption → headline **mono 17px "11,7 nghìn tỷ đồng"** + delta "+17,9% so cùng kỳ" in `--up-ink` → legend (square swatches, 11px) → chart 230px → one-line takeaway sentence below.

Chart types used:
- **Stacked column** (income by source; loans by sector with a **total line + dots** on top).
- **Grouped column + line on right % axis** (pre-tax profit / net profit bars + ROE line; loans / deposits bars + credit growth line).
- X: quarters "Q4/23 … Q3/26"; Y left abbreviated "5.000 / 10 N / 15 N" (N = nghìn); right axis "%".

Base ECharts options:
```js
const t = { // dark
  text:'#8d877b', grid:'#2a2723', axis:'#3d3933', tipBg:'#1c1a17', tipText:'#bdb6a8',
  palette:['#cfa6d8','#c08a3e','#3d6e8f','#6b8f5e','#7a6f9b','#b8860b','#9c4a2c'],
};
const base = {
  color: t.palette,
  textStyle: { fontFamily: 'ui-monospace, SFMono-Regular, Menlo, monospace', color: t.text, fontSize: 11 },
  grid: { left: 48, right: 48, top: 16, bottom: 28 },
  legend: { show: false },            // legend is rendered in HTML above the chart
  xAxis: { type:'category', axisLine:{lineStyle:{color:t.axis}}, axisTick:{show:false} },
  yAxis: [
    { type:'value', splitLine:{lineStyle:{color:t.grid}}, axisLabel:{formatter: v => fmtShort(v)} },
    { type:'value', splitLine:{show:false}, axisLabel:{formatter:'{value}%'} },
  ],
  tooltip: { trigger:'axis', backgroundColor:t.tipBg, borderColor:'#3d3933', borderWidth:1,
             textStyle:{color:t.tipText, fontSize:12}, axisPointer:{type:'shadow'} },
};
// series defaults: bar → barMaxWidth 18, barGap '20%'; line → lineStyle.width 2, symbol 'circle', symbolSize 4, smooth false
```
Tooltip content: bold period ("Q2/25"), then rows `● name ........ 700,8 N tỷ đồng` (value right-aligned mono).

### 8.4b Data explorer chart (B, table page — e.g. Vietcombank deposit rates)
Empty until the user ticks rows in the tree table (§7); each ticked row adds a series. State is kept in the URL: `?lines=<rowId>.<type>.<hex>..<axis>~…&r=<years>` (type `s` line, `k` same-period bars, `r` bar race).
- **Toolbar** (one row above the plot): accent-outlined button "⟋ So sánh dữ liệu" with overlapping colour dots + count badge + caret · "Khoảng thời gian: [3 năm ▾]" (1 / 2 / 3 năm) · right: icon buttons fullscreen / save image / embed `<>` · outline "🔖 Lưu biểu đồ [VĨ MÔ]" · filled accent "Chia sẻ biểu đồ".
- **Series panel** (popover from "So sánh dữ liệu", left of plot): title "SO SÁNH DỮ LIỆU / 3 chỉ tiêu trên biểu đồ"; one card per series with drag handle, coloured left border, colour dot, chart-type picker, "Trục − 1 +" axis index stepper, "Trái | Phải" axis side toggle, × remove. Footer: "ƒx Tạo dữ liệu mới" (derived series by formula), toggle "Số cuối" (last-value labels), reset.
- **Chart-type picker** (modal "Chọn loại biểu đồ", icon tiles 3 per row, active = accent outline):
  - THEO THỜI GIAN: Đường · Cột · Miền · Cột xếp chồng · Cột chồng 100% · Đua cột
  - SO SÁNH CÙNG KÌ: Cạnh nhau (x = T1…T12, one bar per year) · Xếp chồng (per year, stacked). Other series are hidden in this mode, noted in the chart title line.
- **Plot style**: smooth spline lines 1.75px, no markers; series colours `#3a6ea5` blue, `#b5524a` red, `#4e8a6b` green (then palette §2.2); last value printed at the right end in the series colour (mono 10px); x labels `MM-YYYY` every quarter; y from a round floor (not 0); faint watermark text top-right; legend at the bottom with long series names ("VN - Lãi suất tiết kiệm 12 tháng Vietcombank (%/năm)"), paginated "◀ 1/2 ▶" when it overflows.
- **Tooltip**: `trigger: 'item'` (nearest series only) + dashed vertical crosshair; date on line 1 (mono, `--ink-3`), then `● series name …… 4,6`.
- **Bar race**: horizontal bars sorted by value, value label at bar end, ▶ play button + timeline slider under the plot.
- Gallery: C17 (explorer), C18 (same-period), C19 (bar race), C20 (100% stacked), C21 (stacked area), C22 (same-period stacked: one column per year, months stacked cumulatively with a light→dark accent ramp, year total + latest month labelled).

### 8.4c Extra single charts from the ECharts examples (gallery C23–C38)

Gallery runs **ECharts 6.1.0** (latest release on github.com/apache/echarts, 2026-05-19). C38 needs v6 (axis breaks). Every chart keeps §1b: one accent, quiet others, sentence case, mono figures, VN number format.

| ID | ECharts example | Use for | Encoding rules |
|---|---|---|---|
| C23 | Waterfall Chart | profit bridge, GDP growth contributions | Stacked bars with a transparent base. Start total `--past`, end total accent, increases `--pos`, decreases `--neg`. Signed labels on top. Y axis starts at 0. |
| C24 | Bar Chart with Negative Value | trade balance by partner, net flows | Horizontal, sorted by value. Colour by sign. Label at the bar end on its own side. |
| C25 | Basic Candlestick / ShangHai Index | Profile → Kỹ thuật tab | Up `--pos`, down `--neg`. MA20 in accent, MA5 `--past`. Volume in a second grid at 45% opacity. Linked axis pointer. |
| C38 | Intraday Chart with Breaks | intraday price / index (HOSE, HNX) | Time axis with `breaks: [{start: 11:30, end: 13:00, gap: 0}]` (v6). Reference price (TC) is a dashed neutral line with an inside label. |
| C26 | Confidence Band | forecasts | Actual solid accent, forecast dashed accent. 80% band as a stacked area (`lower` invisible + `upper − lower` filled with `--fill-top`). Tooltip switches between actual and forecast. |
| C36 | Error Bar on Cartesian (custom series) | forecast ranges by institution, target-price ranges | `renderItem` draws the low–high line and caps in `--mid`. Point estimate as an `--ink` dot. Target as an accent markLine. |
| C27 | Life Expectancy and GDP + Linear Regression | provinces / firms on two metrics | Bubble size = √population. One focus entity in accent with a label, the rest `--mid` at 75%. Least-squares line dashed `--ink-3`, computed in JS. |
| C28 | Boxplot | spread across banks or firms per period | Quartiles computed in JS (Tukey 1.5 IQR whiskers), outliers as a small scatter. Latest period accent, others neutral. |
| C37 | Histogram (custom) | Screener (L07) distribution | 5-point bins, gap 6%. Bins inside the active filter in accent, others `--mid`. Count of selected / total as a text line. |
| C29 | Calendar Heatmap | daily turnover, foreign flows | Calendar coordinate starting Monday, VN day / month names. Ramp `--q0…--q4`. Weekends stay empty (no session). |
| C30 | Correlation Matrix (Heatmap) | relations between indicators | Diverging `--neg` → `--surface-2` → accent. Values printed in cells. Diagonal neutral. |
| C31 | How $3.7 Trillion is Spent (treemap) | budget structure, market cap by sector | Two levels, no drill. Focus group `--accent-wash` with an accent border, other groups `--surface-2`. Value in mono under the name. |
| C32 | Basic Sankey | exports product → market, revenue → spending | Focus source node accent, other sources `--past`, targets `--c3`. Links take the source colour at 28% opacity. Hover focuses adjacency. |
| C33 | Bump Chart (Ranking) | rank over time | Inverse Y axis 1…N. Focus line 3px accent, others 1.5px `--mid`. End labels carry the names. |
| C34 | Area Pieces + Line with Marklines | policy cycles, events | `markArea` periods in `--surface-2` with labels top-left. Events as a dashed `--ink-3` markLine. |
| C35 | Large scale area + DataZoom | long daily series (FX, gold) | `sampling: 'lttb'`. Slider in neutral, with the selection in `--accent-wash`. **Wheel zoom only with Ctrl** (`zoomOnMouseWheel: 'ctrl'`) so the page still scrolls. |

Not taken from the examples, on purpose:
- pictorialBar, polar, themeRiver, funnel. They are decorative, or a plain bar / line reads better (unslop).
- Gauge, 3D and radar were added later on request as C40, C42 and C43 (§8.4d), with the limits written there.
- Geo / choropleth. It needs a Vietnam province GeoJSON from a trusted source, so it is a follow-up.

### 8.4d More single charts (gallery C39–C44)

Added on request. C23 already covers the waterfall. Use C40, C42 and C43 only under the limits in the table, because a bar, a progress bar or C27 usually reads better.

| ID | ECharts example | Use for | Encoding rules and limits |
|---|---|---|---|
| C39 | Radial Tree | credit-institution system, group structure, sector tree | `layout: 'radial'`, no expand / collapse, no roam. Nodes are hollow `--mid` circles, and the focus node is filled accent with an `--ink` label. Middle-level labels are hidden so they do not overlap, and the tooltip shows the path. Lines are `--line-strong`. |
| C40 | Progress Gauge | one target only (credit vs quota, disbursement) | 240° arc, 8px, `--grid` track, accent progress. No pointer, ticks or labels. Mono figure in the centre with "% of target" under it; the comparison point goes in the gap at the bottom. Never several gauges in a row: use bars. |
| C41 | Matrix (v6) + heatmap | sector × quarter growth, rate by term × bank | `matrix` coordinate system with tree headers: `x: [{value:'2025', children:[…]}]`. Headers `--surface-2`, cells ramp `--q0…--q4` via a hidden visualMap, values in mono. Under 560px (`media` query), header widths shrink and cell values move to the tooltip. |
| C42 | Scatter3D (echarts-gl 2.1.0) | three metrics at once | Needs `echarts-gl` and the canvas renderer, lazy-loaded when the card scrolls into view. No environment or autorotate, zoom off, focus point accent, others `--past`. Only when the third dimension matters; the default is C27 bubbles. |
| C43 | Basic Radar | bank scorecard vs industry median (Profile L05) | At most 2 polygons: focus solid accent with a 12% fill, benchmark dashed `--ink-3` with no fill. Polygon grid, no split areas. One max per axis, and write the scale of inverted metrics (100 − CIR). |
| C44 | Gradient Stacked Area | deposit mix by term, loans by group | Each layer fades **within its own hue** (top 40% → bottom 5%), never hue to hue. The focus layer sits at the bottom in accent, the others `--c3`, `--c5`, `--mid`. Short legend names so the legend fits on one line. |

### 8.4e Prompt (Prompt button on each card)

**Prompt** opens a dialog that shows the prompt as markdown, with a **Copy markdown** button. It has two remembered switches, **Tiếng Việt / English** and **ECharts / Không thư viện**. **Xem prompt** in the bottom bar opens the same dialog for every selected card.

**The prompt is self-contained.** It never mentions card IDs, this file, the gallery URL or token names. Charts are named by their generic type, and colours appear as a role plus hex, e.g. "accent #0f766e". Any AI can use it without this pack.

| Section | Contents |
|---|---|
| Title + **My data** | The goal and a slot for the user's data (a description, or a table that follows the data layout) |
| **Required** | Tech (ECharts 6.1 script tag, or plain HTML / CSS / JS with SVG) · 3 hard rules (one accent, units + one number format, source under every chart) · per chart: type and description, use, **data layout** (§12: sample table + meaning of each column), **encoding** derived from the live chart (series type, stacking, step / smooth, colour role + hex, width, area, right axis, axes, colour scale), visible columns for tables · metadata rule |
| **Reference option** (required) | The chart's real ECharts option, with every style setting (grid margins, font sizes, line widths, label positions, tooltip, mark lines, gradients) and colours annotated by role (`"#0f766e" /* accent */`). Only `data` / `links` / `nodes` arrays shrink to their first item plus a count. With **Không thư viện** it is labelled a spec to read sizes and positions from, not code to import; this is what gets an AI's output close to the gallery |
| **Card layout** (required, when the card has more than a chart; the prompt title becomes "Dựng thẻ") | Says it is a complete card, not just a chart. Full `article.card > .body` skeleton, only the CSS rules of its own classes, and a `:root` block with the values of every variable those rules use. KPI cards (C04–C07) add how the figure, change, badge and sparkline derive from the series. Tested: pasting the prompt's HTML + CSS + option into an empty page reproduces the card. Skeleton of the card body (title, subtitle, period badge, big figure, change, legends, controls) with the chart slot marked, plus the CSS rules those classes use. Applies to K01, C04–C08, C12, C14, C17, C19 |
| **Required behaviour** (interactive cards) | T01, T02, T03, C17, C19: tick-to-chart (empty until ticked), search, sort + flatten, tree depth, expand / collapse, sticky header, export, and for tables the full 3-step period aggregation with its formulas and partial-period rules |
| **Optional** | Per chart: zoom, legend, reference lines / periods / markers, end labels, controls, the ECharts example it derives from · style (fonts, weights, hairlines, dark theme, 375px; "skip if you have a design system") · palette as `role: light / dark` |

**Layout prompts** (an L-card in the selection) add:
- the question the dashboard answers
- the grid and its steps
- a **slot table**: `slot | role | chart | description | source`, with a `<source name, update date>` placeholder to fill
- the other non-chart blocks
- full required specs for every chart placed in a slot
- **swap rules** and a "placed from my selection" list

**Slots and roles** (`SLOTS`, `roleOf` in the gallery):

| Role | Charts that fit |
|---|---|
| `kpi` | stat card row, progress gauge |
| `main` | trend / comparison charts (most C-cards) |
| `side` | ranked bar list, donut, read-out, signed bars, radar, sparklines; any main chart at small size |
| `table` | T01–T03, cycle monitor, heat table |

| Layout | Slots (default chart) |
|---|---|
| L01 Overview | kpi (K01) · main (C01) · side (C14) · table (T03) · side (C12) |
| L02 Detail | main (C01) · table (T01) · side (C12) |
| L03 Explorer | main (C17) · table (T01) |
| L04 Comparison | main (C03) · table (T01) · side (C12) |
| L05 Profile | kpi (K01) · main (C11) · side (C43) · table (T02) |
| L06 Monitor | table (T03) · side (C12) |
| L07 Screener | main (C37, small) · table (C16) |
| L08 Brief | kpi (K01) · main (C01) · side (C12) |

**How selected cards are placed:**
1. Into the slot whose default is that card.
2. Otherwise into the first free slot with the same role.
3. A main chart can also go into a free side slot.
4. Otherwise it becomes an extra full-width row under the main chart.

The dialog shows one select per slot, listing only charts that fit. Changing one rewrites the prompt.

Swap rules written into the prompt:
- Swap only within a role.
- There is one accent main chart per screen; when it is replaced, the old one moves to a side slot or is dropped.
- A chart with no matching slot becomes a new row under the main chart.
- On every swap, switch the data to the new chart's layout.

The prompt uses hyphens only.

### 8.4f Studio (click a chart, or "Tùy chỉnh")

A dialog for one component, from top to bottom:

1. **Preview: always the whole card.** A card that is more than one chart (KPI cards C04–C07, the yield curve C08, the explorer C17, the race C19) is shown complete at its gallery width, with every chart in it. Options apply to its main chart.
   - On C04–C06, once the data is edited, the big figure, change and period follow the table.
   - Table cards (T01–T03, C15, C16) show a scrollable copy of the table inside the preview frame, never over the data editor.
   - For cartesian line / bar charts, the preview redraws from the table.
   - Exceptions: C08, C17, C19, C23, C25, C26, C36, C38. They use helper series, timelines or their own state, so they keep the designed sample.
   - Every other card shows its gallery render. The table then is the data layout to prepare.
2. **Data**, editable as **Bảng / CSV / JSON**. All three edit the same table: `{cols, rows}`.
   - Buttons: + row, + series (wide charts), **Template CSV** download (UTF-8 BOM, opens in Excel), **Nhập file** (CSV / TSV / JSON; Excel → save as CSV), **Khôi phục**.
   - Pasting from Excel works, because tabs are detected.
   - Numbers accept `1234.5` or `1.234,5`.
   - The grid shows 200 rows; the CSV and JSON tabs hold everything.
3. **Options**, one line each: checkbox, label, and the control on the same line (shown only when checked). A checked option adds exactly one line to the prompt; a text option left empty adds nothing. Each chart gets only the options that fit it, in three groups:

   | Group | Options | Shown when |
   |---|---|---|
   | **Applied to the preview** | title, x / y axis labels | the chart has visible axes |
   | | data labels (last / max-min / all), plus a label fill line below it: none / series / accent / up-down / soft; text colour is always picked for contrast | line or bar series (not the waterfall, which has its own) |
   | | legend (top / bottom / hidden) | two or more named series |
   | | grid (none / horizontal / both; ticking it picks the choice that visibly changes the chart), reference line (value, label; added to the chart's own marks) | a value axis |
   | | value-axis range: min and max on one line; an empty side stays automatic, a reversed range is flagged and ignored; X on horizontal bars, the left axis on dual-axis charts | a value axis |
   | | sort descending | one editable bar series |
   | | zoom + pan | 24 or more points, or a time axis |
   | **This chart only** | `SPECIAL[id]`, 0–2 items, e.g. C01 comparison marker, C09 100% stacked, C04–C07 "compare with", C25 MA windows, C37 bin width, T01 open level, T03 default window, focus item | defined for that card |
   | **General** | unit, decimals (1 / 0 / 2), source, current fonts, light + dark colours (and the title, for cards without axes) | always |

   - A ticked list option always holds a value, so the panel, the preview and the prompt agree.
   - **Label placement** (`placeLabels`): a line's last value goes right of its end; peaks above, troughs below; a rising point leans up-left, a falling one up-right; bars past their tip (below when negative); stacked values inside the segment, hidden if it is too small. Bars widen to fit labels, crowded series label every n-th point, the value axis gets headroom, and with a line on a second axis the bar axis is stretched so the line sits above the bars. The same rules go into the prompt line.
   - Sample data of a KPI card ends on the figures printed on the card (`pin`).
   - Values are remembered **per chart**, so a title typed for one never shows on another. Fonts and colours are the two shared choices.
   - **Dropped** from the old list of 24: takeaway line, tooltip type, number format, height, PNG button, accessibility, no-animation, 375px, a separate dark-theme item (merged into colours), and the duplicated "from this chart" list.
   - To add a chart-specific option, add one entry to `SPECIAL` in the gallery: `[key, vi, en, control, null, [hint vi, hint en]]`, where control is empty (checkbox), `'text'`, `'number'` or a select list.
4. **Prompt.** Required: tech, 3 rules, type, use, **the user's data** (markdown table up to 60 rows, otherwise CSV up to 500 rows), encoding read from the preview, metadata rule. Then **Chosen options** only. VI / EN and ECharts / no library switches; Copy markdown.

### 8.5 Small analytic visuals (A)
- 100% stacked status bar (§6.5), range slider (§6.6), heat strip (§6.6), horizontal bar list + donut (§6.7).

---

## 9. Number & text formatting

| Case | Variant A (EN) | Variant B (VI) |
|------|----------------|----------------|
| Decimal / thousands | `1,234.5` | `1.234,5` |
| Large values | `40.77 trn USD`, `412.33 bn USD`, `+165 k` | `11,7 nghìn tỷ đồng`, `856,6 N`, axis `15 N` |
| Delta rate | `▲ +0.25 pp` | `+0,99%` |
| Delta context | `vs previous month`, `year on year`, `vs 3 months ago` | `so cùng kỳ` |
| Period | `Oct 2026`, `Q3 2026`, `Nov 29, 2026` | `Q3/26`, `20-10-2026`, `Phiên 30/11/2026` |
| Unit display | value + small unit after (`4 %/yr`, `2.85 %`) | unit line above table / header right |
| Sign | always show `+` on positive deltas | same |

Arrows: `▲` up, `▼` down (filled triangles), coloured by meaning, not by sign (e.g. unemployment ▼ can be "good" but sites still use clay for down — keep simple: sign-based).

---

## 10. Interaction & micro-details

- Theme toggle (sun/moon icon), language toggle "EN", search with `⌘K`.
- Hover: rows `--row-hover`; cards border to `--line-strong`; links → `--accent`.
- Menus/popovers: `--surface` bg, `--line-strong` border, 8px radius, `--shadow-pop`, section label mono uppercase, ✓ before active item.
- Long labels: single-line ellipsis in tables and source lines.
- Data freshness everywhere: "Data loaded Nov 29, 2026, 22:55 UTC" mono right of section titles.
- Paywalled actions shown but locked with 🔒 + upsell card (accent price, mono).

---

## 11. Dashboard layouts

Every page in this product is one of eight dashboard types. Pick the type from the **question the page answers**, then follow its anatomy. Wireframes for all eight are in `chart-gallery.html` (filter chip "Layout", IDs L01–L08). Rules follow *unslop* (§1b).

### 11.0 Rules shared by every type

**Shell**
- **App pages** (Detail, Explorer, Profile, Monitor, Screener): left sidebar 248px, collapsible to 72px. Content is fluid, page padding 24–32, capped at 1440px.
- **Editorial pages** (Overview, Brief): the 2-row top nav (52 + 40px) and a 1280px container.
- **Page header** (56–64px):
  - Title is the context, not a greeting: "Việt Nam · Tháng 10/2026", "Lãi suất huy động Vietcombank".
  - Meta line in muted mono: nguồn · cập nhật.
  - At most one primary action on the right (Tải dữ liệu, Lưu), the rest as icon buttons.
- **Period / filter bar**: sits directly under the header and is sticky on scroll. It holds the time range, Gom kỳ (§7) and the comparison. It sits in one place per page, not repeated inside every card.

**Grid and rhythm**
- 12-column grid. Gap is 24 on editorial pages and 16 on dense app pages.
- Card padding 20 (16 in dense tables). Radius: cards 12, controls 8, panels 16.
- Space between sections 32–48, inside a section 12–16. Everything sits on the 4px grid.
- Vary widths. Allowed splits: 12, 8 + 4, 7 + 5, 9 + 3 (filter / TOC rails). Never three equal chart cards side by side.

**Hierarchy**
- **One main chart per screen.** It is the largest thing, spans ≥ ⅔ of the content width, is 280–360px tall and carries the accent.
- Everything else that shows data is smaller and of a different kind: a ranked list with thin bars, a short table, a stat row. It is never a second chart of the same size.
- **Stat row**: 3–4 stat cards of equal height. Each holds a label, a figure (28–32px mono 500) and a change with its reference ("+0,4 pp so với tháng trước"). No icons, sparklines or mini bars (gallery K01).
- **Small multiples** are the one exception to "one chart". A grid of the same metric with the same scale for N entities counts as one visual. It is allowed in Comparison only.
- **Colour**: one accent per chart, on the series or entity the page is about. Other series use the quiet palette (§2.2). Up / down colours only carry direction.

**States** — every data block has four:
- Loading: a skeleton at the final size, with no shimmer loop.
- Empty: one sentence on what to do. Example: "Tick một chỉ tiêu trong bảng để vẽ biểu đồ".
- Error: what failed plus a retry action.
- Partial: periods marked `*` (§7).

**Mobile (< 720px)**
- Stack in reading order: header → filter bar (collapses into one "Bộ lọc" button) → stat row (2 × 2) → main chart → secondary blocks → tables.
- Tables keep the name column and the 2–3 newest columns and scroll horizontally. No text below 11px.

**Copy**
- Sentence case and no exclamation marks.
- Every change names its reference.
- Units are declared once per block.

### 11.1 The eight types

| ID | Type | Question it answers | Unit of focus | Main visual | Source-site example |
|---|---|---|---|---|---|
| L01 | **Overview** · Tổng quan | Toàn cảnh đang thế nào? | many indicators of one economy / sector | lead indicator chart (C01) | macrodatahub country page |
| L02 | **Detail** · Chi tiết chỉ tiêu | Một chỉ tiêu diễn biến ra sao? | one series | large time-series chart with range + Gom kỳ | indicator page |
| L03 | **Explorer** · Bảng dữ liệu | Tôi cần số liệu cụ thể, tự chọn để vẽ | one dataset, many rows | tree table (T01) with linked chart on top | dulieukinhte Vietcombank |
| L04 | **Comparison** · So sánh | A so với B, C thế nào? | 2–8 entities, one metric | one chart with all entities, focus entity in accent (C03) | multi-bank / multi-country view |
| L05 | **Profile** · Hồ sơ | Thực thể này là ai, khỏe không? | one company / bank / country | key panel chart (C09–C11) under identity header | dulieukinhte TCB |
| L06 | **Monitor** · Theo dõi | Có gì thay đổi bất thường? | a watch list | dense monitor table (T03) | cycle monitor |
| L07 | **Screener** · Sàng lọc | Thực thể nào thỏa điều kiện? | a universe filtered to a result set | results table, with a small distribution chart above | stock screener |
| L08 | **Brief** · Bản tin | Kỳ này có gì quan trọng? | one period's story | one wide chart inside a reading column | monthly macro note |

### 11.2 Anatomy per type

**L01 Overview**
- Header: economy / sector switcher, period, "cập nhật".
- Stat row: 4 headline figures (GDP, CPI, tín dụng, tỷ giá).
- 8 + 4: lead indicator chart (C01) | read-out list (C14: rising / falling counts plus "gần đỉnh / gần đáy" lists).
- 12: cycle monitor (T03, compact: 8–12 rows, link "Xem tất cả").
- 12: catalogue. Group list with counts (C12) plus category cards. Use a donut only if the shares matter.
- Avoid: a wall of equal KPI cards with sparklines, which is what the source site does. Turn them into the stat row plus the monitor table.

**L02 Detail**
- Header: indicator name, latest value large (mono 32), change with reference, source, "Tải dữ liệu".
- Sticky bar: khoảng thời gian (1–3–5–10 năm, toàn bộ) · Gom kỳ · so sánh với (kỳ trước / cùng kỳ / chỉ tiêu khác).
- 8 + 4: main chart (C01/C02, ring-and-dot for the comparison point) | stats list: thấp / cao / trung bình / phân vị, then lần công bố tới.
- 12: period table, newest first, with change columns (T01 single-row mode).
- 7 + 5: methodology note | related indicators (list with the latest value).

**L03 Explorer**
- Sidebar: dataset tree (groups with counts, current item marked).
- Header: dataset name, nguồn, cập nhật cuối.
- Explorer chart (C17). It shows the empty-state banner until rows are ticked and holds at most 8 series.
- Data-form chips (Giá trị · Ngày (Vietcombank) / MB / BIDV), then the table toolbar (T01).
- Tree table fills the remaining height: sticky header and first column, internal scroll.

**L04 Comparison**
- Header: entity picker chips (max 8, focus entity first), metric, period.
- 12: main chart of all entities on one axis (C03 / C17). The focus entity is teal and the others are `--mid` until hovered.
- 8 + 4: comparison table (latest, change vs kỳ trước, vs cùng kỳ, rank) | ranked bars for the latest value (C12, focus in accent).
- 12, optional: small multiples, the same metric and scale for each entity, 4 per row.
- Avoid: one colour per entity at full saturation. That is a rainbow, and nothing leads.

**L05 Profile**
- Identity header: name, ticker / code, sector, exchange as plain text. Price or headline figure with its change. Reference values (TC / trần / sàn) as muted mono.
- Tabs with counts: Tổng quan · Tài chính · Kỹ thuật · Kế hoạch · Hồ sơ.
- Overview tab:
  - stat row (3–4: thu nhập, lợi nhuận, ROE, nợ xấu);
  - 8 + 4: main panel chart (C11 grouped + right-axis line) | key ratios list;
  - further panels as a single column of full-width panels (C09, C10), each with a one-line takeaway.
- Tài chính tab: statement table (T02) with Năm / Quý and Gom kỳ "Tự động".

**L06 Monitor**
- Header: watch-list name. Quick-filter pills with counts: đang tăng / đang giảm / gần đỉnh / gần đáy.
- Toolbar: khoảng, so với, gom kỳ, màu, sắp xếp.
- 9 + 3: monitor table (T03) with inline row expand | "Thay đổi đáng chú ý" list (the 5 biggest moves, each linking to its row).
- The ring-and-dot range bar is the moment of this page. Keep everything around it neutral.

**L07 Screener**
- 3 + 9: filter rail 240–280px (criteria groups, sliders with mono values, "Đặt lại") | results.
- Results header: count ("128 / 1.612 mã"), sort, columns picker, save screen.
- Distribution chart (120–160px) of the main criterion, with the selected range in accent and the universe in `--mid`.
- Results table: sticky header, numeric columns right-aligned, heat cells (C16) only for the criteria columns.

**L08 Brief**
- Editorial shell. Reading column 680px, with a TOC / key-figures rail of 240px on the right (9 + 3 at 1280).
- Title is the period and the claim, e.g. "Tháng 10/2026: tín dụng tăng nhanh nhất từ đầu năm". Then date and author meta.
- 3 key figures inline (stat row, compact).
- Paragraphs, with one main chart breaking out to the full container width. Secondary visuals stay inside the column (C12 list, a short table).
- Each chart has a one-line takeaway caption and a source line.

### 11.3 Picking the type

- Many indicators, no single focus → **Overview**. If the user mainly scans for change → **Monitor**.
- One series → **Detail**. One dataset with many rows the user picks from → **Explorer**.
- One entity with many facets → **Profile**. Several entities, one metric → **Comparison**.
- A universe to narrow down → **Screener**. A story for a period, read top to bottom → **Brief**.

Prompt template:
> Build an **L05 Profile** dashboard for `<entity>` per DESIGN-SPEC §11.2, dark theme, data `<…>`. Stat row K01, main chart C11, statements T02 with Gom kỳ "Tự động". Follow §1b.

---

Layout and override rules adapted from *unslop* by Damir Sokolovsky ([@heydamir](https://x.com/heydamir)), CC BY 4.0.

---

## 12. Data layout for charts

Rules for every chart:
- **Use long format**: one row per observation (period × series × value). Wide format (one column per series) is fine up to 8 series. The correlation matrix needs wide format.
- **Periods**: ISO `YYYY-MM-DD` or `YYYY-MM`; quarters `Q3/2026`; years `2026`. Sort ascending.
- **Raw numbers**: a dot as the decimal mark, no thousands separator, no unit inside the cell. Formatting happens at display time.
- **Metadata** outside the table: indicator name, unit, source, update date, and `kind` (`stock` balance / `flow` / `mean` rate), which decides period aggregation (§7).
- **Missing values**: an empty cell, never 0. For days with no trading, leave the row out.
- **Hierarchy**: `parent` / `parent_id` columns; leave them empty at the root.
- **Let the chart compute derived values**: moving averages, quartiles, bins, correlation, ranks and cumulative sums. Do not pre-compute them.

| Layout | Columns | Charts |
|---|---|---|
| `ts1` single series | date, value | C01, C02, C04, C05 |
| `signed` | date, value (±) | C06, C07 |
| `daily` | date (trading days), value | C29, C35 |
| `events` | date, value + table start, end, label | C34 |
| `tsN` long multi-series | date, series, value | C03, C17, C21, C44 |
| `comp` composition | period, group, value | C09, C10, C20 |
| `dual` two axes | period, metric, value, unit (`%` → right axis) | C11 |
| `seasonal` | year, month, value | C18, C22 |
| `yield` | asof, tenor, tenor_months, value | C08 |
| `cat` / `catSigned` | category, value | C12, C13 / C24 |
| `race` | period, entity, value | C19 |
| `rank` | period, entity, rank | C33 |
| `kpi` | label, value, unit, change, change_unit, vs | K01 |
| `cycle` | indicator, group, date, value, unit, kind (≥ 5 years) | C14, C15, T03 |
| `heat` | indicator, period, value (change) | C16 |
| `ohlc` | date, open, high, low, close, volume | C25 |
| `intraday` | time, price, ref_price | C38 |
| `forecast` | date, actual, forecast, lower, upper | C26 |
| `range` | entity, low, point, high | C36 |
| `bubble` / `xyz` | entity, x, y, size, focus / entity, x, y, z | C27 / C42 |
| `dist` raw observations | group, entity, value | C28, C37 |
| `corr` wide | date + one column per indicator | C30 |
| `matrix` | row_group, row, col_group, col, value | C41 |
| `tree` | parent, name, value (leaves) | C31, C39 |
| `flow` | source, target, value | C32 |
| `gauge` | value, target, reference | C40 |
| `radar` | entity, metric, value, max (≤ 2 entities) | C43 |
| `bridge` | step, value, type (start / delta / end) | C23 |
| `treetable` | id, parent_id, name, unit, date, value | T01 |
| `statements` | item_id, parent_id, item, kind, period, value | T02 |

Each prompt carries the matching layout plus the meaning of each column (`SHAPES` in the gallery).

### 12.1 Sample = what the chart shows

Prompts and the studio take the sample from the data the card is actually drawing (`shownTable`), checked in this order:
1. **A registry** for charts built from helper data: C07, C08, C17, C19, C23, C26, C36, C37, C38.
2. **Option extractors**: category line / bar, candlestick + volume, calendar / cartesian / matrix heatmap, scatter, scatter3D, tree / treemap, sankey, radar, gauge, boxplot, pie, time axis.
3. **The DOM** for HTML cards: stat cards, bar list, read-out, and any table, keeping the tree level and group columns.
4. **The `SHAPES` sample**, only if nothing above applies.

The prompt shows 6 rows and up to 8 columns; the studio shows everything. Where the display is derived (boxplot quartiles, histogram bins), a note names the raw data to load instead.

### 12.2 Label overlap guard

`safeLabels()` runs on every gallery and studio render. It adds `labelLayout: { hideOverlap: true }` to any series with labels or marks, and `axisLabel.hideOverlap` to category axes, so colliding labels drop out instead of stacking. The reference option in the prompt carries the same settings.
