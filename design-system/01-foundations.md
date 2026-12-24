# Foundations

The rules everything else is built from: principles, colour, type, space,
elevation, icons, motion and accessibility. Component specs are in
[components/](components/README.md). Token source files are in
[tokens/](tokens/).

## 1. Design principles

The current north star, "The Home Office", stays: a tidy desk where everything
is within reach. These eight principles say how the refresh gets there. When
two of them conflict, the lower number wins.

1. **Typing is the fast path.** Every editable surface can be driven from the
   keyboard from start to finish. Nothing takes a click that could take none,
   and nothing asks for a confirmation the user did not need. Visual polish
   never costs a keystroke.
2. **The numbers are the interface.** Money is the content. Amounts are
   right-aligned in tabular figures, and the chrome around them stays quiet.
3. **Edit where you read.** A value is changed in the place it is shown: in the
   cell, in the row, in a popover anchored to it. Modals are for work that has
   no home on the page.
4. **Focus is never lost.** Focus is always visible, and after every save,
   delete, add or dismiss it lands somewhere chosen on purpose, ready for the
   next key.
5. **Undo, don't ask.** Reversible actions happen at once and offer Undo.
   Confirmation is kept for the few things that cannot be undone or that the
   user has deliberately protected.
6. **One purple.** The primary purple marks the primary action, the current
   selection and focus. Everything else is ink on paper.
7. **Native where it is native.** On a phone the app follows the platform:
   bottom tabs, sheets, 44px targets, safe areas, the expected keyboard. On a
   desktop it follows the spreadsheet and the ledger.
8. **Plain words, obvious next step.** Labels say what things do. Empty screens
   say what to do first. Budgeting terms are explained where they first appear.

## 2. Colour

### 2.1 Architecture

The token layers the app already has are kept:

```
palette  ->  foundation tokens  ->  component tokens
ink500       textTertiary           formInputTextPlaceholder
```

- **Palette** (`tokens/tokens.json`, `palette`): raw steps. Never used in a
  component.
- **Foundation tokens**: the roles below. This is the only layer the refresh
  defines. Where a role already exists in
  `component-library/src/themes/source/colors.ts` it keeps its name, so the
  migration is a value change.
- **Component tokens**: the existing `buttonPrimaryBackground`,
  `tableRowBackgroundHover` and so on keep working as aliases of foundation
  tokens. New components reference foundation tokens directly. Custom themes
  keep working because they override the same CSS variables.

`tokens/tokens.css` is generated from `tokens.json` by
`tools/build_tokens.py`, which also re-checks every contrast pair and fails if
one drops below its minimum.

### 2.2 Palette

**Purple** is the brand and is unchanged: `#8719e0` (purple500) is the accent
in light, `#9446ed` (purple400) in dark and midnight.

**Ink** replaces both the navy and the gray ramps. It is a single neutral
scale tinted a few degrees toward the purple (OKLCH hue 290, chroma 0.004 to
0.02), so the accent sits on surfaces that belong to it. All three themes draw
from this one ramp.

| Step   | Hex       | Step   | Hex       | Step    | Hex       |
| ------ | --------- | ------ | --------- | ------- | --------- |
| ink25  | `#fbfbfe` | ink300 | `#aaa9b5` | ink750  | `#302f39` |
| ink50  | `#f5f5fa` | ink400 | `#898894` | ink800  | `#25242d` |
| ink75  | `#f0eff5` | ink450 | `#7a7985` | ink850  | `#1b1b23` |
| ink100 | `#e7e7ee` | ink500 | `#6b6a77` | ink900  | `#14131a` |
| ink150 | `#dcdbe4` | ink550 | `#605f6b` | ink950  | `#0c0b11` |
| ink200 | `#cac9d3` | ink600 | `#52515d` | ink1000 | `#060509` |
|        |           | ink700 | `#3d3b47` |         |           |

**Green, red, orange and blue** keep their existing ramps. They are used only
for money and status.

### 2.3 Themes

Three themes ship today and all three are specified: **light**, **dark** and
**midnight**. "System default" continues to pick light or the user's preferred
dark theme.

One elevation rule holds in every theme: **the page is the furthest back, and
a surface gets lighter as it rises.** Dark is a soft charcoal. Midnight is true
black for OLED screens and low light.

**Surfaces**

