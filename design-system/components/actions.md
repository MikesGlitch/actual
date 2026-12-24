# Actions and choice controls

Buttons, links, key cap hints, checkboxes, radios, toggles, segmented controls,
the cleared indicator, pills and chips.

The key and focus rules that every component follows are in
[04-interaction-specs.md, part 1](../04-interaction-specs.md#part-1-the-contract).
This file states only what is specific to each component. Sizes, radii and
token names match `tokens/base.css`, `tokens/tokens.css` and the mockup kit
(`mockups/_shared/kit.css`).

Two terms are used throughout:

- **Focus ring**: a 2px `outline` in `--color-focusRing`, offset 2px outside
  the control, shown on `:focus-visible`. Where a control fills a cell or a
  row the ring is inset by 2px instead.
- **Touch layout**: the narrow (mobile) layout, where the minimum target is
  44 by 44.

## Button

Starts an action. Use a link instead when the result is navigation to another
page. A screen has one primary button; everything else is default or ghost.

### Anatomy

1. **Container**: height from the size table, radius `--radius-sm` (6), 1px
   border, horizontal padding 12.
2. **Label**: 13/20 medium (`--text-sm`, `--weight-medium`), sentence case, one
   line, never truncated in a toolbar.
3. **Leading icon** (optional): 16px, 6px from the label, same colour as the
   label.
4. **Key cap hint** (optional): a [key cap](#key-cap-hint) after the label, 6px
   gap. Shown on the page's primary action and on confirm and cancel buttons in
   popovers.
5. **Spinner** (loading): 14px ring, 2px stroke in the label colour, replaces
   the leading icon.

### Variants and sizes

| Variant      | Fill                       | Border                 | Label                    | Use                                                              |
| ------------ | -------------------------- | ---------------------- | ------------------------ | ---------------------------------------------------------------- |
| Primary      | `--color-accent`           | `--color-accent`       | `--color-accentContrast` | The one main action of a page, editor, dialog or sheet           |
| Default      | `--color-backgroundRaised` | `--color-borderStrong` | `--color-text`           | Every other labelled action                                      |
| Ghost        | transparent                | transparent            | `--color-text`           | Icon buttons, actions inside rows and toolbars with many actions |
| Danger       | as default or ghost        | as default or ghost    | `--color-errorText`      | A destructive action that acts at once and offers Undo           |
| Danger solid | `--color-errorText`        | `--color-errorText`    | `--color-background`     | The confirming button of a kept confirmation only                |

The current variants map as follows: `normal` to default, `primary` to primary,
`bare` to ghost. `menu` and `menuSelected` become the
[menu button](#menu-button) below.

| Size     | Height | Padding x | Type        | Radius | Icon-only width | Use                                                    |
| -------- | ------ | --------- | ----------- | ------ | --------------- | ------------------------------------------------------ |
| xs       | 24     | 8         | 12 medium   | 6      | 24              | In a table row, the new-row strip, the selection bar   |
| sm       | 28     | 12        | 13 medium   | 6      | 28              | Default on desktop                                     |
| md       | 32     | 12        | 14 medium   | 6      | 32              | Beside 32px form inputs in editors and dialogs         |
| lg       | 40     | 16        | 14 medium   | 6      | 40              | Desktop onboarding and empty states                    |
| touch    | 44     | 16        | 16 medium   | 8      | 44              | Default in the touch layout                            |
| touch-lg | 52     | 20        | 16 semibold | 12     | not used        | The bottom-anchored primary action in the touch layout |

These map to the existing `ComponentSize` names: xs is `small`, sm is `medium`,
md is `large` on desktop, lg is `extra-large` on desktop, touch is `large` in
the touch layout and touch-lg is `extra-large` in the touch layout.

Other forms:

- **Icon-only**: square at the size's height, ghost by default. Always has an
  accessible name and a tooltip that includes the shortcut when there is one.
  Actions a new user needs (Reconcile, Import, Filter) always carry a label.
- **Block**: fills the width of its container. The touch-lg primary button is
  always block, or shares the row with one secondary button (for example
  "Save and add another" beside "Save").

### States

| State         | What changes                                                                                           | Notes                                                                                                             |
| ------------- | ------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------- |
| Default       | See variants                                                                                           |                                                                                                                   |
| Hover         | Default, ghost, danger: fill `--color-backgroundHover`. Primary: fill and border `--color-accentHover` | 120ms colour transition. No shadow and no movement; the current 1px "bounce" on press is retired                  |
| Pressed       | Default, ghost, danger: `--color-backgroundActive`. Primary: `--color-accentActive`                    | In the touch layout this is the only feedback and appears within 80ms                                             |
| Focus-visible | Focus ring                                                                                             | Never removed, never replaced by a colour change                                                                  |
| Selected      | Fill `--color-accentSubtle`, label `--color-accentSubtleText`                                          | Only for a button that shows an on state (for example Filter with filters applied). Set `aria-pressed`            |
| Disabled      | Fill `--color-backgroundActive`, border transparent, label `--color-textDisabled`, cursor not-allowed  | Same for every variant. Colour tokens, not opacity. The reason is given in a tooltip or in text beside the button |
| Loading       | Spinner replaces the icon; label stays; width does not change                                          | Further presses are ignored. `aria-busy="true"`. Used only when an action takes longer than 400ms                 |
| Danger solid  | Hover and pressed darken the fill by mixing 12% and 20% of `--color-text` into `--color-errorText`     | Label stays `--color-background`                                                                                  |

A primary button is not disabled to signal that a form is incomplete. It stays
enabled, and pressing it shows what is missing (see
[Validation](inputs.md#validation)). The exception is a state the button's own
surroundings explain, such as Add in a split whose lines do not yet add up,
where the strip next to it says "12.00 left to assign".

### Keyboard and focus

| Key                         | Result                                                                                              |
| --------------------------- | --------------------------------------------------------------------------------------------------- |
| Enter or Space              | Activates the button                                                                                |
| Tab / Shift+Tab             | Next or previous control. Disabled buttons are skipped                                              |
| The shortcut on its key cap | Activates the button from anywhere on the page, as long as no text field has focus (single letters) |

After activation focus follows the table in
[1.2 Focus](../04-interaction-specs.md#12-focus). A button that opens a popover
or menu gets focus back when it closes. A button that removes itself (Delete in
a row) hands focus to the row that took its place.

### Touch

- Target at least 44 by 44. xs, sm and md are not used in the touch layout.
- Adjacent targets are at least 8px apart.
- Feedback is the pressed fill. No ripple and no scale.
- The bottom-anchored primary button sits in a bar with 12px padding above it
  and `env(safe-area-inset-bottom)` plus 8px below it, so it clears the home
  indicator.

### Accessibility

- Native `button`. Icon-only buttons take their name from `aria-label`.
- A shortcut is exposed with `aria-keyshortcuts` and repeated in the tooltip.
- Contrast relied on: `accentContrast` on `accent` (6.47 / 4.82 / 4.82 in
  light, dark and midnight), `text` on `backgroundRaised`, `errorText` on
  `background` (5.59 / 8.48 / 9.72), `borderStrong` is decorative because the
  label identifies the button.

### Mockups

- [Toolbar: primary with key cap, default, icon-only](../mockups/desktop/account.html#default)
- [xs buttons in the new-row strip](../mockups/desktop/transaction-entry.html#new-row)
- [Disabled Add with its reason beside it](../mockups/desktop/transaction-entry.html#split)
- [touch-lg Save and its secondary](../mockups/mobile/transaction-entry.html#fast-path)

## Menu button

A button that opens a menu of actions, or a split of one default action and a
menu. Use it when a toolbar has more actions than fit, and for the "more" (⋯)
button on a row or page.

### Anatomy

1. **Button**: any button variant and size. A labelled menu button ends in a
   16px chevron-down, 6px after the label. The "more" button is icon-only with
   the horizontal dots icon.
2. **Menu**: the menu component from [overlays.md](overlays.md), anchored 4px
   below the button, left edges aligned (right edges when the button is at the
   right end of a toolbar).
3. **Split form**: two buttons that share a border. The left one runs the
   default action; the right one is 28px wide, holds only the chevron and opens
   the menu. A 1px `--color-borderStrong` divider separates them (primary:
   `--color-accentContrast` at 45%).

### Variants and sizes

| Variant  | Use                                                                   |
| -------- | --------------------------------------------------------------------- |
| Labelled | A named set of actions, for example the account menu                  |
| More (⋯) | Secondary actions for a row, card or page                             |
| Split    | One likely action plus rarer ones, for example Post transaction today |

Sizes follow [Button](#button).

### States

| State                                            | What changes                                            | Notes                                 |
| ------------------------------------------------ | ------------------------------------------------------- | ------------------------------------- |
| Default, hover, pressed, focus-visible, disabled | As Button                                               |                                       |
| Open                                             | Fill `--color-backgroundActive`; `aria-expanded="true"` | Stays for as long as the menu is open |

### Keyboard and focus

| Key                  | Result                                                              |
| -------------------- | ------------------------------------------------------------------- |
| Enter, Space or Down | Opens the menu with the first item highlighted                      |
| Up                   | Opens the menu with the last item highlighted                       |
| Escape (menu open)   | Closes the menu; focus returns to the button                        |
| Tab (menu open)      | Closes the menu and moves to the next control. Focus is not trapped |
| Split: Tab           | Moves from the action half to the menu half; they are two tab stops |

Keys inside the open menu are specified in [overlays.md](overlays.md).

### Touch

In the touch layout a menu button opens a bottom sheet of rows instead of an
anchored menu (see [overlays.md](overlays.md)). The button itself is 44 by 44.
The split form is not used; the default action becomes the first row of the
sheet.

### Accessibility

`aria-haspopup="menu"`, `aria-expanded`, and `aria-controls` pointing at the
menu. The "more" button is named for what it acts on, for example "Actions for
Rent".

### Mockups

- [Account menu button and row menus](../mockups/desktop/account.html#default)
- [Row menu on a schedule](../mockups/desktop/schedules.html#actions)
- [Account sheet in the touch layout](../mockups/mobile/account.html#account-menu)

## Link and inline action

A **link** navigates. An **inline action** is a short text button that sits
inside a sentence, a toast or a banner, such as Undo, Restore draft or
Categorize. Use a button when the action stands alone in a toolbar or footer.

### Anatomy

1. **Text**: inherits the size of the surrounding text. Colour
   `--color-accentText`. Links are underlined when they sit inside running
   text and not underlined when they stand alone (navigation, card titles).
2. **Inline action**: weight 600, optional 16px leading icon with a 6px gap,
   optional key cap after the label. Inside a toast it is 28px high with 8px
   horizontal padding and radius 6, and uses `--color-inverseAccentText`.

### Variants and sizes

| Variant       | Colour                              | Where                                                 |
| ------------- | ----------------------------------- | ----------------------------------------------------- |
| Link          | `--color-accentText`                | Body text, card titles, "1 uncategorized transaction" |
| Inline action | `--color-accentText`, 600           | Banners, the new-row strip, empty states              |
| Toast action  | `--color-inverseAccentText`, 600    | Toasts (Undo, Restore, Restore draft)                 |
| Quiet link    | `--color-textSecondary`, underlined | Secondary help links                                  |

### States

| State         | What changes                                                                    | Notes                                                      |
| ------------- | ------------------------------------------------------------------------------- | ---------------------------------------------------------- |
| Hover         | Underline appears (or thickens to 2px if already underlined)                    | Toast action: fill 12% of `--color-inverseText`            |
| Pressed       | Colour `--color-accentActive` (toast action: fill 20% of `--color-inverseText`) |                                                            |
| Focus-visible | Focus ring, radius 4                                                            |                                                            |
| Disabled      | `--color-textDisabled`, no underline, with the reason beside it                 | For example "Use last synced total" on an unlinked account |

### Keyboard and focus

| Key        | Result                                                                                          |
| ---------- | ----------------------------------------------------------------------------------------------- |
| Enter      | Follows the link or runs the action. Space also runs an inline action (it is a button)          |
| Ctrl/Cmd+Z | Runs Undo without moving focus to the toast, see [1.1 Keys](../04-interaction-specs.md#11-keys) |
| Tab        | Reaches the action in reading order. A toast does not take focus when it appears                |

After Undo, focus goes to the restored or reverted row, same column
([1.2 Focus](../04-interaction-specs.md#12-focus)).

### Touch

Inside a toast or banner in the touch layout the action's target is 44px high
and at least 44px wide, even though the text is smaller. Toasts sit above the
tab bar so the action never covers Add.

### Accessibility

- Links are `a` elements with an `href`; inline actions are `button` elements.
  The two are never swapped.
- A link's text says where it goes. "Click here" and bare "Learn more" are not
  used.
- Contrast: `accentText` on `background` (6.47 / 6.92 / 7.93),
  `inverseAccentText` on `inverseBackground` (6.92 / 8.06 / 7.48).

### Mockups

- [Undo in the new-row strip](../mockups/desktop/transaction-entry.html#keyboard-entry)
- [Restore draft in a toast](../mockups/desktop/transaction-entry.html#cancel)
- [Undo toast after delete](../mockups/desktop/account.html#delete-undo)
- [Undo toast above the tab bar](../mockups/mobile/transaction-entry.html#fast-path)

## Key cap hint

Shows the key that does something, next to the thing it does. It teaches the
keyboard path without a manual. It is not interactive.

### Anatomy

1. **Cap**: height 18, min-width 18, padding 0 4, radius `--radius-xs` (4), 1px
   border `--color-borderStrong`, fill `--color-backgroundSunken`.
2. **Label**: 11px medium, `--color-textSecondary`, line-height 1. Named keys
   are written out in title case (Tab, Enter, Esc, Space); modifiers are joined
   in one cap ("Ctrl Enter"); arrows use the arrow glyphs. On macOS, Ctrl is
   shown as ⌘ where the shortcut uses Cmd.

### Variants and sizes

| Variant               | Fill                       | Border                             | Label                                                                   |
| --------------------- | -------------------------- | ---------------------------------- | ----------------------------------------------------------------------- |
| Default               | `--color-backgroundSunken` | `--color-borderStrong`             | `--color-textSecondary`                                                 |
| On a primary button   | transparent                | `--color-accentContrast` at 45%    | `--color-accentContrast`                                                |
| On a toast or tooltip | transparent                | `--color-inverseText` at 35 to 40% | `--color-inverseTextSecondary` (toast), `--color-inverseText` (tooltip) |

Where key caps appear:

- on the primary action of a page (Add transaction `T`),
- in the footer of an autocomplete or date popover (accept, choose, revert),
- in the strip under the new-transaction row and the footer of in-place
  editors,
- on the confirm and cancel buttons of anchored confirmations,
- in tooltips of icon buttons that have a shortcut.

They are not shown in the touch layout unless a hardware keyboard is attached.

### States

None. A key cap does not respond to hover, press or focus.

### Keyboard and focus

Not focusable. The key it shows is handled by the control it annotates.

### Touch

Hidden in the touch layout (no hardware keyboard). It never becomes a tap
target.

### Accessibility

- The cap is `aria-hidden`. The shortcut is exposed on the control through
  `aria-keyshortcuts` and, for hints in a footer, through visually hidden text
  such as "Press Tab or Enter to accept".
- The label is `textSecondary` on `backgroundSunken`, which passes 4.5:1 in
  every theme.

### Mockups

- [Key caps on a button, in the strip and in list footers](../mockups/desktop/transaction-entry.html#keyboard-entry)
- [Key caps in the date popover](../mockups/desktop/transaction-entry.html#date)

## Checkbox

Chooses any number of options, or selects rows in a table. Use a
[toggle](#toggle) for a setting that takes effect at once, and a
[radio](#radio-and-radio-card) for one choice out of several.

### Anatomy

1. **Box**: 16 by 16, radius `--radius-xs` (4), 1.5px border
   `--color-borderControl`, fill `--color-background`.
2. **Mark**: 12px check, 2.5 stroke, `--color-accentContrast`. Indeterminate
   shows a 8 by 2 dash in the same colour.
3. **Label** (optional): 13/20 on desktop, 16/24 in the touch layout, 8px from
   the box. The label is part of the target.

### Variants and sizes

| Variant             | Detail                                                                                                     |
| ------------------- | ---------------------------------------------------------------------------------------------------------- |
| Form checkbox       | Box and label. Target is the box and label together, at least 24px high on desktop                         |
| Row selection       | Box only, centred in a 36px column. The whole cell (36 by 32) is the target                                |
| Header "select all" | Box only in the header cell. Indeterminate when some but not all rows are selected                         |
| Touch               | Box 20 by 20 inside a 44 by 44 target. In selection mode on a list the mark is a 24px circle (see data.md) |

### States

| State         | What changes                                                                                    | Notes                                             |
| ------------- | ----------------------------------------------------------------------------------------------- | ------------------------------------------------- |
| Off           | Border `--color-borderControl`, fill `--color-background`                                       | Border is at least 3:1 in every theme             |
| Hover         | Border `--color-text` (off) or fill `--color-accentHover` (on)                                  |                                                   |
| Pressed       | Fill `--color-backgroundActive` (off) or `--color-accentActive` (on)                            |                                                   |
| On            | Fill and border `--color-accent`, check mark                                                    |                                                   |
| Indeterminate | Fill and border `--color-accent`, dash                                                          | `aria-checked="mixed"`. Activating it selects all |
| Focus-visible | Focus ring around the box (form) or inset in the cell (row selection)                           |                                                   |
| Disabled      | Border `--color-border`, fill `--color-backgroundSunken`, mark and label `--color-textDisabled` | Reason given in help text                         |
| Invalid       | Border `--color-errorText`; error text below the group                                          | Only for a required consent or choice             |

### Keyboard and focus

| Key                                          | Result                                                                                        |
| -------------------------------------------- | --------------------------------------------------------------------------------------------- |
| Space                                        | Toggles. Never commits a form or moves focus ([1.1 Keys](../04-interaction-specs.md#11-keys)) |
| Enter                                        | Not handled by the checkbox. In a form it saves; in a table cell it follows the table rule    |
| Tab / Shift+Tab                              | Next or previous control                                                                      |
| Space on the cell cursor (any cell of a row) | Toggles that row's selection without moving the cursor                                        |
| Shift+Up / Shift+Down                        | Extends the selection in the transaction table                                                |
| Shift+click                                  | Selects the range from the last selected row                                                  |
| Ctrl/Cmd+A                                   | Selects all rows (existing shortcut)                                                          |

Focus stays on the checkbox after toggling. When the first row is selected the
selection bar appears without taking focus.

### Touch

- Target 44 by 44. Tapping the label toggles.
- Row selection in lists starts with a long press on a row; while selection
  mode is on, a tap on a row toggles it. The same action is available from
  the list's menu ("Select"), so it is never gesture-only.

### Accessibility

- Native `input type="checkbox"` with a visible or `aria-label` name. Row
  selection boxes are named after the row, for example "Select Kroger, 86.42".
- The header box announces "Select all, 3 of 14 selected" through
  `aria-checked="mixed"` and a description.
- Contrast: `borderControl` on `background` (3.49 / 3.99 / 4.57),
  `accentContrast` on `accent`.

### Mockups

- [Row selection, selected rows and the selection bar](../mockups/desktop/account.html#cell-cursor)
- [Selected payees](../mockups/desktop/payees.html#merge)
- [Selection mode in a list](../mockups/mobile/account.html#select)

## Radio and radio card

Chooses exactly one option from a short list. A **radio card** is a radio whose
option needs a sentence of explanation, for example the budget type. Use a
[segmented control](#segmented-control) for two to four short options that
switch a view, and a [select](inputs.md#select) for more than five options.

### Anatomy

Radio:

1. **Ring**: 16 by 16 circle, 1.5px border `--color-borderControl`, fill
   `--color-background`.
2. **Dot**: 8px circle `--color-accent`, shown when on. The ring turns
   `--color-accent`.
3. **Label**: as for a checkbox.

Radio card:

1. **Card**: padding 12, radius `--radius-md` (8), 1px border
   `--color-borderStrong`.
2. **Radio**: top left, aligned with the first line of the title.
3. **Title**: 14 medium. **Description**: 13/20 `--color-textSecondary`, one
   or two sentences in plain language.

A **tile** is a radio card with a preview on top, used for the theme choice:
padding 8, a 72px preview drawn with that theme's own tokens, then the radio
and label.

### Variants and sizes

| Variant    | Layout                                       | Use                          |
| ---------- | -------------------------------------------- | ---------------------------- |
| Radio      | Vertical list, 8px between options           | Short options                |
| Radio card | Two columns on desktop, one in touch layout  | Budget type                  |
| Tile       | Four columns on desktop, two by two in touch | Theme                        |
| Radio row  | A 52px list row with a check at the end      | Option lists in touch layout |

### States

| State         | What changes                                                                                                                                                                                  | Notes                                                        |
| ------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------ |
| Off           | Ring `--color-borderControl`                                                                                                                                                                  |                                                              |
| Hover         | Ring `--color-text`; card fill `--color-backgroundHover`                                                                                                                                      |                                                              |
| On            | Ring and dot `--color-accent`. Card: border `--color-accentBorder`, fill `--color-accentSubtle`. Tile: border `--color-accentBorder` plus a 1px inset ring in the same colour, fill unchanged | The radio shows the state as well, so it is not colour alone |
| Focus-visible | Focus ring around the radio, or around the whole card or tile                                                                                                                                 | One tab stop for the whole group                             |
| Disabled      | Ring `--color-border`, label `--color-textDisabled`                                                                                                                                           |                                                              |

### Keyboard and focus

| Key        | Result                                                                                         |
| ---------- | ---------------------------------------------------------------------------------------------- |
| Tab        | Enters the group on the selected option (or the first if none) and leaves it with the next Tab |
| Arrow keys | Move to the next or previous option and select it. Wraps at the ends                           |
| Space      | Selects the focused option if it is not selected                                               |

A setting applies as soon as it is selected; a quiet "Saved" confirmation
appears beside the group. Focus stays on the selected option.

### Touch

The whole card, tile or row is the target (at least 52px high). In an option
sheet, tapping a row selects it and closes the sheet.

### Accessibility

`role="radiogroup"` with a visible group label; options are native radios or
`role="radio"` with `aria-checked`. The description of a radio card is tied to
its option with `aria-describedby`. The "Saved" confirmation is a polite live
region.

### Mockups

- [Theme tiles](../mockups/desktop/settings.html#default)
- [Budget type radio cards with focus and "Saved"](../mockups/desktop/settings.html#budget-type)
- [Radio rows](../mockups/mobile/settings.html#budget-type)
- [Theme tiles, two by two](../mockups/mobile/settings.html#themes)

## Toggle

Switches one setting on or off with immediate effect. Do not use it inside a
form that has a Save button for anything other than a plain on or off field
(for example Cleared), and never for selecting rows.

### Anatomy

1. **Track**: 32 by 20, radius pill, padding 2. Off: `--color-borderControl`.
   On: `--color-accent`.
2. **Thumb**: 16px circle. Off: `--color-background`. On:
   `--color-accentContrast`. It sits left when off and right when on.
3. **Label and description**: to the left of the toggle in a settings row
   (title 14 medium, description 13 `--color-textSecondary`).

The current toggle is 32 by 16 with a 12px thumb. The track grows to 20 so the
thumb is easier to see and the control meets the 24px target with its row.

### Variants and sizes

| Size    | Track    | Thumb | Target                           |
| ------- | -------- | ----- | -------------------------------- |
| Desktop | 32 by 20 | 16    | The whole settings row, 24px min |
| Touch   | 51 by 31 | 27    | The whole row, 52px high         |

### States

| State         | What changes                                                   | Notes                                             |
| ------------- | -------------------------------------------------------------- | ------------------------------------------------- |
| Off           | Track `--color-borderControl`, thumb left                      | Track is 3:1 or better on every surface           |
| On            | Track `--color-accent`, thumb right                            | Position carries the state as well as colour      |
| Hover         | Off: track `--color-textTertiary`. On: `--color-accentHover`   |                                                   |
| Pressed       | On: `--color-accentActive`                                     | Thumb moves in 120ms; instant with reduced motion |
| Focus-visible | Focus ring around the track                                    |                                                   |
| Disabled      | Track `--color-backgroundActive`, thumb `--color-textDisabled` | Reason in the row's description                   |

### Keyboard and focus

| Key   | Result                                                                                                                                                                |
| ----- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Space | Toggles                                                                                                                                                               |
| Enter | Toggles (it is a switch, not a form field) when it stands alone in a settings row. Inside an editor with a Save action, Enter saves the editor and only Space toggles |
| Tab   | Next control                                                                                                                                                          |

Focus stays on the toggle. A setting that needs a reload or has a side effect
says so in its description before it is switched.

### Touch

Tap anywhere on the row. The thumb can also be dragged, but a tap is always
enough.

### Accessibility

`role="switch"` with `aria-checked`, named by the row title and described by
the row description. The change is announced by the role; no extra live
region.

### Mockups

- [Settings rows with toggles](../mockups/desktop/settings.html#default)
- [Experimental features](../mockups/desktop/settings.html#experimental)
- [Cleared toggle in the transaction sheet](../mockups/mobile/transaction-entry.html#edit)

## Segmented control

Switches between two to four views or modes of the same thing, with the choice
always visible: Expense or Income, Live or Static, rule stage, chart type. Use
a [radio](#radio-and-radio-card) when the options need explaining and tabs
(navigation.md) when each option is a different page.

### Anatomy

1. **Track**: fill `--color-backgroundActive`, radius `--radius-sm` (6),
   padding 2, 2px gap between segments.
2. **Segment**: height 24, padding 0 12, radius `--radius-xs` (4), 13 medium,
   `--color-textSecondary`. Optional 16px leading icon with a 6px gap.
3. **Selected segment**: fill `--color-background`, text `--color-text`, a 1px
   ring in `--color-border`.

### Variants and sizes

| Size    | Track           | Segment                                                                            | Use                               |
| ------- | --------------- | ---------------------------------------------------------------------------------- | --------------------------------- |
| Desktop | radius 6, pad 2 | 24 high, 13 medium, radius 4                                                       | Toolbars, report headers, editors |
| Touch   | radius 8, pad 3 | 38 high (44 with the track), 14 medium, radius 6; segments share the width equally | Sheets and forms                  |

Segments are never icon-only unless every option is a familiar icon with a
tooltip (chart types).

### States

| State         | What changes                                             | Notes                                                                                                      |
| ------------- | -------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| Unselected    | Transparent, `--color-textSecondary`                     |                                                                                                            |
| Hover         | Text `--color-text`                                      |                                                                                                            |
| Pressed       | Fill `--color-backgroundHover`                           |                                                                                                            |
| Selected      | Fill `--color-background`, text `--color-text`, 1px ring | The fill change is paired with weight and ring, and the selected option is exposed to assistive technology |
| Focus-visible | Focus ring around the focused segment                    |                                                                                                            |
| Disabled      | Text `--color-textDisabled`                              | A disabled segment has a tooltip saying why                                                                |

### Keyboard and focus

| Key          | Result                                                              |
| ------------ | ------------------------------------------------------------------- |
| Tab          | One tab stop for the whole control, landing on the selected segment |
| Left / Right | Move to the previous or next segment and select it. Does not wrap   |
| Home / End   | First or last segment                                               |
| Space        | Selects the focused segment if selection does not follow focus      |

Selection takes effect at once and focus stays on the control.

### Touch

Each segment is 44px high including the track padding and at least 64px wide.
Tap selects. No swipe.

### Accessibility

`role="radiogroup"` with `role="radio"` segments and `aria-checked`, and a
group name ("Type", "Stage"). The pairs relied on are `text` on `background`
and `textSecondary` on `backgroundActive`.

### Mockups

- [Expense / Income, touch size](../mockups/mobile/transaction-entry.html#fast-path)
- [Chart type and Live / Static](../mockups/desktop/reports.html#custom)
- [Repeat unit in the recurrence sheet](../mockups/mobile/schedules.html#repeat)

## Cleared indicator

Shows and changes whether a transaction has cleared the bank, and shows when it
has been reconciled (locked). It is a status control with three values and its
own shape, a circle, so it is never mistaken for the row-selection checkbox
next to it.

### Anatomy

1. **Circle**: 18 by 18, 1.5px border `--color-borderControl`, no fill.
2. **Check** (cleared): 12px check, 2.5 stroke, in `--color-background` on a
   `--color-numberPositive` fill and border.
3. **Padlock** (reconciled): 14px padlock, 1.75 stroke, `--color-textTertiary`,
   no circle.
4. **Cell**: on desktop the indicator is centred in a 40px column and the
   whole cell (40 by 32) is the target. While reconciling the column widens to
   88px and is tinted `--color-accentSubtle`.

### Variants and sizes

| Value      | Look                             | Meaning                             |
| ---------- | -------------------------------- | ----------------------------------- |
| Uncleared  | Empty circle                     | Not yet seen at the bank            |
| Cleared    | Filled green circle with a check | Seen at the bank                    |
| Reconciled | Padlock                          | Locked by a finished reconciliation |

| Size                | Indicator                                              | Target                           |
| ------------------- | ------------------------------------------------------ | -------------------------------- |
| Desktop             | 18                                                     | The cell, 40 by 32               |
| Touch (list)        | 12 to 14, read-only, beside the second line of the row | Not a target outside reconciling |
| Touch (reconciling) | 26                                                     | 44 by 44 at the end of the row   |

### States

| State         | What changes                                                              | Notes                                                            |
| ------------- | ------------------------------------------------------------------------- | ---------------------------------------------------------------- |
| Uncleared     | Border `--color-borderControl`                                            |                                                                  |
| Hover         | Uncleared: border `--color-text`. Cleared: fill unchanged, cursor pointer | Tooltip names the action: "Mark as cleared", "Mark as uncleared" |
| Cleared       | Fill and border `--color-numberPositive`, check `--color-background`      | Shape (check) carries the state as well as colour                |
| Reconciled    | Padlock in `--color-textTertiary`                                         | Activating it opens the kept confirmation, see below             |
| Focus-visible | Inset focus ring on the cell (the cell cursor)                            |                                                                  |
| Disabled      | Border `--color-border`                                                   | Preview rows of scheduled transactions cannot be cleared         |

### Keyboard and focus

| Key                         | Result                                                                                                      |
| --------------------------- | ----------------------------------------------------------------------------------------------------------- |
| Space                       | Toggles between uncleared and cleared and stays                                                             |
| Enter                       | Toggles and moves down the column, the table rule for Enter. While reconciling this is "tick and move down" |
| Up / Down                   | Move the cell cursor within the column                                                                      |
| Tab                         | In the new-transaction row, Cleared is the last cell: Tab saves the row and starts the next                 |
| L (rows selected)           | Existing shortcut: toggle cleared for the selection                                                         |
| Space or Enter on a padlock | Opens the anchored confirmation for changing a reconciled transaction; Enter confirms, Escape cancels       |

Focus never moves on its own when the reconcile difference reaches zero. See
[H. Reconcile](../04-interaction-specs.md#h-reconcile).

### Touch

- In ordinary lists the indicator is read-only. Cleared is changed by swiping
  the row left and tapping Cleared, or with the toggle in the transaction
  sheet.
- While reconciling, each row has a 44 by 44 cleared target at its end.
  Reconciled rows are dimmed and their padlock is not a target.

### Accessibility

- `role="checkbox"` with `aria-checked` for uncleared and cleared, named
  "Cleared" plus the row ("Cleared, Kroger, 86.42"). A reconciled row exposes
  a button named "Reconciled. Change" instead.
- Contrast: `borderControl` on `background` (3:1 or better), `numberPositive`
  on `background` (6.44 / 9.59 / 10.99) for the filled circle,
  `textTertiary` on `background` for the padlock.

### Mockups

- [All three values in a register](../mockups/desktop/account.html#default)
- [Cleared as the last cell of the new row](../mockups/desktop/transaction-entry.html#keyboard-entry)
- [The cleared column while reconciling](../mockups/desktop/reconcile.html#reconciling)
- [Locked rows](../mockups/desktop/reconcile.html#locked)
- [44px cleared targets while reconciling](../mockups/mobile/reconcile.html#reconciling)

## Pill

A small label for a status or a count: Upcoming, Due, Missed, Paid, "2
associated rules", a rule's stage. A pill that does something when pressed
(for example Categorize) is a button drawn as a pill and follows the button
rules for keys and focus.

### Anatomy

1. **Container**: height 20, padding 0 8, radius pill.
2. **Label**: 12 medium, one or two words, sentence case.
3. **Icon or dot** (optional): 12px icon or 8px dot before the label, 4px gap.

### Variants and sizes

| Variant | Fill                       | Text                       | Use                                            |
| ------- | -------------------------- | -------------------------- | ---------------------------------------------- |
| Neutral | `--color-backgroundActive` | `--color-textSecondary`    | Counts, Scheduled, Completed, stage            |
| Accent  | `--color-accentSubtle`     | `--color-accentSubtleText` | Selected or current, counts in mockup captions |
| Success | `--color-successSubtle`    | `--color-successText`      | Paid                                           |
| Warning | `--color-warningSubtle`    | `--color-warningText`      | Due, Categorize, "12.00 left to assign"        |
| Error   | `--color-errorSubtle`      | `--color-errorText`        | Missed, overspent                              |
| Info    | `--color-infoSubtle`       | `--color-infoText`         | Upcoming                                       |

One size. In the touch layout a pill keeps its size inside a row; if it is
pressable, its target is extended to 44 by 44 with padding.

### States

| State                    | What changes                        | Notes          |
| ------------------------ | ----------------------------------- | -------------- |
| Static                   | None                                | Not focusable  |
| Pressable: hover         | Underline on the label              | Cursor pointer |
| Pressable: pressed       | Fill mixes 8% of the text colour    |                |
| Pressable: focus-visible | Focus ring following the pill shape |                |

### Keyboard and focus

Static pills are not tab stops. A pressable pill is a button: Enter or Space
activates it. Categorize in a table cell is the cell's content, so Enter on the
cell cursor edits the Category cell
([C. Edit transactions in place](../04-interaction-specs.md#c-edit-transactions-in-place)).

### Touch

Static: none. Pressable: 44 by 44 target.

### Accessibility

- The word carries the status; colour only reinforces it. No pill is a
  coloured dot alone.
- A status that changes while the user watches (Due to Paid after posting) is
  announced through the row's live region, not the pill.
- Every pill pair passes 4.5:1: see the status rows in
  [tokens/contrast.md](../tokens/contrast.md).

### Mockups

- [Categorize and the uncategorized count](../mockups/desktop/account.html#default)
- [Schedule statuses](../mockups/desktop/schedules.html#default)
- [Rule count on a payee](../mockups/desktop/payees.html#default)

## Chip

A compact, rectangular token for a value the user picked or can pick. Three
kinds: a **filter chip** shows an applied filter and can be removed, a **value
chip** shows part of a rule ("payee is Kroger"), and a **suggestion chip** in
the touch layout applies a likely value with one tap.

### Anatomy

Filter and value chip:

1. **Container**: height 22, padding 0 6, radius `--radius-xs` (4), fill
   `--color-backgroundActive`.
2. **Label**: 12 regular. In a filter chip the field and operator are
   `--color-textSecondary` and the value is `--color-text`.
3. **Remove button** (filter chip): 16px "x" icon in a 20 by 20 ghost button
   at the end.

Suggestion chip (touch layout):

1. **Container**: height 44, padding 0 16, radius pill, 1px border
   `--color-borderStrong`, fill `--color-background`.
2. **Label**: 14 medium. A quick-fill chip on the budget sheet has two lines:
   a 12px caption ("Last month") and the amount.
3. Chips sit in one horizontally scrolling row with 8px gaps and 16px side
   padding; the row scrolls and does not wrap.

### Variants and sizes

| Variant         | Size                                                         | Use                                                               |
| --------------- | ------------------------------------------------------------ | ----------------------------------------------------------------- |
| Value chip      | 22 high                                                      | Conditions and actions in the rules list                          |
| Filter chip     | 22 high                                                      | Applied filters above a table or report                           |
| Accent chip     | 22 high, `--color-accentSubtle` / `--color-accentSubtleText` | The part of a rule that is being edited or matched                |
| Suggestion chip | 44 high                                                      | Suggested payees, recent dates, quick-fill amounts, report ranges |

### States

| State          | What changes                                                                                                 | Notes                                            |
| -------------- | ------------------------------------------------------------------------------------------------------------ | ------------------------------------------------ |
| Default        | See anatomy                                                                                                  |                                                  |
| Hover (filter) | Fill `--color-backgroundHover`; the remove button shows its own hover                                        | Pressing the chip body reopens the filter editor |
| Pressed        | Fill `--color-backgroundActive` (suggestion chip)                                                            | Feedback within 80ms                             |
| Selected       | Suggestion chip: fill `--color-accentSubtle`, border `--color-accentBorder`, text `--color-accentSubtleText` | The chip whose value is currently applied        |
| Focus-visible  | Focus ring                                                                                                   |                                                  |
| Disabled       | Text `--color-textDisabled`                                                                                  | Rare; prefer hiding a suggestion                 |

### Keyboard and focus

| Key                                  | Result                                                                                                  |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------- |
| Tab                                  | Filter chips: each chip is a tab stop, then its remove button is reached with Tab                       |
| Enter or Space                       | Chip body: reopen the filter editor in a popover anchored to the chip. Remove button: remove the filter |
| Backspace or Delete (chip focused)   | Removes the filter. Focus moves to the next chip, or to the Filter button if it was the last            |
| Suggestion chips (hardware keyboard) | One tab stop for the row; Left and Right move between chips; Enter or Space applies                     |

Removing a filter is immediate and can be undone with Ctrl/Cmd+Z. Value chips
in the rules list are not interactive; the row is.

### Touch

- Suggestion chips are 44px high and at least 44px wide. One tap applies the
  value and advances the flow: tapping a payee chip fills the payee, lets the
  rule fill the category, and moves on to the next empty field
  ([L. Add a transaction on mobile](../04-interaction-specs.md#l-add-a-transaction-on-mobile)).
- The row scrolls horizontally. The last visible chip is cut off by the edge
  on purpose, to show that the row scrolls.
- Filter chips in the touch layout are 32px high inside a 44px row; the
  remove button's target is 44 by 44.

### Accessibility

- A filter chip is a group named by its full text ("Category is Groceries")
  containing an edit button and a "Remove filter" button.
- Suggestion chips are buttons in a group with a label ("Suggested payees").
  The selected one has `aria-pressed="true"`.
- Contrast: `text` on `backgroundActive`, `accentSubtleText` on
  `accentSubtle` (7.93 / 9.04 / 10.33), and the chip border is decorative
  because the label identifies it.

### Mockups

- [Applied filter chips](../mockups/desktop/account.html#all-accounts)
- [Rule chips](../mockups/desktop/payees.html#rules-popover)
- [Suggested payee chips](../mockups/mobile/transaction-entry.html#fast-path)
- [Recent-date chips](../mockups/mobile/transaction-entry.html#steps)
- [Quick-fill amount chips](../mockups/mobile/budget.html#edit-budgeted)
