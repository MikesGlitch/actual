# Actual design system refresh

A design exercise: a refreshed design system for Actual, with specs and static
mockups. Nothing here is wired to the app and nothing under `packages/` was
changed. Features, data, navigation destinations and flows are the app's own;
this work covers how they look, read and respond to keys and touch.

The first priority throughout is **speed of data entry**. The second is that a
newcomer can tell what to do next. Mobile gets the same weight as desktop.

## Read in this order

| #   | File                                               | What it is                                                                                                                             |
| --- | -------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| 0   | [00-current-state.md](00-current-state.md)         | Audit of the app as it is: what works, what does not, with measured contrast                                                           |
| 1   | [01-foundations.md](01-foundations.md)             | Principles, colour for all three themes with contrast ratios, typography, spacing and density, elevation, icons, motion, accessibility |
| 2   | [components/](components/README.md)                | Specs for every component: anatomy, variants, states, keyboard and focus, touch                                                        |
| 3   | [mockups/](mockups/index.html)                     | 18 static screens, desktop and mobile, in light, dark and midnight                                                                     |
| 4   | [04-interaction-specs.md](04-interaction-specs.md) | The key and focus contract, each entry flow step by step, and the keystroke, click and tap comparison with today                       |
| 5   | [05-decisions-log.md](05-decisions-log.md)         | What was kept, what changed and why, and suggestions that are outside this refresh                                                     |

Supporting files:

| Path                                           | What it is                                                                                                       |
| ---------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| [tokens/tokens.json](tokens/tokens.json)       | Source of truth for the palette, the three themes, chart colours and the list of contrast pairs to check         |
| [tokens/tokens.css](tokens/tokens.css)         | Generated: the themes as CSS custom properties (`--color-*`)                                                     |
| [tokens/base.css](tokens/base.css)             | Theme-independent tokens: type scale, spacing, radii, control heights, shadows, motion                           |
| [tokens/contrast.md](tokens/contrast.md)       | Generated: every checked colour pair with its ratio, per theme                                                   |
| [tools/build_tokens.py](tools/build_tokens.py) | Builds `tokens.css` and `contrast.md` from `tokens.json`; exits with an error if any pair is under its threshold |
| [tools/sync_mockups.py](tools/sync_mockups.py) | Stamps the shared CSS, icons, navigation and font into every mockup so each stays one self-contained file        |
| [mockups/\_shared/](mockups/_shared/)          | The shared kit the mockups are stamped from                                                                      |

## Viewing the mockups

Open [mockups/index.html](mockups/index.html) in a browser, straight from
disk. Each page is a single file with no external requests: styles, icons and
the Inter font are embedded.

- The switch at the top right changes the whole page between Light, Dark and
  Midnight. Adding `#dark` or `#midnight` to the address does the same.
- The first frame of every page also shows a fixed dark copy.
- Each numbered frame is one state. Captions name the keys (desktop) or the
  gestures and keyboard type (mobile).
- The mockups are pictures of states, not prototypes. Nothing responds to
  typing.

| Screen                     | Desktop                                                                  | Mobile                                                                 |
| -------------------------- | ------------------------------------------------------------------------ | ---------------------------------------------------------------------- |
| Budget                     | [desktop/budget.html](mockups/desktop/budget.html)                       | [mobile/budget.html](mockups/mobile/budget.html)                       |
| Account transactions       | [desktop/account.html](mockups/desktop/account.html)                     | [mobile/account.html](mockups/mobile/account.html)                     |
| Add and edit a transaction | [desktop/transaction-entry.html](mockups/desktop/transaction-entry.html) | [mobile/transaction-entry.html](mockups/mobile/transaction-entry.html) |
| Reconcile                  | [desktop/reconcile.html](mockups/desktop/reconcile.html)                 | [mobile/reconcile.html](mockups/mobile/reconcile.html)                 |
| Reports                    | [desktop/reports.html](mockups/desktop/reports.html)                     | [mobile/reports.html](mockups/mobile/reports.html)                     |
| Schedules                  | [desktop/schedules.html](mockups/desktop/schedules.html)                 | [mobile/schedules.html](mockups/mobile/schedules.html)                 |
| Rules                      | [desktop/rules.html](mockups/desktop/rules.html)                         | [mobile/rules.html](mockups/mobile/rules.html)                         |
| Payees                     | [desktop/payees.html](mockups/desktop/payees.html)                       | [mobile/payees.html](mockups/mobile/payees.html)                       |
| Settings                   | [desktop/settings.html](mockups/desktop/settings.html)                   | [mobile/settings.html](mockups/mobile/settings.html)                   |

## The refresh in one page

**Identity.** The primary purple stays. Navy goes: all neutrals come from one
"ink" ramp with a slight purple tint. The light theme gets a white sidebar.
Dark is a soft charcoal and Midnight is true black. In every theme the page is
furthest back and surfaces get lighter as they rise.

**Legibility.** All text meets 4.5:1 and all control boundaries 3:1, in all
three themes. Desktop density is unchanged (32px rows, 13px text). Mobile
uses 16px for inputs and list text, 52px rows and 44px minimum targets.

**Entry on desktop.** The fastest path for adding a transaction is kept as it
is. Around it: Enter accepts and commits in one press, Tab from the last cell
saves and starts the next row, Escape always steps back one level, the saved
row is confirmed next to where you are typing, and undo works while you are
still in the row. Tables get a visible cell cursor so budgets, reconciling,
rules and payees can be worked from the keyboard. Deleting acts at once and
offers Undo.

**Entry on mobile.** A fixed tab bar with Add in the centre. Adding a
transaction starts on the amount with an in-app keypad and takes three or
four taps plus the digits, against eight today. Budget amounts chain with a Next key.
Primary actions sit at the bottom of every screen.

The numbers behind these claims are in
[04-interaction-specs.md, part 4](04-interaction-specs.md#part-4-comparison).

## How it was checked

- **Today's counts** were measured in a production build of this branch
  (demo budget, headless Chromium, desktop and a 390×844 touch viewport).
  The few that could not be measured are marked "(source)" in the spec.
- **Contrast**: `tools/build_tokens.py` checks 195 text, border and status
  pairs across the three themes and fails the build below the thresholds in
  [tokens/contrast.md](tokens/contrast.md). All pass.
- **Mockups**: every page was opened in light, dark and midnight and checked
  for script errors, outside requests, overflowing cells and sideways
  scrolling, then read frame by frame against the interaction spec.
- **Not checked**: the mockups are static, so the refresh counts are by
  design, not measured. Nothing was tested with a screen reader or on a real
  phone. The open questions are in section 4 of the
  [decisions log](05-decisions-log.md).

## Rebuilding

The generated files are committed, so nothing needs to be built to read or
view this folder. After editing a source file:

```bash
python3 design-system/tools/build_tokens.py
```

```bash
python3 design-system/tools/sync_mockups.py
```

Both scripts use only the Python standard library.

## Third-party material

The mockups embed the Latin subset of Inter Variable
(`mockups/_shared/inter-latin-wght-normal.woff2`), copied from the
`@fontsource-variable/inter` package the app already depends on. Inter is
licensed under the SIL Open Font License 1.1.