| Token                | Light               | Dark             | Midnight         |
| -------------------- | ------------------- | ---------------- | ---------------- |
| `backgroundPage`     | `#f5f5fa` ink50     | `#14131a` ink900 | `#000000` black  |
| `background`         | `#ffffff` white     | `#1b1b23` ink850 | `#0c0b11` ink950 |
| `backgroundRaised`   | `#ffffff` white     | `#25242d` ink800 | `#14131a` ink900 |
| `backgroundSunken`   | `#fbfbfe` ink25     | `#14131a` ink900 | `#000000` black  |
| `backgroundHover`    | `#f0eff5` ink75     | `#25242d` ink800 | `#14131a` ink900 |
| `backgroundActive`   | `#e7e7ee` ink100    | `#302f39` ink750 | `#1b1b23` ink850 |
| `backgroundSelected` | `#f2ebfe` purple100 | `#2d2352`        | `#221a40`        |

**Lines and focus**

| Token           | Light               | Dark                | Midnight            |
| --------------- | ------------------- | ------------------- | ------------------- |
| `border`        | `#e7e7ee` ink100    | `#302f39` ink750    | `#25242d` ink800    |
| `borderStrong`  | `#cac9d3` ink200    | `#3d3b47` ink700    | `#302f39` ink750    |
| `borderControl` | `#898894` ink400    | `#7a7985` ink450    | `#7a7985` ink450    |
| `focusRing`     | `#8719e0` purple500 | `#a368fc` purple300 | `#a368fc` purple300 |

**Text**

| Token           | Light            | Dark             | Midnight         |
| --------------- | ---------------- | ---------------- | ---------------- |
| `text`          | `#14131a` ink900 | `#f0eff5` ink75  | `#e7e7ee` ink100 |
| `textSecondary` | `#52515d` ink600 | `#cac9d3` ink200 | `#cac9d3` ink200 |
| `textTertiary`  | `#6b6a77` ink500 | `#aaa9b5` ink300 | `#aaa9b5` ink300 |
| `textDisabled`  | `#aaa9b5` ink300 | `#6b6a77` ink500 | `#6b6a77` ink500 |

**Accent**

| Token              | Light               | Dark                | Midnight            |
| ------------------ | ------------------- | ------------------- | ------------------- |
| `accent`           | `#8719e0` purple500 | `#9446ed` purple400 | `#9446ed` purple400 |
| `accentHover`      | `#7a0ecc` purple600 | `#8719e0` purple500 | `#8719e0` purple500 |
| `accentActive`     | `#690cb0` purple700 | `#7a0ecc` purple600 | `#7a0ecc` purple600 |
| `accentContrast`   | `#ffffff` white     | `#ffffff` white     | `#ffffff` white     |
| `accentText`       | `#8719e0` purple500 | `#b990ff` purple200 | `#b990ff` purple200 |
| `accentBorder`     | `#8719e0` purple500 | `#a368fc` purple300 | `#a368fc` purple300 |
| `accentSubtle`     | `#f2ebfe` purple100 | `#2d2352`           | `#221a40`           |
| `accentSubtleText` | `#690cb0` purple700 | `#dac4ff` purple150 | `#dac4ff` purple150 |

**Money**

| Token            | Light              | Dark               | Midnight           |
| ---------------- | ------------------ | ------------------ | ------------------ |
| `numberPositive` | `#0c6b58` green800 | `#65d6ad` green300 | `#65d6ad` green300 |
| `numberNegative` | `#cf1124` red600   | `#ff9b9b` red200   | `#ff9b9b` red200   |
| `numberNeutral`  | `#6b6a77` ink500   | `#aaa9b5` ink300   | `#aaa9b5` ink300   |

**Status**

