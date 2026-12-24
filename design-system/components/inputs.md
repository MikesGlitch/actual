# Inputs

Text input, search field, notes, the form field wrapper, the amount field and
keypad, autocomplete, select, date picker, recurrence picker, and validation.

The key and focus rules that every input follows are in
[04-interaction-specs.md, part 1](../04-interaction-specs.md#part-1-the-contract).
This file states what is specific to each input and links to the contract
instead of repeating it. Sizes, radii and token names match
`tokens/base.css`, `tokens/tokens.css` and the mockup kit
(`mockups/_shared/kit.css`).

Terms used throughout:

- **Standalone field**: an input with its own border, in a form, toolbar,
  editor panel or popover.
- **Cell editor**: an input that fills a table cell while that cell is being
  edited. It has no border of its own; the cell shows the focus ring.
- **Commit**: write the field's value to the data. **Restore**: put back the
  value the field had before editing started.
- **Pending choice**: the user has typed in, or moved the highlight of, an
  autocomplete, select or date field since it got focus, and has not yet
  accepted the result.
- **Touch layout**: the narrow (mobile) layout.

## Text input

A single line of free text: names, notes in a table, filter values. Use the
[amount field](#amount-field) for money, the [date picker](#date-picker) for
dates and an [autocomplete](#autocomplete) when the value comes from a list.

### Anatomy

Standalone field:

1. **Container**: height 28, padding 0 8, radius `--radius-sm` (6), 1px border
   `--color-borderControl`, fill `--color-background`.
2. **Value**: 13/20 regular, `--color-text`. Placeholder in
   `--color-textTertiary`.
3. **Prefix icon** (optional): 16px, `--color-textTertiary`, 6px before the
   value.
4. **Suffix** (optional): a 16px icon, a key cap hint, or a 20 by 20 ghost
   clear button, 6px after the value.

Cell editor:

1. **Cell**: the full cell, 32 high, padding 0 8, fill `--color-background`.
2. **Ring**: 2px `--color-focusRing` outline, inset, radius `--radius-xs` (4).
3. **Value**: 13/20, aligned like the cell's resting text so nothing shifts
   when editing starts.

In the new-transaction row, cells that are not being edited keep a 1px
underline in `--color-borderControl` so they read as fields.

### Variants and sizes

| Size  | Height   | Padding x | Type  | Radius | Use                                 |
| ----- | -------- | --------- | ----- | ------ | ----------------------------------- |
| sm    | 28       | 8         | 13/20 | 6      | Desktop toolbars, filters, popovers |
| md    | 32       | 8         | 14/20 | 6      | Desktop editors and dialogs         |
| touch | 44       | 12        | 16/24 | 8      | Every input in the touch layout     |
| cell  | 32 (row) | 8         | 13/20 | 4      | Cell editor in desktop tables       |

These map to the existing `ComponentSize` names `medium` (sm), `large` (md on
desktop, touch in the touch layout).

### States

| State         | What changes                                                                                     | Notes                                                                    |
| ------------- | ------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------ |
| Default       | Border `--color-borderControl`                                                                   | 3:1 or better against the surface in every theme                         |
| Hover         | Border `--color-text`                                                                            | Standalone only. Editable cells show a text cursor                       |
| Focus-visible | Border `--color-focusRing` plus a 2px `--color-focusRing` outline hugging the border (offset -1) | Shown for pointer focus too: a text field always shows where typing goes |
| Filled        | None                                                                                             |                                                                          |
| Disabled      | Fill `--color-backgroundSunken`, border `--color-border`, text `--color-textDisabled`            | Not a tab stop. The reason is in help text                               |
| Read-only     | Fill `--color-backgroundSunken`, border `--color-border`, text `--color-text`                    | A tab stop; text can be selected and copied                              |
| Invalid       | Border `--color-errorText`; focus outline `--color-errorText`; error text below                  | See [Validation](#validation)                                            |
| Cell: editing | Fill `--color-background`, inset 2px ring `--color-focusRing`                                    |                                                                          |
| Cell: invalid | Inset 2px ring `--color-errorText`; message anchored under the cell                              | The typed text is kept                                                   |

### Keyboard and focus

| Key                      | Result                                                                                                                                              |
| ------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| Tab / Shift+Tab          | Commit and move to the next or previous field                                                                                                       |
| Enter                    | Commit, then what the container does on Enter: move down in a table, save the new row, save a form ([1.1 Keys](../04-interaction-specs.md#11-keys)) |
| Shift+Enter              | In a table: commit and move up                                                                                                                      |
| Ctrl/Cmd+Enter           | Commit, save and close the editor the field is in                                                                                                   |
| Escape                   | Restore the value. In a cell this returns to the cell cursor; in a standalone field focus stays and the next Escape closes the editor               |
| Left / Right, Home / End | Move the caret                                                                                                                                      |
| Ctrl/Cmd+Z               | Undo typing in the field. If the field has no edits of its own, undo the last action in the app                                                     |

On entering a field by keyboard, or entering edit mode on a cell by any means,
the value is selected so typing replaces it. A click in a standalone field
places the caret.

A field commits when focus leaves it for any reason, including a click
elsewhere. Only Escape discards.

### Touch

- Height 44, type 16px so iOS does not zoom on focus.
- Keyboard attributes follow
  [3.2 Keyboard types](../04-interaction-specs.md#32-keyboard-types):

  | Field                                      | `inputmode` | `enterkeyhint` | `autocapitalize` |
  | ------------------------------------------ | ----------- | -------------- | ---------------- |
  | Names (category, account, schedule, payee) | `text`      | `done`         | `words`          |
  | Notes                                      | `text`      | `done`         | `sentences`      |
  | Payee search or create                     | `text`      | `next`         | `words`          |
  | Search and filter fields                   | `search`    | `search`       | `none`           |

- When the keyboard opens, the field scrolls to stay above it, and the
  bottom-anchored primary action stays visible above the keyboard.
- Tapping outside commits and closes the keyboard.

### Accessibility

- Native `input` with a visible label, or `aria-label` when it is a cell (the
  column header names it through the grid).
- Placeholder is never the only label.
- `aria-invalid` and `aria-describedby` point at the error text when invalid.
- Contrast: `text` on `background`, `textTertiary` on `background` for
  placeholders (5.31 / 7.37 / 8.45), `borderControl` on `background`
  (3.49 / 3.99 / 4.57).

### Mockups

- [Cell editors in the new row](../mockups/desktop/transaction-entry.html#keyboard-entry)
- [Payee name edited in place](../mockups/desktop/payees.html#edit)
- [Fields in the schedule editor](../mockups/desktop/schedules.html#new)
- [Name field with the system keyboard](../mockups/mobile/payees.html#edit)

## Search and filter field

Narrows the list on the current screen as the user types. It is a text input
with a search icon; it does not need Enter.

### Anatomy

1. **Container**: a text input, 240px wide in a desktop toolbar, full width in
   the touch layout.
2. **Search icon**: 16px prefix, `--color-textTertiary`.
3. **Placeholder**: says what is searched, for example "Search Everyday
   Checking" or "Filter payees".
4. **Suffix**: the `Ctrl F` key cap while the field is empty and unfocused (on
   screens where that shortcut focuses it); a clear button once it has text.
5. **Result count** (optional): right of the toolbar, for example "3 of 214".

### Variants and sizes

| Variant        | Size                                        | Use                                          |
| -------------- | ------------------------------------------- | -------------------------------------------- |
| Toolbar search | sm, 240px                                   | Transactions, payees, rules, schedules       |
| List search    | touch, full width, directly under the title | Lists in the touch layout                    |
| Picker search  | touch, full width                           | Payee, category and account steps in a sheet |

### States

As [Text input](#text-input), plus:

| State      | What changes                                                                                            | Notes                                                          |
| ---------- | ------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------- |
| Has text   | Clear button replaces the key cap                                                                       |                                                                |
| No results | The list shows the empty state "No matches for 'x'" with a Clear search action                          | The field itself does not turn red: no results is not an error |
| Loading    | Not shown for local filtering. For a server search, a 14px spinner replaces the search icon after 400ms |                                                                |

### Keyboard and focus

| Key        | Result                                                                                                    |
| ---------- | --------------------------------------------------------------------------------------------------------- |
| Ctrl/Cmd+F | Focuses the field and selects its text (existing shortcut)                                                |
| Typing     | Filters at once; no Enter needed                                                                          |
| Down       | Moves focus to the first result (the cell cursor or row cursor)                                           |
| Escape     | Clears the text if there is any. With no text, returns focus to where it was before the field was focused |
| Tab        | Next control; the filter stays applied                                                                    |

Clearing with the clear button keeps focus in the field.

### Touch

`inputmode="search"`, `enterkeyhint="search"`, `autocapitalize="none"`,
autocorrect off. The clear button's target is 44 by 44. The list scrolls under
the field, which stays pinned below the title.

### Accessibility

`role="searchbox"` with a label that matches the placeholder. The result count
is a polite live region ("3 results"), updated after typing pauses.

### Mockups

- [Toolbar search with its key cap](../mockups/desktop/account.html#default)
- [No results](../mockups/desktop/account.html#empty)
- [Payee filter with no results](../mockups/desktop/payees.html#no-results)
- [Search under the title in a list](../mockups/mobile/account.html#transactions)

## Notes and multiline text

Free text longer than a name: transaction notes, and the notes attached to a
category, account or month.

### Anatomy

- **Transaction notes in a table**: a single-line [cell editor](#text-input).
  Long notes truncate with an ellipsis at rest and scroll horizontally while
  editing.
- **Transaction notes in the touch layout**: a single-line row in the form
  that is edited in place.
- **Notes for a category, account or month**: a multiline field. Min height
  three lines (60 + padding), grows with content up to eight lines, then
  scrolls. Padding 8, otherwise as a standalone text input at the same size.

### Variants and sizes

| Variant           | Lines               | Use                               |
| ----------------- | ------------------- | --------------------------------- |
| Single-line notes | 1                   | Transaction notes                 |
| Multiline notes   | 3 to 8, then scroll | Category, account and month notes |

### States

As [Text input](#text-input).

### Keyboard and focus

| Key            | Single-line notes                       | Multiline notes                                                                      |
| -------------- | --------------------------------------- | ------------------------------------------------------------------------------------ |
| Enter          | Commit, then the container's Enter rule | New line                                                                             |
| Ctrl/Cmd+Enter | Save and close the editor               | Save and close the editor                                                            |
| Tab            | Commit and move on                      | Commit and move on. Tab never inserts a tab character                                |
| Escape         | Restore                                 | Restore, then close on the next Escape, with a "Restore" toast if text was discarded |

Typing `#` in transaction notes opens the existing tag suggestions; that list
follows the [autocomplete](#autocomplete) rules for Tab, Enter and Escape.

### Touch

`inputmode="text"`, `autocapitalize="sentences"`. Single-line notes use
`enterkeyhint="done"`, and Done returns to the Save bar. Multiline notes keep
the return key as a new line and are saved with the bottom-anchored Save
button.

### Accessibility

`textarea` for multiline notes with a visible label. The single-line cell is
named by its column.

### Mockups

- [Notes in the new row](../mockups/desktop/transaction-entry.html#keyboard-entry)
- [Notes edited in place in the sheet](../mockups/mobile/transaction-entry.html#steps)

## Form field

The wrapper that gives a standalone input its label, help text and error
text. Every standalone input outside a table uses it.

### Anatomy

1. **Label**: 12/16 medium, `--color-textSecondary`, above the control, 4px
   gap. Sentence case, no colon.
2. **Control**: any input in this file.
3. **Help text** (optional): 12/16, `--color-textTertiary`, 4px below. One
   sentence.
4. **Error text**: 12/16, `--color-errorText`, with a 12px alert icon and a 4px
   gap. It replaces the help text while the field is invalid.

Fields in an editor are laid out on a grid with 16px between columns and 12px
between rows. Field order is reading order and tab order.

### Variants and sizes

| Variant           | Layout                                                                                                                                            | Use                                |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------- |
| Stacked           | Label above control                                                                                                                               | Desktop editors, dialogs, popovers |
| Settings row      | Title (14 medium) and description (13, `--color-textSecondary`) left, control right                                                               | Settings                           |
| Grouped row       | In the touch layout: a 52px row with a 20px icon, an 84px label (14, `--color-textSecondary`), the value (16), and a chevron when it opens a step | Forms in sheets                    |
| Inline (no label) | Cell editors and toolbar filters; the name comes from the column header or `aria-label`                                                           | Tables, toolbars                   |

Required and optional: most fields in the app are optional. A form marks the
exception in words. If one or two fields are required, they are not marked in
advance and the error says so on save ("Choose an account to save this
transaction"). If most fields are required, the optional ones carry
"(optional)" after the label. An asterisk alone is not used.

### States

| State    | What changes                                                                                                                                 | Notes                            |
| -------- | -------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------- |
| Default  | See anatomy                                                                                                                                  |                                  |
| Focus    | The control shows its focus ring. In a grouped row the whole row takes an inset 2px ring in `--color-focusRing`                              | The label does not change colour |
| Invalid  | Control border and error text in `--color-errorText`. Grouped row: inset 2px ring in `--color-errorText` and the placeholder says what to do |                                  |
| Disabled | Label stays `--color-textSecondary`; control disabled; help text gives the reason                                                            |                                  |

### Keyboard and focus

The wrapper adds nothing. Clicking the label focuses the control. Tab order is
the visual order of the controls.

### Touch

In a grouped row the whole row is the target (52px high). A row with a chevron
opens that field's step in the same sheet; a row without one is edited in
place.

### Accessibility

- `label` tied to the control with `for` and `id`. Help and error text are
  tied with `aria-describedby`; the error text has `role="alert"` when it
  appears.
- Contrast: `textSecondary` and `textTertiary` on `background` and on
  `backgroundSunken` (the editor panel), `errorText` on `background`
  (5.59 / 8.48 / 9.72).

### Mockups

- [Stacked fields in an in-place editor](../mockups/desktop/schedules.html#new)
- [A field error in the editor](../mockups/desktop/schedules.html#error)
- [Settings rows](../mockups/desktop/settings.html#default)
- [Grouped rows in the transaction sheet](../mockups/mobile/transaction-entry.html#fast-path)
- [An invalid grouped row](../mockups/mobile/transaction-entry.html#errors)

## Amount field

Enters money. Desktop uses a text field that understands arithmetic. The touch
layout uses a large read-out, the **amount hero**, with an in-app **keypad**.
The contract is in [1.5 Amount field](../04-interaction-specs.md#15-amount-field).

### Anatomy

Desktop:

1. **Field**: a cell editor in tables, or a standalone field 112px wide or
   more in editors. Right aligned, tabular figures
   (`--font-features-number`), 13/20.
2. **Placeholder**: `0.00` in `--color-textTertiary` when empty. In a split
   line it shows what is left, for example "12.00 left".
3. **Arithmetic preview**: while the text contains an operator, a small
   inverse label ("= 67.57", 12px, `--color-inverseBackground` and
   `--color-inverseText`, radius 6, padding 4 8) sits 4px under the field,
   right aligned.
4. **Error message**: as in [Validation](#validation), anchored under the
   field.

Touch layout:

1. **Type control** (transactions only): the Expense / Income
   [segmented control](actions.md#segmented-control), 220px wide, centred.
2. **Amount hero**: 40/44 semibold, letter-spacing -0.02em, tabular figures,
   centred. While active it has a 2px underline in `--color-focusRing`. Income
   is shown with a plus sign in `--color-numberPositive`; an expense is shown
   without a sign in `--color-text`.
3. **Running sum** (while adding or subtracting): 14/20
   `--color-textSecondary` under the hero, for example "12.60 + 12.50".
4. **Keypad**: a 4 column grid on `--color-backgroundSunken` with a 1px top
   border in `--color-border`, 6px gaps, 8px padding, and
   `env(safe-area-inset-bottom)` plus 4px below.
   - **Digit keys** `0` to `9` and the **decimal key**: 52 high, radius 8,
     fill `--color-backgroundRaised`, 1px border `--color-border`, 22px medium.
   - **Operator keys** backspace, `+` and `−`: same size, fill
     `--color-backgroundActive`, `--color-textSecondary`, 18px.
   - **Forward key**: fill `--color-accent`, label `--color-accentContrast`,
     16 semibold with a 20px icon, in the bottom right corner.

   | Row | Keys                                    |
   | --- | --------------------------------------- |
   | 1   | `1` `2` `3` backspace                   |
   | 2   | `4` `5` `6` `+`                         |
   | 3   | `7` `8` `9` `−`                         |
   | 4   | `.` `0` forward key (spans two columns) |

   Where a sheet can move on to another amount (budget categories), row 4 is
   `.` `0` **Done** (operator style) and the forward key **Next** (one column
   each).

### Variants and sizes

| Variant                | Where                             | Notes                                                                                                                                                |
| ---------------------- | --------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| Payment / Deposit pair | Transaction table                 | Two cells, 104px each. A transaction has one amount: committing a value in one clears the other. Only deposits are tinted (`--color-numberPositive`) |
| Single signed amount   | Budget cells, transfer, reconcile | One field. A negative value shows a minus sign and `--color-numberNegative`                                                                          |
| Amount with operator   | Schedule and rule editors         | A select ("is exactly", "is approximately", "is between") followed by one or two amount fields                                                       |
| Split line amount      | Split transaction lines           | Placeholder shows what is left; `=` fills it                                                                                                         |
| Amount hero and keypad | Touch layout                      | Transaction, budget, transfer, reconcile and schedule amounts                                                                                        |

The forward key's label says what it will do:

| Label        | When                                                                  | Result                                                    |
| ------------ | --------------------------------------------------------------------- | --------------------------------------------------------- |
| Next         | A required field after the amount is still empty                      | Commits the amount and opens the first empty field's step |
| Save         | Nothing required is empty                                             | Commits the amount and saves                              |
| Done         | Editing the amount of an existing item, or the last amount in a chain | Commits and returns to the form with its Save bar         |
| Next (chain) | Budget sheet                                                          | Commits and moves the same sheet to the next category     |
| Start        | Reconcile balance                                                     | Commits and starts reconciling                            |
| Fill 12.00   | A split line with money left to assign and nothing typed              | Puts the remainder in the line                            |

The keypad is shown while the amount is active. The amount stops being active
when the forward key is pressed, or when the last required field is filled
from a suggestion chip while the amount is not zero. The keypad then gives way
to the Save bar in the same bottom zone.

### States

| State                | What changes                                                                                                                                       | Notes                                                 |
| -------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Empty                | Placeholder `0.00` (desktop) or hero `0.00` in `--color-text`                                                                                      |                                                       |
| Focus (desktop)      | As a cell editor or standalone field; the whole value is selected                                                                                  | Typing replaces the value                             |
| Active (touch)       | 2px underline in `--color-focusRing` under the hero; keypad shown                                                                                  |                                                       |
| Not active (touch)   | No underline; keypad hidden                                                                                                                        | Tapping the hero makes it active again                |
| Arithmetic           | Preview label (desktop) or running sum (touch)                                                                                                     | The result is committed, not the expression           |
| Invalid              | The field stays open with the typed text, ring `--color-errorText`, message under it: "Not a number yet. Finish it, or press Esc to restore 63.07" | Appears on commit, never while typing                 |
| Key pressed (touch)  | Key fill `--color-backgroundActive` within 80ms                                                                                                    | Optional light haptic where the platform provides one |
| Disabled / read-only | As [Text input](#text-input). In privacy mode the value is masked and announced as "hidden"                                                        |                                                       |

### Keyboard and focus

Desktop:

| Key                       | Result                                                                                                    |
| ------------------------- | --------------------------------------------------------------------------------------------------------- |
| Digits, decimal separator | Type the amount. The decimal separator follows the number format setting                                  |
| `+` `-` `*` `/`           | Arithmetic; the preview shows the result                                                                  |
| `=` (split line)          | Fills what is left to assign                                                                              |
| Tab / Shift+Tab           | Commit and move. From Payment, Tab goes to Deposit, then Cleared                                          |
| Enter                     | Commit, then the container's rule: save the new row, move down in a table or the budget grid, save a form |
| Shift+Enter               | Commit and move up (tables)                                                                               |
| Up / Down                 | In the budget grid: commit and move. Elsewhere: no effect                                                 |
| Escape                    | Restore the value and return to the cell cursor. The same in Payment, Deposit and every other cell        |

If the text cannot be read as a number, Tab and Enter do not move: the field
stays open with its message, and Escape restores the old value.

Touch layout with a hardware keyboard: digits, the decimal separator, `+`,
`-` and Backspace type into the amount; Enter presses the forward key; Tab
moves to the next field; Escape follows the ladder in
[1.1 Keys](../04-interaction-specs.md#11-keys).

### Touch

- The amount field uses `inputmode="none"` so the system keyboard never
  opens; the keypad is part of the sheet. This is what the experimental
  calculator input does today, and it removes the wait for the system
  keyboard and the iOS rule that blocks focusing a field without a tap.
- **The amount is active as soon as its sheet opens.** No tap is needed
  before the first digit.
- **Cents fill**: digits enter from the right. `1` `2` `3` `4` reads 0.01,
  0.12, 1.23, 12.34. With "Hide decimal places" on, digits fill whole units.
- **Decimal key**: for people who type the point. After it is pressed, the
  digits typed so far are the whole part and the next two digits are the
  decimals: `8` `6` `.` `4` `2` and `8` `6` `4` `2` both give 86.42, and `1`
  `2` `.` gives 12.00.
- **Backspace** removes the last digit. Holding it clears the amount; pressing
  it repeatedly does the same, so the hold is a shortcut and not the only way.
- **`+` and `−`** start a new operand and show the running sum.
- Keys are 52px high and at least 86px wide on a 390px screen. The forward key
  is always bottom right.
- Quick-fill [suggestion chips](actions.md#chip) (budget: last month, 3 month
  average, 6 month average; split: none) sit directly above the keypad.

### Accessibility

- Desktop: a text `input` with `inputmode="decimal"`, named by its column or
  label. The arithmetic preview and the error are tied with
  `aria-describedby`; the error has `role="alert"`.
- Touch: the hero is an `input` (`inputmode="none"`) named "Amount". Keypad
  keys are `button` elements in a group named "Amount keypad"; backspace is
  named "Delete", the forward key by its label. The value is announced through
  a polite live region after each key, with its sign ("86 dollars 42, expense"
  follows the screen reader's own number reading).
- Sign is never colour alone: income has a plus sign, negative values a minus
  sign.
- Contrast: `numberPositive` and `numberNegative` on `background`
  (6.44 / 9.59 / 10.99 and 5.59 / 8.48 / 9.72), `accentContrast` on `accent`
  for the forward key.

### Mockups

- [Typing the amount in the new row](../mockups/desktop/transaction-entry.html#keyboard-entry)
- [Arithmetic preview](../mockups/desktop/transaction-entry.html#edit)
- [`=` and "left to assign" in a split](../mockups/desktop/transaction-entry.html#split)
- [An amount that cannot be read](../mockups/desktop/transaction-entry.html#errors)
- [Budget cell with arithmetic](../mockups/desktop/budget.html#editing)
- [Amount hero and keypad](../mockups/mobile/transaction-entry.html#fast-path)
- [Income, running sum, Save on the forward key](../mockups/mobile/transaction-entry.html#add-another)
- [Fill on the forward key](../mockups/mobile/transaction-entry.html#split)
- [Budget keypad with Done and Next](../mockups/mobile/budget.html#edit-budgeted)
- [Reconcile balance with Start](../mockups/mobile/reconcile.html#start)

## Autocomplete

A text field that picks one item from a list: payee, category or account. The
shared rules come first, then what differs for each list. The contract is in
[1.3 Autocomplete](../04-interaction-specs.md#13-autocomplete-payee-category-account).

### Anatomy

1. **Field**: a cell editor or a standalone text input.
2. **Inline completion**: once a character is typed, the rest of the best
   match is shown after the caret in `--color-textTertiary` ("kr" then
   "oger").
3. **List**: a popover 4px below the field, left edges aligned. Fill
   `--color-backgroundRaised`, radius 8, `--shadow-overlay`, padding 4. Width
   is the field's width or 280px, whichever is larger (payee 320). It shows up
   to ten rows, then scrolls. It flips above the field when there is no room
   below. The always-dark list is retired.
4. **Section label**: 11px semibold uppercase, +0.04em, `--color-textTertiary`,
   padding 8 8 4.
5. **Item**: 28 high, padding 0 8, radius 4, 13/20. The matched part of the
   name is semibold with an underline in `--color-accentBorder`.
6. **Item detail**: right aligned, 12px, `--color-textTertiary`: the category
   a payee's rule fills, or a category's or account's balance in tabular
   figures.
7. **Highlighted item**: fill `--color-backgroundActive`, and the key cap of
   the key that accepts it at the end of the row.
8. **Action items**: after a 1px `--color-border` separator. Each has a 16px
   leading icon ("Create payee", "Split transaction").
9. **Footer**: key cap hints on `--color-backgroundSunken`, 11px, with a 1px
   top border. It names accept, choose and revert.

### Variants and sizes

| List     | Sections                                                                                                                                              | Item detail                             | Action items                                                                                |
| -------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------- | ------------------------------------------------------------------------------------------- |
| Payee    | With nothing typed: Suggested payees, Payees, Transfer to or from (as today). While typing: matches ranked best first, transfer accounts after payees | The category the payee's rule will fill | "Create payee 'x'", always last. Not shown when the text matches a payee exactly (as today) |
| Category | Category groups in budget order; hidden categories are handled as today                                                                               | Balance (as today)                      | "Split transaction", last                                                                   |
| Account  | On budget, Off budget, then Closed accounts where the context allows them                                                                             | Balance                                 | None                                                                                        |

Other differences:

- **Rule hint**: when accepting a payee fills the category by rule, the
  category arrives with a 16px rule icon before it and is selected, so Tab
  keeps it and typing replaces it.
- **Transfer payees** show the transfer icon before the account name. Choosing
  one makes the transaction a transfer, as today; the Category cell then reads
  "Transfer".
- **"Create payee"** is highlighted only when nothing matches. Then the key
  that would accept a match creates the payee.
- **"Split transaction"** is an ordinary item: it matches the text "split" and
  is accepted like any other.

Bulk edit, the transfer form in a budget popover and filter values use the same
component in a standalone field.

### States

| State                                | What changes                                                                                                          | Notes                                                                                                                                                                                                        |
| ------------------------------------ | --------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Focused, nothing typed               | List open, nothing highlighted, current value selected in the field                                                   | Tab and Enter keep the value                                                                                                                                                                                 |
| Typing, match found                  | Best match highlighted and completed inline                                                                           |                                                                                                                                                                                                              |
| Typing, no match (payee)             | Only "Create payee 'x'" is listed and it is highlighted; the footer says "No payee matches. Tab or Enter creates it." | Not an error                                                                                                                                                                                                 |
| Typing, no match (category, account) | The list says "No matches" in `--color-textTertiary`; nothing is highlighted                                          | Focus is never trapped: Tab and Enter keep the previous value and move on, and the cell carries a "No match" mark (the [invalid](#validation) outline and message) until it is corrected or the row is saved |
| Item hover                           | Fill `--color-backgroundHover`                                                                                        | Hover does not move the keyboard highlight                                                                                                                                                                   |
| Item highlighted                     | Fill `--color-backgroundActive`, key cap at the end                                                                   |                                                                                                                                                                                                              |
| Current value in the list            | A 16px check at the end in `--color-accentText`                                                                       |                                                                                                                                                                                                              |
| Filled by rule                       | Rule icon before the value                                                                                            | The icon stays until the value is changed by hand                                                                                                                                                            |
| Loading                              | Three placeholder rows at 28px, no shimmer                                                                            | Only if the list is not ready within 200ms                                                                                                                                                                   |
| Disabled / read-only                 | As [Text input](#text-input); the list does not open                                                                  | Transfer payees are read-only on the payees page                                                                                                                                                             |

### Keyboard and focus

| Key              | Result                                                                                                                                                                                                                                                                                                        |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Focus            | The list opens (as today) and the current value is selected                                                                                                                                                                                                                                                   |
| Typing           | Filters; the best match is highlighted and completed inline                                                                                                                                                                                                                                                   |
| Down / Up        | Move the highlight. From nothing highlighted, Down goes to the first item and Up to the last. Wraps                                                                                                                                                                                                           |
| Tab              | Accepts the highlighted item, commits, and moves to the next field. One press. With nothing typed, keeps the value and moves on                                                                                                                                                                               |
| Shift+Tab        | The same, moving back                                                                                                                                                                                                                                                                                         |
| Enter            | Accepts the highlighted item and commits in the same press. Then: in an existing row, moves down the column still editing; in the new-transaction row and in forms, moves to the next field when there was a pending choice, and saves when there was none; in the rule editor, moves to the next empty value |
| Escape           | Closes the list and restores the previous value. The next Escape follows the ladder: back to the cell cursor, or close the editor                                                                                                                                                                             |
| Click on an item | Accepts it and commits. Focus stays in the field with the list closed, so the keyboard flow can continue from there                                                                                                                                                                                           |
| Click outside    | Accepts the highlighted item if there is a pending choice, otherwise keeps the value, and closes                                                                                                                                                                                                              |

Focus never leaves the field while the list is open, and the list never holds
focus, so Tab always moves on.

### Touch

In the touch layout an autocomplete is a **step** inside the sheet that holds
the form, not a floating list.

1. **Header**: Back (top left) returns to the form without changing the
   value; the title names the field. The category step has "Split" top right.
2. **Search field**: touch size, full width, under the header.
   - Payee step: focused on entry with the text keyboard up
     (`inputmode="text"`, `autocapitalize="words"`, `enterkeyhint="next"`).
     The keyboard's Next key accepts the highlighted row.
   - Category and account steps: not focused on entry. The list is shown
     first with no keyboard, because one tap on a row is faster than typing.
     Tapping the search field raises the keyboard (`inputmode="search"`).
3. **List**: 52px rows in grouped cards, name left, detail right (rule
   category or balance). Payees list "Recent" first. The best match is first
   and highlighted with `--color-accentSubtle` while typing. "Create payee"
   is the last row.
4. **Suggestion chips**: the five most used payees are shown on the form
   itself, above the keypad, so the common case skips this step
   ([Chip](actions.md#chip)).

Tapping a row accepts it and moves on: to the next empty required field's
step, or back to the form when nothing is empty
([L. Add a transaction on mobile](../04-interaction-specs.md#l-add-a-transaction-on-mobile)).
Rows are at least 52px high. The current value has a check at the end.

### Accessibility

- ARIA combobox pattern: the field has `role="combobox"`,
  `aria-expanded`, `aria-controls` and `aria-activedescendant`; the list is a
  `listbox` with `option` items and `group` sections named by their labels.
  `aria-autocomplete="both"` because of the inline completion.
- The highlighted option is announced as it changes, with its detail ("Kroger,
  fills Groceries").
- "Create payee 'x'" is an option, announced as "Create payee x, no payee
  matches".
- A value filled by a rule is announced once, politely: "Category set to
  Groceries by rule".
- The footer hints are available as the field's description.
- Contrast: `text` on `backgroundRaised` and on `backgroundActive`,
  `textTertiary` on `backgroundRaised` for details (5.31 or better).

### Mockups

- [Payee list with inline completion and rule categories](../mockups/desktop/transaction-entry.html#keyboard-entry)
- [Category list with balances and Split](../mockups/desktop/transaction-entry.html#edit)
- [No match: Create payee highlighted](../mockups/desktop/transaction-entry.html#errors)
- [Category popover for selected rows](../mockups/desktop/account.html#cell-cursor)
- [Payee autocomplete in the schedule editor](../mockups/desktop/schedules.html#new)
- [Payee and category steps](../mockups/mobile/transaction-entry.html#next-chain)
- [Account step](../mockups/mobile/transaction-entry.html#steps)
- [Value autocomplete in a rule condition](../mockups/mobile/rules.html#condition)

## Select

Picks one value from a short fixed list that is not searched: date format,
rule field and operator, amount operator, month count. Use an
[autocomplete](#autocomplete) when the list is long or user-made, and a
[segmented control](actions.md#segmented-control) for two to four options that
should all stay visible.

### Anatomy

1. **Trigger**: looks like a text input at the same size (28, 32 or 44 high,
   1px `--color-borderControl`, radius 6 or 8) with the current value and a
   chevron at the end (6px, 1.5px stroke, `--color-textSecondary`). In a
   toolbar a ghost trigger without a border is allowed.
2. **List** (desktop): a menu popover 4px below the trigger, at least as wide
   as the trigger, fill `--color-backgroundRaised`, radius 8,
   `--shadow-overlay`, padding 4.
3. **Option**: 28 high, padding 0 8, radius 4, 13/20. An optional detail on
   the right in `--color-textTertiary` (the date format list shows today's
   date written each way).
4. **Current value**: a 16px check at the end of its option.
5. **Option sheet** (touch layout): a bottom sheet with a grabber, a title, a
   Close button and 52px option rows.

### Variants and sizes

| Variant       | Trigger                                    | List          | Use                  |
| ------------- | ------------------------------------------ | ------------- | -------------------- |
| Field select  | Bordered, sm or md                         | Anchored menu | Editors, settings    |
| Inline select | Ghost, sm                                  | Anchored menu | Rule lines, toolbars |
| Touch select  | A grouped row with the value and a chevron | Option sheet  | Touch layout         |

### States

| State                                            | What changes                                         | Notes                                         |
| ------------------------------------------------ | ---------------------------------------------------- | --------------------------------------------- |
| Default, hover, focus-visible, disabled, invalid | As [Text input](#text-input)                         |                                               |
| Open                                             | Trigger keeps its focus ring; `aria-expanded="true"` |                                               |
| Option hover                                     | Fill `--color-backgroundHover`                       |                                               |
| Option highlighted                               | Fill `--color-backgroundActive`                      | The option Enter will choose                  |
| Option current                                   | Check at the end                                     | On opening, the current option is highlighted |
| Option disabled                                  | Text `--color-textDisabled`; skipped by arrows       |                                               |

### Keyboard and focus

| Key                  | Result                                                                      |
| -------------------- | --------------------------------------------------------------------------- |
| Enter, Space or Down | Opens the list with the current option highlighted                          |
| Up / Down            | Move the highlight. Does not wrap                                           |
| Home / End           | First or last option                                                        |
| A letter             | Jumps to the next option that starts with it                                |
| Enter                | Chooses the highlighted option, commits, closes. Focus stays on the trigger |
| Tab                  | Chooses the highlighted option, commits, closes and moves to the next field |
| Escape               | Closes without changing the value; focus stays on the trigger               |

With the list closed, Enter on the trigger opens it and does not save the
form; Ctrl/Cmd+Enter still saves.

A setting applies as soon as it is chosen and shows a quiet "Saved" beside the
control.

### Touch

The row opens an option sheet from the bottom, within reach of the thumb.
Tapping an option applies it and closes the sheet. Swiping down, tapping the
scrim or Close leaves the value unchanged. No keyboard is shown.

### Accessibility

Trigger: `role="combobox"` with `aria-haspopup="listbox"`, `aria-expanded` and
a label. List: `listbox` with `option` items and `aria-selected` on the
current one. In the touch layout the sheet is a dialog named by its title and
the options are radios.

### Mockups

- [Date format select, open](../mockups/desktop/settings.html#select-open)
- [Amount operator in the schedule editor](../mockups/desktop/schedules.html#new)
- [Option sheet](../mockups/mobile/settings.html#formatting)
- [Field and operator rows in a rule condition](../mockups/mobile/rules.html#condition)

## Date picker

Enters one date, by typing or by stepping. The contract is in
[1.4 Date field](../04-interaction-specs.md#14-date-field).

### Anatomy

Desktop:

1. **Field**: a cell editor or standalone text input showing the date in the
   user's date format, tabular figures.
2. **Calendar popover**: 4px below the field, 262px wide, padding 12, fill
   `--color-backgroundRaised`, radius 8, `--shadow-overlay`.
3. **Month header**: previous and next month buttons (ghost, icon-only, xs)
   either side of the month and year (13 semibold, centred).
4. **Weekday row**: 11px medium, `--color-textTertiary`. The first day follows
   the "First day of the week" setting.
5. **Day grid**: seven 32px columns with 2px gaps; each day 28 high, radius 6,
   13px tabular.
6. **Footer**: key cap hints for today, step a day, step a week and accept.

Touch layout (the **date step** in a sheet):

1. **Header**: Back and the title "Date".
2. **Quick chips**: Today, Yesterday and the two days before that, as
   [suggestion chips](actions.md#chip). The chip for the current value is
   selected.
3. **Month header**: 44 by 44 previous and next buttons either side of the
   month and year (16 semibold).
4. **Day grid**: seven equal columns; each day 44 high, pill radius, 16px.

### Variants and sizes

| Variant    | Use                                                       |
| ---------- | --------------------------------------------------------- |
| Cell date  | Date column in tables                                     |
| Field date | Schedule editor, filters, bulk edit                       |
| Date step  | Touch layout                                              |
| Range      | Reports use the date range picker, specified with reports |

### States

| State                 | What changes                                                                                                            | Notes                                                    |
| --------------------- | ----------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------- |
| Field focus           | Calendar open, whole date selected                                                                                      | T, +, − act as commands while the whole date is selected |
| Day default           | `--color-text`                                                                                                          |                                                          |
| Day hover             | Fill `--color-backgroundHover`                                                                                          |                                                          |
| Today                 | 1px inset ring in `--color-borderControl`                                                                               | Named "today" for assistive technology                   |
| Selected day          | Fill `--color-accent`, text `--color-accentContrast`, semibold                                                          | Follows the field as the user types or steps             |
| Day outside the month | Text `--color-textTertiary`                                                                                             | Still selectable, so it keeps 4.5:1                      |
| Unavailable day       | Text `--color-textDisabled`, not selectable                                                                             | Only where a range is limited                            |
| Invalid text          | The field keeps the text, ring `--color-errorText`, message "That is not a date. Type it like 12/24/2026, or press Esc" | On commit only                                           |

### Keyboard and focus

| Key                             | Result                                                                                                                   |
| ------------------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| Focus                           | Selects the whole date. The calendar stays closed, so it never covers the rows under a new row (today it opens on focus) |
| Click, a stepping key, Alt+Down | Opens the calendar                                                                                                       |
| Digits and separators           | Type a date, parsed as today                                                                                             |
| T (whole date selected)         | Today                                                                                                                    |
| + / − (whole date selected)     | One day later or earlier. The date stays selected, so the key can be repeated                                            |
| Left / Right                    | One day earlier or later (as today)                                                                                      |
| Up / Down                       | One week earlier or later (as today)                                                                                     |
| Tab / Shift+Tab                 | Accept and move to the next or previous field. One press                                                                 |
| Enter                           | Accept and commit in the same press, then the container's Enter rule as for an autocomplete                              |
| Escape                          | Close the calendar and restore the previous date. The next Escape follows the ladder                                     |
| Click on a day                  | Accept that day and close. Focus stays in the field                                                                      |

Once a digit has been typed, T, + and − are plain text again, so formats that
use "-" as a separator are not affected. Focus stays in the field the whole
time; the calendar is never a tab stop.

### Touch

- The date row on the form shows "Today", "Yesterday" or the date. Tapping it
  opens the date step.
- Tapping a chip or a day accepts it and returns to the form at once.
- Swiping the grid sideways changes month; the previous and next buttons do
  the same.
- No keyboard is shown. With a hardware keyboard the desktop keys apply.

### Accessibility

- Desktop: the field is a `combobox` that controls a `grid` of days; the
  selected day is exposed through `aria-activedescendant` and announced in
  full ("Tuesday, December 22, 2026") when it changes by key.
- Touch: day buttons are named in full; the month header is a live region
  when the month changes.
- The T, + and − commands are listed in the field's description and in the
  popover footer.
- Contrast: `accentContrast` on `accent` for the selected day, `textTertiary`
  on `backgroundRaised` for days outside the month.

### Mockups

- [Date field with its calendar and key hints](../mockups/desktop/transaction-entry.html#date)
- [Date selected in the new row](../mockups/desktop/transaction-entry.html#new-row)
- [Date step with quick chips](../mockups/mobile/transaction-entry.html#steps)

## Recurrence picker

Sets how a schedule repeats. It opens from the Repeats control in the schedule
editor and always shows the rule back as a sentence with the next dates, so a
mistake is visible before saving.

### Anatomy

Desktop (popover anchored to the Repeats field, 376px wide, padding 12, 8px
between lines):

1. **Rule line**: "Repeats every" + interval (number input, 48px) + unit
   select (day, week, month, year) + "on the" + day select (for months: a day
   of the month or "last day"; for weeks: weekday choices).
2. **Add a day** (months): adds another day-of-month line.
3. **Weekend line**: a checkbox "Move schedule" + a select (before, after) +
   "weekend".
4. **Ends line**: a select (never, after a number of times, on a date) with
   its number input or date field.
5. **Next dates**: the next three dates, 13px tabular,
   `--color-textSecondary` label.
6. **Footer**: Cancel (`Esc`) and Apply (`Enter`, primary), right aligned.

Touch layout (a sheet over the schedule editor):

1. "Repeat this schedule" toggle.
2. "Every" stepper (44px minus and plus buttons around the number).
3. Unit segmented control (Day, Week, Month, Year).
4. Rows for the day, the weekend rule and the end, each opening an option
   sheet.
5. The sentence ("Every month on the 28th.") and the next three dates.
6. Done and Cancel.

### Variants and sizes

| Variant | Container       | Use          |
| ------- | --------------- | ------------ |
| Popover | Anchored, 376px | Desktop      |
| Sheet   | Bottom sheet    | Touch layout |

### States

| State                 | What changes                                                                                                                         | Notes                                  |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------- |
| Closed, not repeating | The Repeats checkbox is off; the field reads "Does not repeat"                                                                       |                                        |
| Closed, repeating     | The field reads the sentence, for example "Every month on the 28th"                                                                  | Activating it reopens the picker       |
| Open                  | Focus in the interval input                                                                                                          | The next dates update as values change |
| Invalid               | The offending control shows the error state with a message, for example "Enter 1 or more"; Apply stays enabled and moves focus to it |                                        |

### Keyboard and focus

| Key                           | Result                                                                                                                            |
| ----------------------------- | --------------------------------------------------------------------------------------------------------------------------------- |
| Space on the Repeats checkbox | Turns repeating on and opens the picker with focus in the interval                                                                |
| Tab / Shift+Tab               | Move through the picker's controls. From the last control Tab reaches Cancel and Apply, then leaves the popover, which applies it |
| Arrow keys                    | Step the interval (Up/Down); change a select or segmented control                                                                 |
| Enter                         | Apply and close. On an open select inside the picker, Enter first chooses the option                                              |
| Escape                        | Closes an open select first; otherwise cancels the picker and discards its changes                                                |

Both Apply and Cancel return focus to the Repeats field in the editor.
Ctrl/Cmd+Enter applies the picker and saves the schedule.

### Touch

Steppers and rows are at least 44px high. Changing anything updates the
sentence and the dates at once. Done keeps the changes; Cancel or a swipe down
discards them. The interval uses the stepper, so no keyboard is needed.

### Accessibility

- The popover is a `dialog` named "Repeats", not modal: Tab can leave it.
- The sentence and the next dates are a polite live region.
- The interval is a `spinbutton` with a minimum of 1.

### Mockups

- [Recurrence popover](../mockups/desktop/schedules.html#repeat)
- [Recurrence sheet](../mockups/mobile/schedules.html#repeat)

## Validation

How every input in this file reports a problem. The goal is that an error
costs as few keys as possible to fix and never costs typed text.

### Anatomy

1. **Field marking**: the control's border or ring in `--color-errorText`.
2. **Message**: 12/16 `--color-errorText` with a 12px alert icon.
   - Standalone field: below the control, in place of the help text.
   - Cell: a small label anchored 4px under the cell, fill
     `--color-errorSubtle`, 1px border `--color-errorBorder`, radius 4,
     padding 2 8, one line.
   - Touch layout: an error banner at the top of the form
     (`--color-errorSubtle`, `--color-errorBorder`, `--color-errorText`, 44px
     min height) and the same marking on the row.
3. **Summary** (editors with several fields): one line in the editor footer,
   "2 fields need attention", next to Save.

### Variants and sizes

| Kind            | Example                                                      | Where the message goes                                                                  |
| --------------- | ------------------------------------------------------------ | --------------------------------------------------------------------------------------- |
| Missing         | "Choose an account to save this transaction"                 | On the field                                                                            |
| Cannot be read  | "Not a number yet. Finish it, or press Esc to restore 63.07" | On the field                                                                            |
| Not in the list | "Choose a category from the list, or press Esc"              | On the field                                                                            |
| Does not add up | "12.00 left to assign"                                       | In the strip beside the action it blocks, as a warning pill, before any attempt to save |
| Failed to save  | "Could not save. Your changes are still here. Try again"     | A banner in the editor, with Try again                                                  |

### States

| State            | What changes                                                                              |
| ---------------- | ----------------------------------------------------------------------------------------- |
| Untouched        | No marking, even for a field that will be required                                        |
| Typing           | No marking. Errors do not appear on every keystroke                                       |
| Invalid          | Marking and message appear when the field is committed (Tab, Enter, blur) or on save      |
| Invalid, focused | The ring is `--color-errorText` in place of `--color-focusRing`, same width               |
| Corrected        | Marking and message clear as soon as the text becomes valid, without waiting for a commit |

### Rules

1. **When**: on commit of the field, or on save for a field that was never
   visited. Never while typing.
2. **Where**: on the field that has the problem. A toast is not used for a
   field error.
3. **Wording**: what is wrong and what to do, in one sentence, in plain words,
   naming the key that helps where there is one. No "Invalid input", no error
   codes, no blame.
4. **Focus**: on save, focus moves to the first field that needs attention
   ([1.2 Focus](../04-interaction-specs.md#12-focus)). The editor, row or
   sheet stays open.
5. **Nothing is discarded**: the typed text stays in the field. Escape
   restores the previous value if the user wants it back.
6. **A field that cannot be read stays open.** Tab and Enter do not move on,
   because moving on would mean committing something the app cannot store.
   This is the one case in which Tab does not move, and it lasts only until
   the text is fixed or Escape is pressed. Clicking elsewhere restores the
   previous value and shows a toast that offers the typed text back, so it is
   not lost.
7. **Save stays enabled.** Pressing it is how the user finds out what is
   missing. A primary action is disabled only when its surroundings already
   say why (the split strip).
8. **No match is not an error** where creating is possible: "Create payee"
   takes the highlight instead.
9. **An autocomplete never holds focus.** A category or account with no match
   keeps its previous value when Tab or Enter is pressed, focus moves on, and
   the cell is marked "No match" until it is corrected or the row is saved.

### Keyboard and focus

| Key            | Result on an invalid field                                            |
| -------------- | --------------------------------------------------------------------- |
| Typing         | Edits the text; the marking clears once it is valid                   |
| Tab / Enter    | Commit if now valid and move on as usual; otherwise stay              |
| Escape         | Restore the previous value, clear the error, follow the Escape ladder |
| Ctrl/Cmd+Enter | Try to save; focus moves to the first field that needs attention      |

### Touch

- Tapping Save with something missing shows the banner, marks the row and
  scrolls it into view above the Save bar. The next tap on that row opens its
  step.
- The banner is at least 44px high and is not dismissed by hand; it goes when
  the problem is fixed.

### Accessibility

- `aria-invalid="true"` on the control and `aria-describedby` to the message.
- The message has `role="alert"` so it is read when it appears. When several
  fields fail at once, only the summary is an alert and each field keeps its
  description.
- Error is never colour alone: there is always an icon and a sentence.
- Contrast: `errorText` on `background` (5.59 / 8.48 / 9.72) and on
  `errorSubtle` (5.08 / 6.99 / 7.81); the `errorText` ring is 3:1 or better
  on every surface.

### Mockups

- [Missing account, unreadable amount, no payee match](../mockups/desktop/transaction-entry.html#errors)
- [A field error in the schedule editor](../mockups/desktop/schedules.html#error)
- [Split that does not add up yet](../mockups/desktop/transaction-entry.html#split)
- [Missing account on mobile](../mockups/mobile/transaction-entry.html#errors)
- [Empty value in a rule on mobile](../mockups/mobile/rules.html#error)
