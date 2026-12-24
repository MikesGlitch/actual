# Data display

Tables, rows, the budget grid, balances, cards, mobile lists and charts.

The keys and focus rules that these components share are defined once in
[04-interaction-specs.md](../04-interaction-specs.md), part 1. This file says
how each component applies them and does not restate them in full. Buttons,
checkboxes, pills and all input types are specified in
[actions.md](actions.md) and [inputs.md](inputs.md).

Three terms are used throughout:

- **Cell cursor**: keyboard focus on one cell that is not being edited. Used
  where single cells are edited (transaction table, budget grid).
- **Row cursor**: keyboard focus on a whole row. Used where the row is the
  unit that is opened or acted on (schedules, rules, payees).
- **Edit mode**: a cell showing its input. Reached from the cell cursor with
  Enter or F2, or with a click.

## Data table

The container for every list of records on desktop: transactions, schedules,
rules, payees, report tables. Do not use it for settings or forms; those are
cards with rows (see [Card](#card)).

### Anatomy

1. **Container.** `--color-background`, 1px `--color-border`,
   `--radius-md`. No shadow. It fills the content width.
2. **Header row.** 30px high, `--color-backgroundSunken`, top corners
   `--radius-md`. Labels 12/16 medium in `--color-textSecondary`, sentence
   case.
3. **Body rows.** 32px (`--row-table`), text 13/20 regular in `--color-text`.
   A 1px `--color-border` divider under each row except the last. There are no
   vertical rules.
4. **Cells.** 8px left and right padding, 6px gap between an icon and its
   text. Content is vertically centred.
5. **Selection column** (optional). 36px wide, a checkbox centred, no padding.
6. **Status column** (optional). 40px wide, centred (cleared mark, row menu).

Column rules:

| Content                             | Alignment          | Type                                                                                               |
| ----------------------------------- | ------------------ | -------------------------------------------------------------------------------------------------- |
| Text (payee, notes, category, name) | Left               | Regular. Truncates with an ellipsis; the full value shows in a tooltip on hover and on focus       |
| Money                               | Right              | Tabular figures (`--font-features-number`). Never truncated: the column has a fixed width of 104px |
| Dates                               | Left               | Tabular figures, fixed width of 96px                                                               |
| Checkboxes, cleared marks, icons    | Centre             |                                                                                                    |
| Header label                        | Same as its column |                                                                                                    |

Secondary cell text (notes, hints) uses `--color-textSecondary`; placeholders
and empty-value hints use `--color-textTertiary`.

### Variants and sizes

| Variant         | Use                         | Difference                                                                          |
| --------------- | --------------------------- | ----------------------------------------------------------------------------------- |
| Editable grid   | Transactions, budget        | Cell cursor, edit mode, see [Table row and cell states](#table-row-and-cell-states) |
| Record list     | Schedules, rules, payees    | Row cursor; a row opens into an in-place editor panel                               |
| Read-only table | Report data, rule preview   | No cursor; rows are not interactive                                                 |
| With selection  | Transactions, rules, payees | Selection column and [Selection bar](#selection-bar)                                |

There is one row height on desktop, 32px. The 43px Schedules row is retired.

### States

| State                  | What changes                                                                                                                                        | Notes                                                     |
| ---------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------- |
| Default                | As in anatomy                                                                                                                                       |                                                           |
| Sortable header, hover | Label in `--color-text`                                                                                                                             | Sorting exists today in the transaction table and is kept |
| Sorted header          | Label in `--color-text`, a 12px arrow after it                                                                                                      | Arrow up is ascending                                     |
| Header focus-visible   | 2px `--color-focusRing` inset                                                                                                                       |                                                           |
| Sticky header          | Stays at the top of the scroll area at `--z-sticky`; a 1px `--color-borderStrong` line replaces its bottom divider while rows are scrolled under it |                                                           |
| Loading                | Rows of [skeleton](overlays.md#loading-and-skeleton) bars in the final column layout                                                                | No spinner over the table                                 |
| Empty                  | The body is replaced by an [empty state](overlays.md#empty-state); the header row stays                                                             |                                                           |

### Keyboard and focus

A table is **one tab stop**. Tab moves into it (to the cell or row cursor's
last position, otherwise the first row) and Tab from the last cell of the last
row moves out. Inside, keys follow
[04, 1.1](../04-interaction-specs.md#11-keys).

| Key                                 | Result                                                               |
| ----------------------------------- | -------------------------------------------------------------------- |
| Tab into the table                  | Cursor on its last position, otherwise the first body row            |
| Enter or Space on a sortable header | Sort by that column; again to reverse                                |
| Up, Down                            | Move the cursor one row                                              |
| Left, Right                         | Editable grid: move the cell cursor one cell. Record list: no effect |
| Home, End                           | First, last cell in the row (editable grid)                          |
| Ctrl/Cmd+Home, Ctrl/Cmd+End         | First, last row                                                      |
| Page Up, Page Down                  | One screen of rows                                                   |
| Shift+F10 or the menu key           | Open the row menu, where the row has one                             |

Scrolling keeps the cursor clear of the sticky header and the selection bar.

### Touch

Desktop tables are not used on the narrow layout; see
[Mobile list group and rows](#mobile-list-group-and-rows). On a touch screen at
desktop width a tap behaves as a click and rows keep their 32px height, which
meets the 24px desktop minimum.

### Accessibility

- `role="grid"` for editable grids and record lists, `role="table"` for
  read-only tables. Header cells are `columnheader` with `aria-sort` on the
  sorted column. Each cell is announced with its column name.
- One roving `tabindex="0"`: on the cell under the cell cursor, or on the row
  under the row cursor.
- `aria-rowcount` and `aria-rowindex` are set because rows are virtualised.
- Contrast pairs relied on: `text` and `textSecondary` on `background`,
  `backgroundHover` and `backgroundSelected`; `textTertiary` on `background`
  and `backgroundHover`; `focusRing` on `background` and `backgroundSelected`.

### Mockups

- [desktop/account.html#default](../mockups/desktop/account.html#default)
- [desktop/schedules.html#default](../mockups/desktop/schedules.html#default)
- [desktop/payees.html#default](../mockups/desktop/payees.html#default)
- [desktop/rules.html](../mockups/desktop/rules.html)
- [desktop/reports.html#report](../mockups/desktop/reports.html#report) (read-only table under a chart)

## Table row and cell states

Every state a row or a cell can be in, for the transaction table and the
tables built on the same parts.

### Anatomy

1. **Row.** As in [Data table](#data-table).
2. **Cell cursor.** A 2px `--color-focusRing` outline drawn inside the cell,
   `--radius-xs`.
3. **Editing cell.** The same ring, `--color-background` fill, and the input's
   text and caret in place of the value. Lists and calendars open 4px below
   the cell as a [popover](overlays.md#popover).
4. **New-transaction row.** A row at the top of the table with a 3px
   `--color-accent` stripe on its leading edge and a 1px
   `--color-borderControl` underline in each cell, so cells read as fields.
5. **Key-hint strip.** Directly under the new row, on
   `--color-backgroundSunken`, with the same 3px stripe and a 1px
   `--color-borderStrong` bottom line. Padding 6px 8px 6px 12px, text 12/16 in
   `--color-textSecondary`. Left: key caps with their meaning, or the
   [inline save confirmation](overlays.md#inline-save-confirmation). Right:
   Cancel, then Add (primary), both 24px. The Enter hint follows the state:
   "save and add another" normally, "accept and move on" while a list or
   calendar holds a pending choice.
6. **Cleared mark.** An 18px circle with a 1.5px `--color-borderControl`
   outline. Cleared: filled `--color-numberPositive` with a 12px check in
   `--color-background`. Reconciled: no outline, a 14px padlock in
   `--color-textTertiary`.
7. **Field error.** A message pinned 4px under the cell: 12px text in
   `--color-errorText` on `--color-errorSubtle` with a 1px
   `--color-errorBorder`, `--radius-xs`, with an alert icon.

### Variants and sizes

| Row type                          | Appearance                                                                                                                                                                           |
| --------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Ordinary transaction              | As in anatomy                                                                                                                                                                        |
| New transaction                   | Stripe, underlined cells, key-hint strip. Date and account are prefilled ([04, 1.6](../04-interaction-specs.md#16-defaults))                                                         |
| Split parent                      | Category cell shows the split icon and "Split · n categories"                                                                                                                        |
| Split child line                  | Sits under its parent, inside the same stripe while adding. Date cell empty, payee in `--color-textTertiary`, a remove button (24px, icon) in the status column                      |
| Scheduled preview                 | Text in `--color-textSecondary`, italic, with an "Upcoming" [pill](#pills-in-rows). Not editable in place                                                                            |
| Reconciled                        | Padlock in the cleared column. Editing amount, payee, account or date asks once ([anchored confirmation](overlays.md#anchored-confirmation)); notes and category edit without asking |
| Group row (budget, grouped lists) | `--color-backgroundSunken`, semibold                                                                                                                                                 |
| In-place editor panel             | A row expanded into a form: `--color-backgroundSunken`, 3px `--color-accent` stripe, 16px padding, 1px `--color-borderStrong` bottom line. Used by schedules and rules               |

### States

| State                    | What changes                                                                                       | Notes                                                                          |
| ------------------------ | -------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------ |
| Default                  | `--color-background`                                                                               |                                                                                |
| Hover                    | Row fill `--color-backgroundHover`                                                                 | Also applied to the row under the cell cursor, so the eye can follow it across |
| Selected                 | Row fill `--color-backgroundSelected`, checkbox checked                                            | Never the same colour as hover                                                 |
| Cell cursor              | 2px `--color-focusRing` inset on the cell                                                          | Shown however the cell was reached                                             |
| Row cursor               | 2px `--color-focusRing` inset on the row                                                           | Record lists only                                                              |
| Editing                  | Ring plus `--color-background` fill; text selected on entry                                        | One cell at a time                                                             |
| Invalid                  | Ring in `--color-errorText`, field error under the cell, `aria-invalid`                            | The cell stays in edit mode with the typed text                                |
| Flashed after save       | Row fill `--color-successSubtle`, fading to the default over 600ms                                 | No fade with reduced motion: it appears, then disappears                       |
| Value filled by a rule   | Rule icon (16px, `--color-textTertiary`) before the value; value arrives selected                  |                                                                                |
| Empty editable value     | Placeholder in `--color-textTertiary` (new row only)                                               |                                                                                |
| Disabled cell            | Text in `--color-textDisabled`; the cursor skips it                                                | For example Category on a transfer                                             |
| Locked in reconcile mode | Row on `--color-backgroundSunken`, text `--color-textSecondary`; the cursor skips its cleared cell |                                                                                |

### Keyboard and focus

All keys are those of [04, 1.1](../04-interaction-specs.md#11-keys). Applied to
the transaction table:

| Key                  | On the cell cursor                                                                     | In edit mode                                                                                                     |
| -------------------- | -------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| Arrows               | Move the cursor                                                                        | Caret, list highlight or date step, by field type                                                                |
| Enter, F2            | Edit the cell. On a cleared cell: toggle and move down                                 | Accept any pending choice, commit, move down the same column in edit mode. On the last row: stay, in cursor mode |
| Shift+Enter          |                                                                                        | Commit and move up                                                                                               |
| Tab, Shift+Tab       | Leave the table                                                                        | Commit and move to the next or previous editable cell, continuing into the next row                              |
| Space                | Toggle the row's selection. On a cleared cell: toggle cleared                          | Types a space                                                                                                    |
| Shift+Up, Shift+Down | Extend the selection                                                                   |                                                                                                                  |
| Escape               | Clear the selection if there is one                                                    | Close the open list, then restore the value and return to the cell cursor                                        |
| Letters              | Existing shortcuts (T, D, C and the rest). Typing does not start an edit in this table | Text                                                                                                             |
| Ctrl/Cmd+Z           | Undo                                                                                   | Undo, when the field has no edits of its own                                                                     |

New-transaction row:

| Key                              | Result                                                                                                                                  |
| -------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| T, or the Add transaction button | Open the row; focus in Date, text selected                                                                                              |
| Tab                              | Next field: Date, (Account), Payee, Notes, Category, Payment, Deposit, Cleared. Tab from Cleared saves and starts the next row          |
| Enter                            | With a pending choice: accept it and move to the next field. Otherwise: save, and open a fresh row with the same date and focus in Date |
| Ctrl/Cmd+Enter                   | Save and close the row; cell cursor on the saved row's Date                                                                             |
| Escape                           | Close the list, then restore the field, then close the row. Closing a row that had text shows a "Restore draft" toast                   |
| Space on Cleared                 | Toggle cleared                                                                                                                          |
| `=` in a split amount            | Fill what is left to assign                                                                                                             |

Focus after each action follows
[04, 1.2](../04-interaction-specs.md#12-focus).

### Touch

Not used on the narrow layout. On touch screens at desktop width a tap on a
cell edits it, as a click does.

### Accessibility

- The cell under the cursor has `tabindex="0"`; in edit mode focus moves to
  the input inside it, and returns to the cell on commit or Escape.
- Row selection is `aria-selected` on the row. The header checkbox is labelled
  "Select all".
- The cleared mark is a `checkbox` named "Cleared"; a reconciled one is
  `aria-disabled` with the name "Reconciled".
- The flash is visual only. The matching announcement comes from the
  [inline save confirmation](overlays.md#inline-save-confirmation), a polite
  live region: "Added Kroger, 86.42".
- A field error is linked with `aria-describedby` and announced when it
  appears.
- The key-hint strip is not a live region and is hidden from the tab order
  except for its two buttons.

### Mockups

- [desktop/transaction-entry.html#new-row](../mockups/desktop/transaction-entry.html#new-row)
- [desktop/transaction-entry.html#keyboard-entry](../mockups/desktop/transaction-entry.html#keyboard-entry)
- [desktop/transaction-entry.html#edit](../mockups/desktop/transaction-entry.html#edit)
- [desktop/transaction-entry.html#split](../mockups/desktop/transaction-entry.html#split)
- [desktop/transaction-entry.html#errors](../mockups/desktop/transaction-entry.html#errors)
- [desktop/account.html#cell-cursor](../mockups/desktop/account.html#cell-cursor)
- [desktop/reconcile.html#reconciling](../mockups/desktop/reconcile.html#reconciling)
- [desktop/schedules.html#new](../mockups/desktop/schedules.html#new) (in-place editor panel)

## Selection bar

Shows what is selected and the actions that apply to it. It appears when one
or more rows are selected and leaves when none are.

### Anatomy

1. **Bar.** 40px high, `--radius-md`, `--color-inverseBackground`,
   `--shadow-overlay`, padding 0 8px 0 12px. It floats over the bottom of the
   table, centred, 12px above the table's bottom edge.
2. **Count.** "3 selected", 13px semibold, `--color-inverseText`.
3. **Sum** (transactions only). The total of the selected amounts, tabular,
   `--color-inverseTextSecondary`.
4. **Separator.** 1px by 20px, `--color-inverseText` at 25%.
5. **Actions.** 24px ghost buttons with label and key cap, in
   `--color-inverseText`. Transactions, in this order: Date `E`, Payee `P`,
   Notes `N`, Category `C`, Cleared `L`, Duplicate `U`, Delete `D`, then a
   More menu holding the remaining existing actions with their existing
   shortcuts.
6. **Clear selection.** A 24px icon button at the trailing end, tooltip
   "Clear selection (Esc)".
7. **Bulk-edit popover.** A [popover](overlays.md#popover) anchored above the
   bar, holding one input of the matching type (date, autocomplete, text,
   amount) and a footer hint strip: "Enter apply to 3 · Esc cancel".

### Variants and sizes

| Where        | Actions                                    |
| ------------ | ------------------------------------------ |
| Transactions | As above                                   |
| Payees       | Delete, Favorite, Merge, Category learning |
| Rules        | Delete                                     |

### States

| State                               | What changes                            | Notes                                              |
| ----------------------------------- | --------------------------------------- | -------------------------------------------------- |
| Action hover                        | Fill `--color-inverseText` at 12%       |                                                    |
| Action pressed, or its popover open | Fill `--color-inverseText` at 18%       |                                                    |
| Action focus-visible                | 2px ring in `--color-inverseAccentText` | The ring colour that passes on the inverse surface |
| Action unavailable                  | Hidden, not disabled                    | For example Merge with one payee selected          |

### Keyboard and focus

| Key                                          | Result                                                                                                                                            |
| -------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| The action's letter, with focus in the table | Run the action, or open its bulk-edit popover with focus in the input                                                                             |
| Enter in the popover                         | Accept any pending choice, apply to all selected rows, close. The changed rows flash. Focus returns to the table cursor and the selection is kept |
| Escape in the popover                        | Close the list if one is open, then close the popover; nothing is applied                                                                         |
| Tab from the table                           | Moves to the bar, which is one tab stop; Left and Right move between its actions                                                                  |
| D                                            | Delete the selection at once; Undo toast ([04, 1.7](../04-interaction-specs.md#17-destructive-actions))                                           |
| Escape, with focus in the table              | Clear the selection                                                                                                                               |

### Touch

The narrow layout uses the selection mode described in
[Mobile list group and rows](#mobile-list-group-and-rows): a bottom action bar
in place of the tab bar.

### Accessibility

- `role="toolbar"` with the name "3 selected". The count is also announced
  through a polite live region when it changes.
- Each action's accessible name is its label; the key cap is exposed with
  `aria-keyshortcuts`.
- The bulk-edit popover is a non-modal `dialog` named after the action
  ("Set category for 3 transactions").
- Contrast pairs relied on: `inverseText`, `inverseTextSecondary` and
  `inverseAccentText` on `inverseBackground`.

### Mockups

- [desktop/account.html#cell-cursor](../mockups/desktop/account.html#cell-cursor)
- [desktop/payees.html#merge](../mockups/desktop/payees.html#merge)
- [desktop/rules.html](../mockups/desktop/rules.html)

## Budget grid

The budget table on desktop: categories down the side, one block of columns
per month. Its mobile counterpart is covered under
[Mobile list group and rows](#mobile-list-group-and-rows).

### Anatomy

1. **Category column.** 232px. The category name, 13px, truncating.
2. **Month block.** Three right-aligned columns per month: Budgeted, Spent,
   Balance. From the second month on, the block starts with a 1px
   `--color-border` inset line. This is the only vertical line in the system
   and it separates months, not cells.
3. **Totals header row.** Column labels per month, as a table header.
4. **Group row.** `--color-backgroundSunken`, semibold, with the group's
   totals in each column and a collapse chevron before the name.
5. **Category row.** 32px, horizontal divider only.
6. **Budgeted cell.** An editable cell. On row hover or under the cell cursor
   it shows a 16px menu chevron at its leading edge.
7. **Spent cell.** A link to the category's transactions for that month.
   `--color-text`; underlined on hover and focus.
8. **Balance cell.** Opens the Balance menu (transfer, cover, rollover).
9. **Income group.** Last, with a single Received column per month.
10. **To Budget summary card.** One [card](#card) per month above the grid:
    month name (14px semibold), the To Budget figure (28/34 semibold,
    tabular), a one-line note under it (12px), and on the right four lines
    (12px): Available funds, Overspent in the previous month, Budgeted, For
    next month. A menu button sits at the trailing edge.

### Variants and sizes

| Variant         | Difference                                                                                          |
| --------------- | --------------------------------------------------------------------------------------------------- |
| Envelope budget | As above                                                                                            |
| Tracking budget | The summary card and columns use that budget type's existing labels; layout and states are the same |
| 1 to 6 months   | The month block repeats; the category column keeps its width                                        |

Balance states:

| Balance     | Appearance                                                       |
| ----------- | ---------------------------------------------------------------- |
| Positive    | `--color-text`. Not coloured                                     |
| Zero        | `--color-numberNeutral`                                          |
| Negative    | `--color-numberNegative` with a minus sign and a 16px alert icon |
| Rolled over | A 12px arrow in `--color-textTertiary` after the figure          |

To Budget states:

| State                | Figure                               | Note under the figure          |
| -------------------- | ------------------------------------ | ------------------------------ |
| Money left to assign | `--color-numberPositive`             | A nudge to assign it           |
| Exactly zero         | `--color-text`                       | "Every dollar has a job"       |
| Overbudgeted         | `--color-numberNegative`, minus sign | The reason, and a Cover action |

### States

| State              | What changes                                                                                   | Notes                                                         |
| ------------------ | ---------------------------------------------------------------------------------------------- | ------------------------------------------------------------- |
| Row hover          | `--color-backgroundHover`; menu chevrons appear in Budgeted and Balance                        |                                                               |
| Cell cursor        | 2px `--color-focusRing` inset                                                                  | Visits every interactive cell: name, Budgeted, Spent, Balance |
| Editing            | Ring, `--color-background`, value selected                                                     |                                                               |
| Arithmetic preview | "= 175.00" in 12px `--color-textTertiary` at the leading edge of the cell while a sum is typed | The cell widens to the left if it needs room                  |
| Invalid            | As [Table row and cell states](#table-row-and-cell-states)                                     |                                                               |
| Flashed after save | Row fill `--color-successSubtle`, 600ms                                                        |                                                               |
| Hidden category    | Row text in `--color-textTertiary`                                                             | Shown only when hidden categories are shown                   |
| Group collapsed    | Chevron points right; category rows are not rendered                                           |                                                               |
| Adding a category  | A new row under the group with its name in edit mode                                           | Enter saves, Escape cancels                                   |
| Renaming           | The name cell in edit mode, text selected                                                      |                                                               |
| Empty (first run)  | An info [banner](overlays.md#banner) above the grid says what to do and which keys do it       | Dismissable; it does not return                               |

### Keyboard and focus

As [04, flow G](../04-interaction-specs.md#g-budget-amounts).

| Key                                             | On the cell cursor                                                                                                 | In edit mode                                                                                 |
| ----------------------------------------------- | ------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------- |
| Down, from the page with focus outside the grid | Enter the grid at the first Budgeted cell of the first month shown                                                 |                                                                                              |
| Up, Down                                        | Move within the column                                                                                             | Commit and move                                                                              |
| Left, Right                                     | Move one interactive cell; at the edge of the months shown, turn to the previous or next month                     | Caret                                                                                        |
| Digits, `=`, `-` on a Budgeted cell             | Start editing, replacing the value                                                                                 | Text                                                                                         |
| Enter, F2                                       | Budgeted: edit with the value selected. Name: rename. Spent: open the transactions. Balance: open the Balance menu | Commit and move down                                                                         |
| Shift+Enter                                     |                                                                                                                    | Commit and move up                                                                           |
| Tab, Shift+Tab                                  | Leave the grid                                                                                                     | Commit and move to the same category's Budgeted cell in the next month, then to the next row |
| Alt+Down                                        | Open the menu of the Budgeted or Balance cell                                                                      |                                                                                              |
| Space on a group row                            | Collapse or expand the group                                                                                       |                                                                                              |
| Escape                                          | Leave the grid; `Left`, `Right` and `0` act on the page again                                                      | Restore the value and return to the cell cursor                                              |

Menus and the transfer form follow [Menu](overlays.md#menu) and
[Popover](overlays.md#popover). After a transfer, focus returns to the Balance
cell it was started from.

### Touch

The narrow layout uses the mobile budget list. On touch screens at desktop
width a tap on Budgeted edits it and a tap on Balance opens its menu.

### Accessibility

- `role="grid"`. Month names are column group headers, so a cell is announced
  as "Groceries, December, Budgeted, 400.00".
- Group rows are `row`s with `aria-expanded` and `aria-level="1"`; category
  rows have `aria-level="2"`.
- A negative balance is announced with its sign ("minus 5.49, overspent").
  The rollover arrow has the name "Rolls over".
- The To Budget note is real text, so the state is never colour alone.
- Contrast pairs relied on: `numberNegative` on `background` and
  `backgroundHover`; `numberPositive` on `background`; `numberNeutral` on
  `background`.

### Mockups

- [desktop/budget.html#default](../mockups/desktop/budget.html#default)
- [desktop/budget.html#editing](../mockups/desktop/budget.html#editing)
- [desktop/budget.html#menus](../mockups/desktop/budget.html#menus)
- [desktop/budget.html#to-budget](../mockups/desktop/budget.html#to-budget)
- [desktop/budget.html#first-run](../mockups/desktop/budget.html#first-run)
- [desktop/budget.html#add-rename](../mockups/desktop/budget.html#add-rename)
- [mobile/budget.html#default](../mockups/mobile/budget.html#default)

## Stat and balance display

A label with a figure: account balance, cleared and uncleared totals, To
Budget, report headline numbers.

### Anatomy

1. **Label.** 12/16, `--color-textSecondary`, above the figure.
2. **Figure.** Tabular figures, semibold, right aligned when stats sit in a
   row at the end of a page header, left aligned in a card.
3. **Change line** (reports only). 12px, `--color-textSecondary`, with the
   direction as an arrow icon and a word.

### Variants and sizes

| Size    | Type           | Used for                                                |
| ------- | -------------- | ------------------------------------------------------- |
| Inline  | 16/24 semibold | Cleared, Uncleared, filtered totals                     |
| Title   | 22/28 semibold | Account balance in the page header                      |
| Display | 28/34 semibold | To Budget, mobile account balance, report card headline |
| Hero    | 40/44 semibold | Summary report card, mobile amount entry                |

Colour rule, applied everywhere a figure is shown:

| Value    | Colour                                                                                                                                                                                              |
| -------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Negative | `--color-numberNegative`, always with a minus sign                                                                                                                                                  |
| Zero     | `--color-numberNeutral` where zero means "nothing here" (empty budget cells, 0.00 placeholders); otherwise `--color-text`                                                                           |
| Positive | `--color-text`. `--color-numberPositive` only where the sign is the message: deposits in a transaction list (with a plus sign on mobile), To Budget with money left, a reconcile difference of 0.00 |

Only one figure per header is at Title or Display size.

### States

| State                                            | What changes                                                                     | Notes                                                 |
| ------------------------------------------------ | -------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Default                                          | As above                                                                         |                                                       |
| Privacy mode                                     | Digits replaced by the existing privacy pattern                                  | Announced as "hidden"                                 |
| Loading                                          | A [skeleton](overlays.md#loading-and-skeleton) bar the width of a typical figure | The label stays                                       |
| Interactive (a stat that opens a menu or report) | Underline on hover; 2px focus ring                                               | Only To Budget and report card titles are interactive |

### Keyboard and focus

Not focusable unless interactive. An interactive stat is a button or link:
Enter or Space activates it.

### Touch

An interactive stat has a 44px high target on the narrow layout (the whole To
Budget card is the target).

### Accessibility

- Label and figure are read together ("Balance, 3,482.16").
- Sign is in the text. Colour only reinforces it.
- Figures that update while the user works (reconcile difference, split
  remainder) are polite live regions.

### Mockups

- [desktop/account.html#default](../mockups/desktop/account.html#default)
- [desktop/reconcile.html#reconciling](../mockups/desktop/reconcile.html#reconciling)
- [desktop/budget.html#to-budget](../mockups/desktop/budget.html#to-budget)
- [mobile/account.html#transactions](../mockups/mobile/account.html#transactions)

## Card

A flat surface that groups related content: a settings section, a report
widget, a budget summary. Do not nest cards, and do not use a card to wrap a
table (the table has its own container).

### Anatomy

1. **Surface.** `--color-background`, 1px `--color-border`, `--radius-md`.
   No shadow at rest.
2. **Padding.** 16px, or 0 when the card holds setting rows.
3. **Title** (optional). 16/24 semibold. In a report card the title is 14/20
   semibold and is a link to the full report, followed by the date range in
   12px `--color-textSecondary`.
4. **Setting row** (settings cards). Title 14px medium and a one-line
   description 13px `--color-textSecondary` on the left, the control on the
   right; padding 12px 16px; 1px `--color-border` divider between rows.

### Variants and sizes

| Variant           | Use                                                                                                                    |
| ----------------- | ---------------------------------------------------------------------------------------------------------------------- |
| Plain             | Summary cards, report widgets                                                                                          |
| With setting rows | Settings sections                                                                                                      |
| Radio card        | A selectable card in a radio group (budget type, theme tile). Selected: 2px `--color-accentBorder` outline and a check |

### States

| State                                         | What changes                                                           | Notes                                                    |
| --------------------------------------------- | ---------------------------------------------------------------------- | -------------------------------------------------------- |
| Default                                       | As above                                                               |                                                          |
| Title link hover                              | Title in `--color-accentText`, underlined                              |                                                          |
| Focus-visible (interactive card or its title) | 2px `--color-focusRing`, 2px offset                                    |                                                          |
| Selected (radio card)                         | 2px `--color-accentBorder`                                             |                                                          |
| Dashboard edit mode                           | Drag handle, remove button and resize corner appear                    | Arrow keys move the focused card; Shift+arrows resize it |
| Loading                                       | [Skeleton](overlays.md#loading-and-skeleton) in the card's final shape |                                                          |
| Empty                                         | [Empty state](overlays.md#empty-state) inside the card                 |                                                          |

### Keyboard and focus

A plain card is not a tab stop; its controls are. Radio cards form one tab
stop: arrows move between them and Space selects.

### Touch

On the narrow layout cards become [mobile list groups](#mobile-list-group-and-rows)
with 12px radius, or full-width report cards with the whole card as the tap
target.

### Accessibility

- A card with a title is a `region` named by that title only when it helps
  navigation (report widgets, settings sections). Otherwise it has no role.
- Radio cards are `radio` inside a `radiogroup`.

### Mockups

- [desktop/settings.html#default](../mockups/desktop/settings.html#default)
- [desktop/settings.html#budget-type](../mockups/desktop/settings.html#budget-type)
- [desktop/reports.html#default](../mockups/desktop/reports.html#default)
- [desktop/reports.html#states](../mockups/desktop/reports.html#states)

## Mobile list group and rows

The narrow-layout counterpart of tables: grouped lists of rows for accounts,
transactions, budget categories, schedules, rules, payees and settings.

### Anatomy

1. **Group.** `--color-background`, 1px `--color-border`, `--radius-lg`,
   16px side margin (12px for transaction and budget lists, which need the
   width), 16px between groups.
2. **Group label.** 13px medium, `--color-textSecondary`, above the group,
   aligned with the row text. It may carry a right-aligned total.
3. **Date section header** (transactions). The same style as a group label:
   "Today", "Yesterday", then "Tue, Dec 22". It stays pinned under the top bar
   while its rows are in view.
4. **Row.** At least 52px (`--row-list-touch`) high, 16px side padding, 12px
   gap, 1px `--color-border` divider except after the last row. Title 16/22.
   Optional second line 13/18 in `--color-textSecondary`.
5. **Leading icon** (optional). 20px icon in a 32px rounded square,
   `--color-backgroundActive`.
6. **Value.** Right aligned, 16px, `--color-textSecondary`, tabular when it is
   a number.
7. **Chevron.** 20px, `--color-textTertiary`, on rows that push a screen or
   open a step. Rows that toggle or act in place have no chevron.
8. **Transaction row.** 60px (`--row-transaction-touch`). Line 1: payee, 16px.
   Line 2: a 14px cleared state (ring, check or padlock), then category and
   notes, 13px secondary. Trailing: amount, 16px medium, tabular. Expenses in
   `--color-text` with a minus sign; deposits in `--color-numberPositive` with
   a plus sign.
9. **Budget row.** 52px. Name (16px, truncating) and three right-aligned 14px
   columns (Budgeted 78px, Spent 72px, Balance 72px), each its own 44px high
   target. Budgeted looks editable: `--color-backgroundHover` fill, 1px
   `--color-border`, `--radius-sm`, 32px high inside the target.
10. **Swipe actions.** Revealed behind the row from the trailing edge. Each is
    76px wide and the full row height, with a 20px icon over a 12px medium
    label in `--color-accentContrast`. Delete uses `--color-error`; other
    actions use `--color-accent`.
11. **Selection check.** In selection mode a 24px circle inside a 44px target
    at the leading edge. Selected: `--color-accent` fill with a check.

### Variants and sizes

| Row                                             | Height       | Trailing                                             |
| ----------------------------------------------- | ------------ | ---------------------------------------------------- |
| Navigation row                                  | 52           | Value and chevron                                    |
| Setting row with a switch                       | 52           | Switch                                               |
| Form field row (in editors and the entry sheet) | 52           | Label column 84px, value, chevron                    |
| Transaction row                                 | 60           | Amount                                               |
| Schedule and rule rows                          | 60 or taller | Amount or stage pill; long rules wrap to two lines   |
| Budget row                                      | 52           | Three columns                                        |
| Budget group header                             | 44           | Totals; collapses on tap                             |
| Quiet action row ("Add account")                | 52           | None; label in `--color-accentText` with a plus icon |
| Destructive row ("Delete transaction")          | 52           | Centred label and icon in `--color-errorText`        |

### States

| State                                                             | What changes                                                                          | Notes                                |
| ----------------------------------------------------------------- | ------------------------------------------------------------------------------------- | ------------------------------------ |
| Default                                                           | As above                                                                              |                                      |
| Pressed                                                           | Row fill `--color-backgroundActive` while the finger is down                          | Appears within 80ms                  |
| Active or current (the row a sheet is editing; the chosen option) | Row fill `--color-accentSubtle`; a check in `--color-accentText` for a chosen option  |                                      |
| Selected (selection mode)                                         | Leading check filled; row fill `--color-backgroundSelected`                           |                                      |
| Flashed after save                                                | Row fill `--color-successSubtle`, 600ms                                               |                                      |
| Focus (field row being edited in place, hardware keyboard focus)  | 2px `--color-focusRing` inset, `--radius-sm`                                          |                                      |
| Invalid                                                           | 2px `--color-errorText` inset; the value shows the instruction in `--color-errorText` | With an error banner above the group |
| Dimmed (reconciled row in reconcile mode)                         | Text in `--color-textTertiary`; its toggle does nothing                               |                                      |
| Disabled                                                          | Text in `--color-textDisabled`, with the reason as the second line                    |                                      |
| Loading                                                           | [Skeleton](overlays.md#loading-and-skeleton) rows                                     |                                      |
| Empty                                                             | [Empty state](overlays.md#empty-state) in place of the groups                         |                                      |

### Keyboard and focus

With a hardware keyboard: Tab moves row to row (each target in a budget row
is its own stop), Enter or Space activates, and the 2px ring shows. Amount
targets accept typing directly
([04, 3.1](../04-interaction-specs.md#31-rules-that-hold-on-every-mobile-screen)).

### Touch

| Gesture                               | Result                                                                                                                 | Tap alternative                                       |
| ------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Tap a row                             | Open it, or act in place                                                                                               |                                                       |
| Tap a budget column                   | Budgeted: edit on the keypad. Spent: the category's transactions. Balance: the balance sheet. Name: the category sheet |                                                       |
| Swipe left on a row                   | Reveal its actions; a tap on one runs it (as today)                                                                    | The same actions are in the row's own screen or sheet |
| Long-press a row                      | Enter selection mode with that row selected; taps then add or remove rows                                              | "Select" in the screen's menu sheet                   |
| Press and drag (accounts, categories) | Reorder                                                                                                                | "Move up" and "Move down" in the row's sheet          |
| Pull down on a list                   | Sync                                                                                                                   | The sync button in the top bar                        |

- Every target is at least 44 by 44. Adjacent swipe actions and budget
  columns touch, so each is at least 72px wide.
- Destructive swipe actions act at once and show an Undo
  [toast](overlays.md#toast-and-notification) above the tab bar.
- In selection mode the top bar shows the count with Cancel on the left, and
  a bottom action bar replaces the tab bar in the same position.
- Lists scroll under the tab bar; the last group has bottom padding equal to
  the tab bar height plus the safe-area inset, so nothing is hidden behind it.

### Accessibility

- A group is a `list` with its label as the name; rows are `listitem`s that
  contain a `button` or `link`. Budget rows are rows of a `grid`.
- Swipe actions are exposed as custom accessibility actions on the row
  (VoiceOver rotor, TalkBack menu).
- Selection mode announces "Selection mode, 1 selected" and each change of
  count.
- The pinned date header is a heading.

### Mockups

- [mobile/account.html#accounts](../mockups/mobile/account.html#accounts)
- [mobile/account.html#transactions](../mockups/mobile/account.html#transactions)
- [mobile/account.html#swipe](../mockups/mobile/account.html#swipe)
- [mobile/account.html#select](../mockups/mobile/account.html#select)
- [mobile/budget.html#default](../mockups/mobile/budget.html#default)
- [mobile/schedules.html#default](../mockups/mobile/schedules.html#default)
- [mobile/rules.html#default](../mockups/mobile/rules.html#default)
- [mobile/payees.html#swipe](../mockups/mobile/payees.html#swipe)
- [mobile/settings.html#index](../mockups/mobile/settings.html#index)

## Chart frame

The furniture around every chart: title, range, legend, plot, tooltip and the
table that carries the same data. Colours and their order are defined in
[foundations, 2.3 and 2.5](../01-foundations.md#23-themes).

### Anatomy

1. **Title and date range.** As a [card](#card) title.
2. **Headline figure** (optional). A [stat](#stat-and-balance-display) at
   Display size with a change line.
3. **Legend.** Shown for two or more series. 12px `--color-textSecondary`
   labels, each with a 10px square (or a 12 by 2px line for line series) in
   the series colour, 16px between entries. Up to four series are also
   labelled directly at the end of their line or bar.
4. **Plot.** Lines 2px with round joins. Bars with 4px rounded data ends,
   anchored to the baseline. A 2px gap in the surface colour between stacked
   segments and adjacent bars. Markers at least 8px with a 2px surface ring.
5. **Grid and axes.** Grid lines 1px `--color-chartGrid`; the baseline 1px
   `--color-borderStrong`. Axis text 11px `--color-textSecondary`, tabular.
6. **Tooltip.** A [popover](overlays.md#popover) surface, 12px text: the
   period in semibold, then one line per series with its swatch, name and
   right-aligned value in `--color-text`, and a total line above a 1px
   divider where it applies.
7. **Table view.** The same data as a read-only [data table](#data-table)
   under the chart on a full report, or behind a "Table" option on a card.

Rules:

- One y-axis. Two measures of different scale get two charts.
- Text is always in text tokens. A series colour is only ever a mark.
- Series colours follow the entity, in the fixed order `chart1` to `chart7`;
  anything beyond seven folds into "Other" (`chartOther`).
- Income and spending use `chartPositive` and `chartNegative` and nothing
  else does.

### Variants and sizes

| Form            | Used for                                                                |
| --------------- | ----------------------------------------------------------------------- |
| Line or area    | Net worth, spending over a month                                        |
| Bars per period | Cash flow (income and expenses side by side, with a net figure in text) |
| Stacked bars    | Spending by category group                                              |
| Donut           | Share of a whole, at most seven segments plus Other                     |
| Stat only       | A single headline number; no plot                                       |

### States

| State                      | What changes                                                                                                                                           | Notes      |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------- |
| Hover or focus on a period | Line and area: a 1px `--color-borderControl` crosshair and a ringed point. Bars: a `--color-backgroundHover` band behind the period. The tooltip shows |            |
| Loading, first load        | A still placeholder in the plot's final shape                                                                                                          | No shimmer |
| Refreshing                 | The previous chart stays until the new one is ready                                                                                                    |            |
| Empty range                | [Empty state](overlays.md#empty-state): "No transactions in this range" and a Change range action                                                      |            |

### Keyboard and focus

| Key         | Result                                                         |
| ----------- | -------------------------------------------------------------- |
| Tab         | The plot is one tab stop, after the report's controls          |
| Left, Right | Move between periods; the tooltip follows                      |
| Up, Down    | Move between series within the period, where there are several |
| Escape      | Hide the tooltip                                               |

### Touch

- Touch and drag across the plot moves the marker. The tooltip is pinned
  above the plot so the finger does not cover it.
- Range presets are a horizontally scrolling row of chips, each 44px high.
- The data list under the chart gives every value without a gesture.

### Accessibility

- The plot is an `img` with a name that states the chart's conclusion ("Net
  worth, last 12 months, up 4,210.00"), and the table view carries the data.
- Identity is never colour alone: legend, direct labels and tooltip names.
- Marks are at least 3:1 on their surface in every theme
  ([foundations, 2.5](../01-foundations.md#25-usage-rules)).

### Mockups

- [desktop/reports.html#default](../mockups/desktop/reports.html#default)
- [desktop/reports.html#report](../mockups/desktop/reports.html#report)
- [desktop/reports.html#custom](../mockups/desktop/reports.html#custom)
- [desktop/reports.html#states](../mockups/desktop/reports.html#states)
- [mobile/reports.html](../mockups/mobile/reports.html)

## Pills in rows

How status pills are used inside table and list rows. The pill itself is
specified in [actions.md](actions.md).

### Anatomy

1. **Pill.** 20px high, 12px medium text, 8px side padding, pill radius, a
   subtle status fill with its matching text token.
2. **Placement.** In the cell or line the status belongs to: the Status
   column for schedules, the Category cell for "Categorize", before the stage
   column for rules, the second line of a mobile row.

### Variants and sizes

| Pill                         | Tokens                               | Where                                                                                                                   |
| ---------------------------- | ------------------------------------ | ----------------------------------------------------------------------------------------------------------------------- |
| Categorize                   | `warningSubtle` / `warningText`      | Category cell of a transaction with no category. It is the cell's value, so Enter on the cell cursor edits the category |
| Upcoming                     | `accentSubtle` / `accentSubtleText`  | Scheduled preview rows; schedule status                                                                                 |
| Due                          | `warningSubtle` / `warningText`      | Schedule status                                                                                                         |
| Missed                       | `errorSubtle` / `errorText`          | Schedule status                                                                                                         |
| Paid                         | `successSubtle` / `successText`      | Schedule status                                                                                                         |
| Completed                    | `backgroundActive` / `textSecondary` | Schedule status                                                                                                         |
| Pre, Default, Post           | `backgroundActive` / `textSecondary` | Rule stage                                                                                                              |
| Count ("2 associated rules") | `backgroundActive` / `textSecondary` | Payees; this one is a button                                                                                            |

### States

| State                           | What changes                                                  | Notes                                          |
| ------------------------------- | ------------------------------------------------------------- | ---------------------------------------------- |
| Default                         | As above                                                      |                                                |
| In a selected row               | Unchanged                                                     | The pairs pass on `backgroundSelected`         |
| Interactive pill, hover         | Fill one step stronger (`backgroundActive` to `borderStrong`) | Only the count pill and "Categorize" on mobile |
| Interactive pill, focus-visible | 2px `--color-focusRing`, 2px offset                           |                                                |

### Keyboard and focus

A status pill is not a tab stop. An interactive pill is a button: Enter or
Space activates it, and Escape closes what it opened and returns focus to it.

### Touch

A pill is never the tap target by itself on the narrow layout: the row or the
cell around it is, at 44px or more.

### Accessibility

- Status is always a word, never colour alone.
- The pill's text is part of the cell's accessible name ("Category,
  Categorize").

### Mockups

- [desktop/account.html#default](../mockups/desktop/account.html#default)
- [desktop/schedules.html#default](../mockups/desktop/schedules.html#default)
- [desktop/payees.html#rules-popover](../mockups/desktop/payees.html#rules-popover)
- [mobile/schedules.html#default](../mockups/mobile/schedules.html#default)