| Token           | Light               | Dark                | Midnight            |
| --------------- | ------------------- | ------------------- | ------------------- |
| `success`       | `#27ab83` green500  | `#3ebd93` green400  | `#3ebd93` green400  |
| `successText`   | `#0c6b58` green800  | `#8eedc7` green200  | `#8eedc7` green200  |
| `successSubtle` | `#effcf6` green100  | `#0f3d3a`           | `#10302b`           |
| `successBorder` | `#65d6ad` green300  | `#147d64` green700  | `#147d64` green700  |
| `warning`       | `#e6bb20` orange500 | `#f5e35d` orange300 | `#f5e35d` orange300 |
| `warningText`   | `#87540d` orange800 | `#fcf088` orange200 | `#fcf088` orange200 |
| `warningSubtle` | `#fffbea` orange100 | `#3d3312`           | `#332b10`           |
| `warningBorder` | `#e6bb20` orange500 | `#b88115` orange700 | `#b88115` orange700 |
| `error`         | `#e12d39` red500    | `#e12d39` red500    | `#e12d39` red500    |
| `errorText`     | `#cf1124` red600    | `#ff9b9b` red200    | `#ff9b9b` red200    |
| `errorSubtle`   | `#fff1f1` red50     | `#4a1c2a`           | `#3d1620`           |
| `errorBorder`   | `#f86a6a` red300    | `#ab091e` red700    | `#ab091e` red700    |
| `info`          | `#2b8fed` blue500   | `#2b8fed` blue500   | `#2b8fed` blue500   |
| `infoText`      | `#0b5fa3` blue800   | `#8bcafd` blue200   | `#8bcafd` blue200   |
| `infoSubtle`    | `#e3f0ff` blue100   | `#0f3559`           | `#102a45`           |
| `infoBorder`    | `#66b5fa` blue300   | `#1271bf` blue700   | `#1271bf` blue700   |

**Sidebar**

| Token                     | Light               | Dark                | Midnight            |
| ------------------------- | ------------------- | ------------------- | ------------------- |
| `sidebarBackground`       | `#ffffff` white     | `#14131a` ink900    | `#000000` black     |
| `sidebarBorder`           | `#dcdbe4` ink150    | `#302f39` ink750    | `#25242d` ink800    |
| `sidebarText`             | `#25242d` ink800    | `#e7e7ee` ink100    | `#e7e7ee` ink100    |
| `sidebarTextSecondary`    | `#6b6a77` ink500    | `#aaa9b5` ink300    | `#aaa9b5` ink300    |
| `sidebarItemHover`        | `#f0eff5` ink75     | `#25242d` ink800    | `#14131a` ink900    |
| `sidebarItemSelected`     | `#f2ebfe` purple100 | `#2d2352`           | `#221a40`           |
| `sidebarItemSelectedText` | `#690cb0` purple700 | `#dac4ff` purple150 | `#dac4ff` purple150 |

**Inverse (toasts, tooltips, selection bar)**

| Token                  | Light               | Dark                | Midnight            |
| ---------------------- | ------------------- | ------------------- | ------------------- |
| `inverseBackground`    | `#1b1b23` ink850    | `#f0eff5` ink75     | `#e7e7ee` ink100    |
| `inverseText`          | `#ffffff` white     | `#14131a` ink900    | `#14131a` ink900    |
| `inverseTextSecondary` | `#cac9d3` ink200    | `#52515d` ink600    | `#52515d` ink600    |
| `inverseAccentText`    | `#b990ff` purple200 | `#690cb0` purple700 | `#690cb0` purple700 |

**Overlay**

| Token         | Light                    | Dark                  | Midnight              |
| ------------- | ------------------------ | --------------------- | --------------------- |
| `scrim`       | `rgba(20, 19, 26, 0.45)` | `rgba(0, 0, 0, 0.60)` | `rgba(0, 0, 0, 0.65)` |
| `shadowColor` | `rgba(20, 19, 26, 0.14)` | `rgba(0, 0, 0, 0.50)` | `rgba(0, 0, 0, 0.60)` |

**Charts**

| Token           | Light              | Dark               | Midnight           |
| --------------- | ------------------ | ------------------ | ------------------ |
| `chart1`        | `#7a3ff2`          | `#9887ef`          | `#9887ef`          |
| `chart2`        | `#008f76`          | `#00a888`          | `#00a888`          |
| `chart3`        | `#d4571a`          | `#e76624`          | `#e76624`          |
| `chart4`        | `#257de0`          | `#338ced`          | `#338ced`          |
| `chart5`        | `#a87900`          | `#d28e05`          | `#d28e05`          |
| `chart6`        | `#d6478a`          | `#e24d8b`          | `#e24d8b`          |
| `chart7`        | `#008a17`          | `#0aac23`          | `#0aac23`          |
| `chartOther`    | `#6b6a77` ink500   | `#898894` ink400   | `#898894` ink400   |
| `chartPositive` | `#0c6b58` green800 | `#65d6ad` green300 | `#65d6ad` green300 |
| `chartNegative` | `#cf1124` red600   | `#ff9b9b` red200   | `#ff9b9b` red200   |
| `chartGrid`     | `#e7e7ee` ink100   | `#302f39` ink750   | `#25242d` ink800   |

### 2.4 Contrast

WCAG 2.2 AA is the floor: 4.5:1 for all text including secondary text, hints
and placeholders; 3:1 for icons, control boundaries, focus rings and chart
marks. No text role is held to the large-text threshold.

The pairs that matter most are below. The complete list of checked pairs is in [tokens/contrast.md](tokens/contrast.md).

| Foreground                | Background            | Use                                | Need | Light | Dark  | Midnight |
| ------------------------- | --------------------- | ---------------------------------- | ---- | ----- | ----- | -------- |
| `text`                    | `background`          | Body text on tables, cards, inputs | 4.5  | 18.46 | 14.96 | 15.92    |
| `text`                    | `backgroundPage`      | Body text on the page              | 4.5  | 16.98 | 16.15 | 17.06    |
| `textSecondary`           | `background`          | Supporting text                    | 4.5  | 7.80  | 10.43 | 11.95    |
| `textSecondary`           | `backgroundPage`      | Supporting text on the page        | 4.5  | 7.17  | 11.26 | 12.81    |
| `textTertiary`            | `background`          | Hints, placeholders, zero amounts  | 4.5  | 5.31  | 7.37  | 8.45     |
| `textTertiary`            | `backgroundHover`     | Hints on hover                     | 4.5  | 4.65  | 6.61  | 7.96     |
| `accentContrast`          | `accent`              | Primary button label               | 4.5  | 6.47  | 4.82  | 4.82     |
| `accentText`              | `background`          | Links, accent text                 | 4.5  | 6.47  | 6.92  | 7.93     |
| `accentSubtleText`        | `accentSubtle`        | Selected pill / nav item           | 4.5  | 7.93  | 9.04  | 10.33    |
| `focusRing`               | `background`          | Focus ring on surfaces             | 3    | 6.47  | 4.84  | 5.55     |
| `focusRing`               | `backgroundSelected`  | Focus ring on a selected row       | 3    | 5.57  | 4.03  | 4.61     |
| `borderControl`           | `background`          | Input / checkbox boundary          | 3    | 3.49  | 3.99  | 4.57     |
| `numberPositive`          | `background`          | Positive amount                    | 4.5  | 6.44  | 9.59  | 10.99    |
| `numberNegative`          | `background`          | Negative amount                    | 4.5  | 5.59  | 8.48  | 9.72     |
| `numberNegative`          | `backgroundSelected`  | Negative amount, selected row      | 4.5  | 4.81  | 7.07  | 8.07     |
| `errorText`               | `errorSubtle`         | Error banner / pill                | 4.5  | 5.08  | 6.99  | 7.81     |
| `warningText`             | `warningSubtle`       | Warning banner / pill              | 4.5  | 6.13  | 10.69 | 12.02    |
| `successText`             | `successSubtle`       | Success banner / pill              | 4.5  | 6.11  | 8.63  | 10.20    |
| `infoText`                | `infoSubtle`          | Info banner / pill                 | 4.5  | 5.72  | 7.15  | 8.31     |
| `sidebarText`             | `sidebarBackground`   | Sidebar item                       | 4.5  | 15.34 | 15.00 | 17.06    |
| `sidebarItemSelectedText` | `sidebarItemSelected` | Sidebar item, current page         | 4.5  | 7.93  | 9.04  | 10.33    |
| `inverseText`             | `inverseBackground`   | Toast / tooltip text               | 4.5  | 17.11 | 16.15 | 15.00    |
| `inverseAccentText`       | `inverseBackground`   | Toast action (Undo)                | 4.5  | 6.92  | 8.06  | 7.48     |

### 2.5 Usage rules

- **Semantic tokens only.** No hex and no palette step in a component.
- **Accent budget.** Purple covers the primary action, the current selection,
  links and the focus ring. Well under 10% of any screen.
- **Money colour.** Positive amounts may use `numberPositive`, negative amounts
  `numberNegative`, zero `numberNeutral`. Colour reinforces a sign or a column;
  it is never the only signal. In the transaction table, Payment and Deposit
  are separate columns and only deposits are tinted. In the budget table, only
  a negative balance is tinted; the rest stay in `text`.
- **Status colour.** Success, warning, error and info each have a subtle fill,
  a border and a text colour that passes on the fill. Status always carries an
  icon or a word as well.
- **Selection versus hover.** Hover is a neutral tint (`backgroundHover`).
  Selection is the purple tint (`backgroundSelected`). They never share a
  colour.
- **Inverse surfaces.** Toasts, tooltips and the selection bar use the inverse
  set so they stand apart from the page in every theme.
- **Autocomplete menus use the raised surface**, like every other menu. The
  always-dark autocomplete menu is retired.
- **Charts.** Seven categorical colours in a fixed order (violet, aqua, orange,
  blue, yellow, magenta, green), assigned to an entity and never to a rank.
  More than seven series fold into "Other" (`chartOther`). Each theme has its
  own steps. The order was checked for colour-vision-deficiency separation
  (worst adjacent pair ΔE 11.8 in light, 10.1 in dark) and every step is at
  least 3:1 on its surface. Income and spending use `chartPositive` and
  `chartNegative`, which are reserved and never used for a category.

## 3. Typography

One family: **Inter Variable**, with the system UI stack as fallback. No second
typeface. Financial figures use `font-feature-settings: "tnum", "ss01", "ss04"`
(tabular digits, open digits, an unambiguous four), as today. Dates and other
numeric columns use tabular figures too.

| Role        | Size / line | Weight | Used for                                           |
| ----------- | ----------- | ------ | -------------------------------------------------- |
| amount-hero | 40 / 44     | 600    | The amount on the mobile entry sheet               |
| display     | 28 / 34     | 600    | To Budget, mobile large titles, headline balances  |
| title       | 22 / 28     | 600    | Desktop page titles, account balance               |
| subtitle    | 18 / 24     | 600    | Figures in summary and report cards                |
| heading     | 16 / 24     | 600    | Modal, sheet and card titles; mobile bar titles    |
| body-large  | 16 / 24     | 400    | Mobile body text, list rows and every mobile input |
| body        | 14 / 20     | 400    | Desktop navigation, forms, menus, dialogs          |
| compact     | 13 / 20     | 400    | Desktop tables and default desktop controls        |
| caption     | 12 / 16     | 400    | Column headers, field labels, pills, help text     |
| micro       | 11 / 16     | 500    | Key caps, tab bar labels, overlines                |

Rules:

- **Three weights:** 400 regular, 500 medium (labels, buttons, emphasis in a
  row), 600 semibold (titles, group rows, totals). 700 is retired.
- **Every size has a line height.** Rows and controls are sized by their height
  token, and text is centred inside.
- **11px is the minimum.** The 10px step is retired.
- **Mobile inputs are 16px or larger** so iOS does not zoom the page on focus.
- **No letter-spacing** except -0.01em to -0.02em on title sizes and +0.04em on
  uppercase overlines. The 0.5px tracking on 20px headings is retired.
- **Sentence case everywhere**, including buttons and column headers.
  Uppercase is used only for the small section labels inside menus.
- **Long text truncates with an ellipsis in tables** and wraps everywhere else.
  A truncated cell shows its full value in a tooltip on hover and focus.

## 4. Spacing, sizing and density

### Spacing

A 4px grid: **2, 4, 8, 12, 16, 20, 24, 32, 40, 48**. The legacy 5, 10 and 15
values are retired. 2 is for optical nudges only.

| Use                             | Value |
| ------------------------------- | ----- |
| Icon to label, inside a control | 6     |
| Between controls in a toolbar   | 8     |
| Cell padding, left and right    | 8     |
| Between a label and its field   | 4     |
| Between fields in a form        | 16    |
| Card and modal padding          | 16-20 |
| Page gutter, desktop            | 24    |
| Page gutter, mobile             | 16    |
| Between page sections           | 24-32 |

6 appears as the icon gap because 4 is too tight and 8 too loose at 13px; it is
the only off-grid value.

### Control heights

The existing `ComponentSize` names are kept and the values tightened.

| Size        | Desktop | Touch layout | Used for                                       |
| ----------- | ------- | ------------ | ---------------------------------------------- |
| small       | 24      | not used     | In-table buttons, selection bar actions        |
| medium      | 28      | not used     | Default desktop buttons and inputs             |
| large       | 32      | 44           | Form inputs in dialogs; all mobile controls    |
| extra-large | 40      | 52           | The one primary action at the foot of a screen |

### Rows

| Row                     | Height |
| ----------------------- | ------ |
| Desktop table row       | 32     |
| Desktop table header    | 30     |
| Desktop menu item       | 28     |
| Desktop sidebar item    | 32     |
| Desktop sidebar account | 28     |
| Mobile list row         | 52 min |
| Mobile transaction row  | 60     |
| Mobile tab bar          | 56     |

### Density

Desktop density is unchanged: 32px rows at 13px text. This is deliberate. The
app is table-driven and its users scan long lists; the refresh makes rows calmer
(no vertical rules, lighter dividers) without making them taller. The Schedules
table drops from 43px rows to the standard 32.

### Targets

- **Mobile:** every tappable thing is at least 44 by 44, with at least 8 between
  adjacent targets. The current 40px minimum is retired.
- **Desktop:** at least 24 by 24 (WCAG 2.5.8). Icon buttons are 28 by 28.

### Layout

- **Breakpoints** are unchanged: narrow below 512, small 512 to 729, medium 730
  to 1099, wide from 1100.
- **Desktop:** sidebar 240 by default (was 270) and still resizable, titlebar
  36, page gutter 24. Tables fill the content width.
- **Mobile:** top bar 44, tab bar 56, both extended by the safe-area insets.

## 5. Elevation, borders and radii

Flat first, as today. A surface that stays on screen gets a border. A surface
that appears and goes away may cast a shadow.

| Level   | What                                   | Treatment                                          |
| ------- | -------------------------------------- | -------------------------------------------------- |
| Page    | App background, sidebar                | `backgroundPage`, no border                        |
| Surface | Tables, cards, inputs                  | `background` and a 1px `border`                    |
| Overlay | Menus, popovers, autocompletes, toasts | `backgroundRaised`, `shadow-overlay`               |
| Modal   | Dialogs                                | `backgroundRaised`, `shadow-modal`, over a `scrim` |
| Sheet   | Mobile bottom sheets                   | `backgroundRaised`, `shadow-sheet`, over a `scrim` |

Every shadow includes a 1px ring in `border`, so overlays keep their edge in
dark themes where a shadow alone disappears. The resting card shadow is
retired: cards are flat.

**Borders**

- `border`: row dividers, card and table outlines.
- `borderStrong`: dividers that separate regions, the outline of secondary
  buttons.
- `borderControl`: the outline of inputs, checkboxes and radios. It is at least
  3:1 against its surface in every theme.
- Tables have horizontal dividers only. Vertical rules between cells are gone;
  alignment and spacing separate the columns.
- No coloured side stripes thicker than 3px, and only one use of a 3px stripe:
  the leading edge of the row being added.

**Radii**

| Token | Value | Used for                                                     |
| ----- | ----- | ------------------------------------------------------------ |
| xs    | 4     | Table cells in edit, checkboxes, key caps, chips, menu items |
| sm    | 6     | Buttons, inputs, segmented controls                          |
| md    | 8     | Cards, tables, menus, popovers, toasts, mobile controls      |
| lg    | 12    | Dialogs, grouped lists on mobile, the mobile primary button  |
| sheet | 16    | Top corners of bottom sheets (was 18)                        |
| pill  | 999   | Pills, toggles, the tab bar add button                       |

## 6. Iconography

- **One outline set.** A 24-unit grid, 1.75-unit stroke, round caps and joins,
  no fills. The three existing generations (v0, v1 solid, v2 outline) are
  consolidated: v2 is the closest match and becomes the base; icons that only
  exist in v1 are redrawn in the outline style as they are touched.
- **Sizes:** 16 in desktop controls and table cells, 20 in mobile rows and
  headers, 24 in the mobile tab bar. An icon is never scaled to an in-between
  size.
- **Colour:** an icon takes the colour of the text beside it. A lone icon uses
  `textSecondary` and never drops below 3:1.
- **Icon-only buttons** always have an accessible name and a tooltip that shows
  the shortcut where one exists. Any action that matters to a new user
  (Reconcile, Import, Filter) gets a text label, not an icon alone.
- **Meaning is consistent.** One icon per concept across the app: a circular
  arrow pair is always a schedule, two opposed arrows always a transfer, a
  padlock always reconciled.

## 7. Motion

Motion explains where something came from or confirms that something happened.
It never makes the user wait.

| Token              | Value                            | Used for                              |
| ------------------ | -------------------------------- | ------------------------------------- |
| `duration-instant` | 80ms                             | Hover, press                          |
| `duration-fast`    | 120ms                            | Menus, popovers, tooltips, focus ring |
| `duration-base`    | 200ms                            | Dialogs, toasts, row highlight        |
| `duration-slow`    | 320ms                            | Sheets and page transitions on mobile |
| `ease-out`         | `cubic-bezier(0.2, 0, 0, 1)`     | Anything entering                     |
| `ease-in`          | `cubic-bezier(0.4, 0, 1, 1)`     | Anything leaving                      |
| `ease-sheet`       | `cubic-bezier(0.32, 0.72, 0, 1)` | Sheets and pushed pages               |

Rules:

- **Input is never gated by animation.** Focus moves at once. A key pressed
  during a transition is handled as if the transition had finished. Entering
  three transactions in a row triggers no animation that the next keystroke has
  to wait for.
- **Only opacity, transform and colour animate.** Layout properties do not.
- **Desktop:** menus fade and rise 4px; dialogs fade and scale from 0.98; a
  newly saved or changed row tints with `successSubtle` and fades back over
  600ms.
- **Mobile:** sheets slide up from the bottom edge and follow the finger when
  dragged; a pushed page slides in from the right and the previous page shifts
  left by a third; leaving reverses it. Dismissals are 25% faster than entries.
- **Reduced motion:** with `prefers-reduced-motion`, movement is replaced by a
  short fade or nothing, and the row highlight appears and disappears without
  fading.
- **No decorative motion.** No count-up numbers, no bouncing, no skeleton
  shimmer.

## 8. Accessibility

WCAG 2.2 AA is the floor for every theme and both layouts.

**Colour and contrast**

- Text, including secondary text, hints and placeholders: 4.5:1 or better.
- Icons, input and checkbox boundaries, focus rings, chart marks: 3:1 or
  better.
- Nothing is conveyed by colour alone. Negative amounts carry a minus sign;
  status carries an icon or a word; chart series are labelled.
- Disabled controls are exempt from contrast but are never the only way to
  learn why something is unavailable: the reason is in a tooltip or help text.

**Focus**

- One focus treatment: a 2px ring in `focusRing`, offset 2px outside the
  control, or inset where the control fills a cell or row. It is drawn with
  `outline` so it survives forced-colours mode.
- The ring shows for keyboard focus (`:focus-visible`) on every interactive
  element, and for the active cell in a table regardless of how it was reached.
- Focus is never hidden behind a sticky header, the selection bar, a toast or
  the on-screen keyboard (WCAG 2.4.11). Scrolling keeps the focused row clear
  of them.
- Focus order follows reading order. Opening an overlay moves focus into it;
  closing it returns focus to the control that opened it.

**Keyboard**

- Everything that can be done with a pointer can be done with the keyboard.
- No traps. Tab always has a way out of every component.
- Single-letter shortcuts act only when focus is not in a text field. See the
  note on WCAG 2.1.4 in the [decisions log](05-decisions-log.md).
- The full key map is in [04-interaction-specs.md](04-interaction-specs.md) and
  is also available in the app from the `?` key, as today.

**Touch**

- 44 by 44 minimum targets on mobile.
- Every gesture has a visible alternative: swipe actions are also in the row's
  menu, drag-to-reorder has Move up and Move down, pull-to-refresh has a Sync
  button, and a sheet can be closed with its Close button as well as by
  dragging.
- Pinch zoom is allowed. `user-scalable=no` and `maximum-scale=1` are removed
  from the viewport meta (WCAG 1.4.4).

**Screen readers**

- Tables use grid semantics with row and column headers, so a cell is announced
  with its column name.
- Autocompletes follow the ARIA combobox pattern. The highlighted option is
  announced as it changes.
- Toasts are polite live regions. Errors on a field are tied to it with
  `aria-describedby` and announced when they appear.
- Amounts are announced with their sign and, in privacy mode, as "hidden".

**Content and layout**

- Text can be resized to 200% without loss of content. The desktop layout
  reflows to the narrow layout at 320 CSS pixels wide.
- Motion respects `prefers-reduced-motion`.
- Language is plain. Error messages say what happened and what to do next.
