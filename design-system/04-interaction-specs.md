# Interaction specs for data entry

Speed of data entry is the first priority of this design system. This document
defines what every key and gesture does in the main entry flows, where focus
goes afterwards, and how many inputs each flow costs today and in the refresh.

- Part 1 is the contract: rules that hold in every component.
- Part 2 walks through each flow on desktop.
- Part 3 does the same for mobile.
- Part 4 is the comparison table.

Component-level details (anatomy, states) are in [`components/`](components/README.md).
The mockups that show these flows are in [`mockups/`](mockups/index.html).

## How inputs are counted

- **Keys** are presses of keys that are not text: Tab, Enter, Escape, arrows
  and shortcuts. A chord such as Ctrl+Enter is one key.
- **Characters** are the text itself (payee letters, amount digits). They are
  listed separately because they are the same in both designs.
- **Clicks** and **taps** are pointer inputs. On mobile, keypad digits are
  characters, not taps.
- "Today" was **measured in the running app**: Actual 26.12.0 built from this
  branch, demo budget, headless Chromium driven by Playwright; mobile at
  390×844 with touch and an iPhone user agent. Saves were confirmed against
  the app's data, not only the screen. Where a number could not be measured
  it is marked **(source)**, meaning it was read from the code. The demo
  budget has no payee rules, so every case that depends on a rule filling the
  category is (source).
- "Refresh" counts are by design; there is no build to measure.

## Part 1. The contract

### 1.1 Keys

| Key                      | Rule                                                                                                                                                                                                                                                                                                                                                                                                                |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Tab**                  | Commits the field and moves to the next one. Focus is never trapped in a field, a list or a popover. In a table it moves cell to cell in reading order and continues into the next row while a cell is being edited. A table is one tab stop: on the cell cursor (not editing), Tab leaves the table. One exception: an amount that cannot be read stays open (see 1.5).                                            |
| **Shift+Tab**            | The same, backwards.                                                                                                                                                                                                                                                                                                                                                                                                |
| **Enter**                | Finishes what you are doing in one press. If a choice is pending (text typed into an autocomplete, or a date changed), Enter accepts it **and** commits. Then: in an existing table row focus moves down the same column, still editing. In the new-transaction row and in forms, a pending choice moves focus to the next field; with nothing pending, Enter saves. A new row with nothing entered is never saved. |
| **Shift+Enter**          | In a table: commit and move up.                                                                                                                                                                                                                                                                                                                                                                                     |
| **Ctrl/Cmd+Enter**       | Save and close, from anywhere inside an editor (new row, schedule, rule, reconcile).                                                                                                                                                                                                                                                                                                                                |
| **Escape**               | Steps back exactly one level each press: 1. close the open list or popover, 2. restore the field to its value before editing and leave edit mode, 3. close the editor or leave the grid. It never skips a level and never discards silently: closing an editor that had edits shows a "Restore" toast, and Ctrl/Cmd+Z restores it too.                                                                              |
| **Arrows**               | In an open list: move the highlight (the list wraps). In a text field with no list: move the caret. On the cell cursor: move the cursor (`J` and `K` stay as aliases for Down and Up, as today). In a date field: step the date (see 1.4).                                                                                                                                                                          |
| **Space**                | Toggles the control under focus (checkbox, toggle, cleared mark, row selection). Never commits or moves.                                                                                                                                                                                                                                                                                                            |
| **F2**                   | Edits the cell under the cell cursor (same as Enter).                                                                                                                                                                                                                                                                                                                                                               |
| **Alt+Down**             | Opens the menu or calendar that belongs to the focused cell or field.                                                                                                                                                                                                                                                                                                                                               |
| **Shift+F10 / Menu key** | Opens the row menu for the row under the cursor.                                                                                                                                                                                                                                                                                                                                                                    |
| **Ctrl/Cmd+Z**           | Undo. Works while a field has focus as long as that field has no edits of its own; if it has, the field's own undo runs first. Today undo is ignored whenever any input has focus.                                                                                                                                                                                                                                  |

### 1.2 Focus

Focus is always visible as the same 2px ring ([foundations](01-foundations.md)),
and after any action it lands where the next action is most likely.

Two terms: the **cell cursor** is the ring on one cell of a table whose cells
are edited one by one (transactions, budget). The **row cursor** is the ring
around a whole row in a list where the row is the unit (schedules, rules,
payees). Both move with the arrow keys and both are the table's single tab
stop.

| After                             | Focus goes to                                                                                                                   |
| --------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| Adding a transaction with Enter   | Date of a fresh new row, with the same date, text selected, calendar closed so the row just added stays visible                 |
| Adding with Ctrl/Cmd+Enter        | The saved row (cell cursor on its Date)                                                                                         |
| Cancelling the new row            | Where the cell cursor was before, otherwise the first row                                                                       |
| Enter in a table cell             | The same column one row down, in edit mode. On the last row, the same cell in cursor mode                                       |
| Tab in the last cell of a row     | The first editable cell of the next row                                                                                         |
| Escape while editing a cell       | The same cell, in cursor mode                                                                                                   |
| Deleting rows                     | The row that took their place, same column. If it was the last row, the new last row                                            |
| Undo                              | The restored or reverted row, same column                                                                                       |
| Closing a menu, popover or dialog | The control that opened it                                                                                                      |
| Bulk edit from the selection bar  | Back to the table cursor; the selection is kept so another bulk action can follow                                               |
| Saving a schedule or rule         | The saved row in the list                                                                                                       |
| A validation error                | The first field that needs attention; the editor stays open and nothing typed is lost                                           |
| Opening a page                    | Nothing is focused by force. The first Tab reaches the page's primary action; the main table is the next stop after the toolbar |

### 1.3 Autocomplete (payee, category, account)

1. The list opens on focus, as today.
2. As soon as one character is typed, the best match is highlighted and
   completed inline in the field.
3. **Tab or Enter accepts the highlighted match with one press** and moves on
   (see Enter above). Today Enter accepts and stays, and a second Enter is
   needed to move. This holds in every place the autocomplete is used; today
   Tab accepts in the transaction table but not in the schedule form.
4. "Create payee" is the last item. It is highlighted only when nothing
   matches, so the same key that accepts a match creates the payee. Today it is
   drawn first while the first match is highlighted.
5. If nothing was typed, the value is kept. Tab moves on; Enter does what
   Enter does with nothing pending (1.1).
6. A category or account with no match never traps focus: Tab and Enter keep
   the previous value and move on, and the cell carries a "No match" mark
   until it is corrected or the row is saved.
7. Escape closes the list and restores the previous value. A second Escape
   follows the ladder in 1.1.
8. Each payee row shows the category its rule will fill. Each category row
   shows its balance.
9. A value filled by a rule is marked with the rule icon and arrives
   selected, so Tab keeps it and typing replaces it.

### 1.4 Date field

- Text selected on focus, as today. Typing a date works as today.
- The calendar opens on a click, on a stepping key, or on Alt+Down. It does
  not open just because focus arrived. Today it opens on focus, which covers
  the rows under a new row (including the transaction just added) and costs
  an extra Enter to dismiss.
- While the whole date is selected (the state on focus and after every step):
  **T** sets today, **+** and **−** step one day. Once a digit is typed, the
  keys are plain text again, so date formats that use "-" are unaffected.
- Arrows: Left/Right one day, Up/Down one week (as today).
- **Tab or Enter accepts and moves on in one press.**

### 1.5 Amount field

- Right aligned, tabular figures, text selected on focus.
- Only digits, separators and operators can be typed.
- Arithmetic (`+ - * /`) as today. The result is previewed before it is
  committed: beside the value when the cell is wide enough, otherwise just
  under it. A trailing operator is ignored.
- A leading `-` in Payment moves the amount to Deposit, as today.
- An entry that still cannot be read keeps the field open with a message, and
  Tab and Enter stay until it is fixed; Escape restores the old value. This
  is the one case where Tab does not move.
- In a split line, **=** fills what is left to assign.
- Mobile: in-app keypad, digits fill from the cents (see part 3).

### 1.6 Defaults

| Field                  | Default                                                                                                                   |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| Date (new transaction) | The date of the last transaction entered in this session, otherwise today (as today)                                      |
| Account                | The account being viewed, otherwise the last account used in this session (as today). If neither exists it must be chosen |
| Category               | Filled by the payee's rule when one exists (as today, source), marked with the rule icon                                  |
| Cleared                | Off                                                                                                                       |
| Type (mobile)          | Expense                                                                                                                   |
| Reconcile balance      | The current cleared balance (as today)                                                                                    |
| New rule               | `payee is …` → `set category to …` (as today), with focus in the payee value (today focus is on the dialog)               |
| New schedule           | Repeats every month on today's date (as today)                                                                            |

### 1.7 Destructive actions

Deleting acts immediately and shows an Undo toast for 10 seconds; Ctrl/Cmd+Z
does the same. A confirmation is kept only where undo cannot fully restore
the situation or where the consequence is not visible on screen:

- editing or deleting a **reconciled** transaction (one confirmation),
- **merging** payees,
- deleting a **category that is in use** (it needs a transfer target),
- **closing** an account (its existing form).

The actions in Advanced settings (reset cache, repair, reset sync) run on a
click today and still do; see the suggestions in the
[decisions log](05-decisions-log.md).

Kept confirmations are popovers anchored to the thing being changed (small
sheets on mobile). Escape always cancels. Enter activates the focused button:
focus starts on the confirming button when the user asked for exactly this
(edit or delete one reconciled row, merge the selected payees), and on Cancel
or the required input when the consequence is wider (a bulk action that
includes reconciled rows, a category in use).

### 1.8 Shortcuts added

All existing shortcuts keep their meaning. These are additions:

| Shortcut                     | Where                               | Does                                                                                          |
| ---------------------------- | ----------------------------------- | --------------------------------------------------------------------------------------------- |
| Arrows on any cell, Enter/F2 | Transaction table                   | Move the cell cursor; edit the cell. Today arrows work only on the checkbox and cleared cells |
| Shift+Up/Down                | Tables and lists                    | Extend the selection                                                                          |
| T, +, −                      | Date field                          | Today; step a day                                                                             |
| =                            | Split amount                        | Fill what is left                                                                             |
| Space                        | Cleared cell of the new row         | Toggle (today it toggles only on existing rows)                                               |
| Down                         | Budget page, focus outside the grid | Enter the grid at the first Budgeted cell                                                     |
| Digits, =, −                 | Budget grid cell cursor             | Start editing, replacing the value                                                            |
| Up/Down while editing        | Budget grid                         | Commit and move                                                                               |
| N                            | Schedules, Rules                    | New schedule; new rule                                                                        |
| Alt+Enter, Alt+Backspace     | Rule editor                         | Add a line below; remove the current line                                                     |
| Ctrl/Cmd+Enter               | Schedule, rule, reconcile           | Save; lock when balanced                                                                      |
| Alt+Down, Shift+F10          | Tables                              | Open the cell menu; open the row menu                                                         |
| Left/Right                   | A focused chart                     | Step through periods and show the same tooltip as hover                                       |
| Arrows, Shift+arrows         | Dashboard card in edit mode         | Move the card; resize it                                                                      |

Single-letter shortcuts are active only when no text field has focus, as
today. See the [decisions log](05-decisions-log.md) for the WCAG 2.1.4 note.

## Part 2. Desktop flows

Mockups: [`desktop/transaction-entry.html`](mockups/desktop/transaction-entry.html),
[`desktop/account.html`](mockups/desktop/account.html),
[`desktop/budget.html`](mockups/desktop/budget.html),
[`desktop/reconcile.html`](mockups/desktop/reconcile.html),
[`desktop/schedules.html`](mockups/desktop/schedules.html),
[`desktop/rules.html`](mockups/desktop/rules.html),
[`desktop/payees.html`](mockups/desktop/payees.html).

### A. Add a transaction

Example as measured: payee Kroger, category Food, 12.34, today, inside an
account.

| Step         | Today (measured)                    | Refresh                             |
| ------------ | ----------------------------------- | ----------------------------------- |
| Open the row | `T`                                 | `T`                                 |
| Date         | (today, selected) `Tab`             | (today, selected) `Tab`             |
| Payee        | `k` `r`, `Tab`                      | `k` `r`, `Tab`                      |
| Notes        | `Tab`                               | `Tab`                               |
| Category     | `f` `o` `o`, `Tab`                  | `f` `o` `o`, `Tab`                  |
| Payment      | `1` `2` `.` `3` `4`                 | `1` `2` `.` `3` `4`                 |
| Save         | `Enter`                             | `Enter`                             |
| **Total**    | **6 keys, 10 characters, 0 clicks** | **6 keys, 10 characters, 0 clicks** |

When the payee has a rule, the three category letters drop out in both
designs (source).

The fastest path is already good and is kept exactly. The refresh improves
every path around it:

| Variation                                  | Today (measured)                                                                                        | Refresh                                                                                      |
| ------------------------------------------ | ------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| Accept the payee with Enter instead of Tab | Enter accepts and stays in Payee. A second Enter **saves the transaction as it stands**, with no amount | Enter accepts and moves to Notes, like Tab                                                   |
| Press Enter on an untouched row            | First Enter closes the calendar, the second **saves an empty 0.00 transaction**                         | Nothing is saved until something is entered                                                  |
| Tab all the way, never pressing Enter      | From Payment: Deposit, Cleared, Cancel, Add, then Enter. **5 keys**. Tab stops on Add                   | From Payment: Deposit, Cleared, then Tab saves. **3 keys**                                   |
| Mark it cleared while adding               | Mouse only: Space does nothing on the new row's cleared cell                                            | `Space` on the cleared cell                                                                  |
| Date is not today                          | Type it, or arrows                                                                                      | The same, plus `T`, `+`, `−`                                                                 |
| The payee is new                           | Type the name, `Tab`. The payee is created                                                              | The same. "Create payee" is visibly the highlighted item                                     |
| See the transaction just added             | The calendar reopens over the top rows and hides it                                                     | The calendar stays closed; the row is tinted and the strip says "Added Kroger, 12.34 · Undo" |
| Amount typed wrong                         | The old value returns silently                                                                          | The field stays open and says what is wrong                                                  |
| Wrong transaction added                    | Undo is ignored while a field has focus (source: the handler returns early). Leave the row first        | `Ctrl+Z` at once                                                                             |
| Cancel from Payment                        | Escape restores the amount but never closes the row; Tab to Cancel or use the mouse                     | Escape, Escape                                                                               |
| Cancel from Notes                          | One Escape closes the row and discards everything typed, without a word                                 | Escape restores Notes, the next closes the row, and a toast offers "Restore draft"           |

### B. Add several transactions in a row

After Enter the next row is open with the same date and focus in Date, in both
designs. Measured today: three transactions in 47 keystrokes including the
opening `T`.

|                                          | Today (measured)                                                 | Refresh                                                                                 |
| ---------------------------------------- | ---------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| Keys per further transaction             | 5 (`Tab`, payee, `Tab`, `Tab`, category, `Tab`, amount, `Enter`) | 5                                                                                       |
| Confirmation that the last one was saved | The row appears in the list, under the reopened calendar         | The row is tinted for a moment; the strip under the new row confirms it and offers Undo |
| Finish                                   | `Esc` twice (calendar, then row)                                 | `Esc` once, or `Ctrl+Enter` on the last one                                             |

### C. Edit transactions in place

Example: set the category of three rows, one after another.

| Step                          | Today (measured)                                                | Refresh                                                   |
| ----------------------------- | --------------------------------------------------------------- | --------------------------------------------------------- |
| Reach the first Category cell | 1 click. By keyboard the table is 43 Tab presses from page load | 1 click, or Tab to the table, arrows to the cell, `Enter` |
| First row                     | `r` `e` `s` `t`, `Enter` (accepts, stays), `Enter` (moves down) | `r` `e` `s` `t`, `Enter`                                  |
| Second row                    | `g` `r` `o`, `Enter`, `Enter`                                   | `g` `r` `o`, `Enter`                                      |
| Third row                     | `f` `u`, `Enter`, `Enter`                                       | `f` `u`, `Enter`                                          |
| **Total**                     | **1 click, 6 keys, 9 characters**                               | **1 click, 3 keys, 9 characters**                         |

One Enter per row instead of two. The saving grows with the number of rows.

Other edits:

- An amount is unchanged: 1 click, digits, `Enter` (moves down), today and in
  the refresh.
- **Tab** commits and moves right; from the last cell it moves to the next row
  (as today).
- **Escape** restores the cell and returns to the cell cursor. Today Escape
  restores the text but never leaves edit mode in an existing row, so the
  only ways out are to click away or to Tab to a cell that is not an input.

### D. Split a transaction

Example as measured: a 50.00 payment split into 30.00 and 20.00 while adding.
Today this took 30 keystrokes and no clicks.

| Step                                 | Today (measured)                              | Refresh                                                                       |
| ------------------------------------ | --------------------------------------------- | ----------------------------------------------------------------------------- |
| Category: choose "Split transaction" | `Down`, `Enter` (it is the first item)        | `Up`, `Enter` (it is the last item and the list wraps), or type `sp`, `Enter` |
| Parent amount                        | focus jumps to Payment; `5` `0`               | the same                                                                      |
| Reach the first line's category      | `Tab` five times                              | `Tab` (straight to the first line's first empty cell)                         |
| First line                           | category, `Tab`, `3` `0`, `Enter`             | the same                                                                      |
| Second line's category               | `Shift+Tab`, type                             | focus is already there; type                                                  |
| Second line's amount                 | `Tab`, `2` `0` (the remainder is not offered) | `Tab`, **`=`**                                                                |
| Save                                 | `Enter`                                       | `Enter`                                                                       |
| Remove a line, Distribute            | mouse                                         | `Tab` to the button, `Enter`                                                  |
| **Keys saved**                       |                                               | 5 fewer Tabs, and the remainder is never typed or worked out                  |

What is left to assign is shown in the strip under the row and as the
placeholder of the next empty amount.

### E. Delete and undo

| Step                    | Today (measured)                                         | Refresh                                  |
| ----------------------- | -------------------------------------------------------- | ---------------------------------------- |
| Select a row            | 1 click on its checkbox                                  | 1 click, or `Space` on the cell cursor   |
| Delete                  | `D`, then `Enter` on a "Confirm Delete" dialog           | `D`                                      |
| Reconciled row          | An extra "Reconciled Transaction" confirmation           | One confirmation (anchored popover)      |
| Change of mind          | No toast. `Ctrl+Z` works once focus is outside any field | Toast with Undo for 10 seconds; `Ctrl+Z` |
| **Total, ordinary row** | **1 click, 2 keys**                                      | **1 click, 1 key**                       |

### F. Bulk edit

Example: set the category of five selected transactions.

| Step             | Today (measured)         | Refresh                                                                    |
| ---------------- | ------------------------ | -------------------------------------------------------------------------- |
| Open the editor  | `C` opens a modal dialog | `C` opens a popover anchored to the selection bar; the table stays visible |
| Choose           | type, `Enter`            | type, `Enter`                                                              |
| Next bulk action | Selection is kept        | Selection is kept and focus returns to the table                           |

The same holds for `E` (date), `A` (account), `P` (payee), `N` (notes) and
`M` (amount).

### G. Budget amounts

Example: budget five categories in a row.

| Step                 | Today (measured)                                                                                            | Refresh                                    |
| -------------------- | ----------------------------------------------------------------------------------------------------------- | ------------------------------------------ |
| Reach the first cell | 1 click. There is no keyboard way in: 82 Tab presses went round the page without landing on a Budgeted cell | 1 click, or `Down` from the page           |
| Each cell            | digits, `Enter` (moves down, into the next group at the end of one)                                         | the same                                   |
| Skip a category      | `Enter` on it unchanged, or click                                                                           | `Down`                                     |
| **Total**            | **1 click, 5 keys**                                                                                         | **1 click + 5 keys, or 0 clicks + 6 keys** |

- On the cell cursor, typing a digit replaces the value; `Enter` or `F2` edits
  it with the old value selected.
- `Enter` and `Tab` both move down today, even with several months shown. The
  refresh keeps Enter (down) and makes Tab follow reading order (the same
  category in the next month, then the next row) so that Tab means the same
  thing in every table. `Shift+` reverses both.
- `Up`/`Down` while editing commit and move. Today arrows do nothing in a
  cell.
- `Escape` restores the value and returns to the cell cursor; a second Escape
  leaves the grid. Today Escape restores but stays in edit mode.
- A click on a cell that is already being edited places the caret, as today.
  To avoid typing into the middle of a number by accident (measured: 150
  became 151,300.00), the first click always selects the whole value.
- `Left`/`Right` and `0` keep their meaning (previous month, next month,
  current month) while focus is outside the grid. Inside the grid Left and
  Right move the cell cursor and turn the page at the edge.

### H. Reconcile

Example: reconcile an account with six transactions to tick.

| Step                  | Today (measured)                                                                            | Refresh                                                          |
| --------------------- | ------------------------------------------------------------------------------------------- | ---------------------------------------------------------------- |
| Start                 | 1 click on the padlock icon (no label)                                                      | 1 click on **Reconcile** (labelled button)                       |
| Bank balance          | prefilled and selected; type, `Enter`                                                       | the same                                                         |
| Where focus goes      | Back to the padlock icon                                                                    | The cleared cell of the first uncleared transaction              |
| Tick six transactions | 6 clicks. (`Space` or `X` work once a cleared cell has focus, but nothing puts focus there) | `Enter` six times (tick and move down), or 6 clicks              |
| Skip one / untick     | click                                                                                       | `Down` / `Space`                                                 |
| Finish                | 1 click on "Lock transactions" (or 3 Tabs from the padlock, then Enter)                     | `Ctrl+Enter`, or 1 click                                         |
| Afterwards            | Banner disappears. No message, focus is lost                                                | Toast "6 transactions locked · Undo"; focus returns to Reconcile |
| **Total**             | **8 clicks, 1 key**                                                                         | **1 click, 8 keys** (or the same 8 clicks)                       |

When the balance already matches, both designs take one click, Enter, and one
more action to lock.

Focus is never moved by the balance reaching zero. The banner changes to "All
reconciled" and shows the Ctrl+Enter hint; locking stays a deliberate act.

### I. Add a schedule

Example as measured: payee Fast Internet, account Bank of America, 45.00,
monthly (the default).

| Step       | Today (measured)                                                                          | Refresh                                                               |
| ---------- | ----------------------------------------------------------------------------------------- | --------------------------------------------------------------------- |
| Open       | 1 click on "Add new schedule"; a modal opens with focus in the name                       | `N` (or 1 click); the editor opens in the list with focus in the name |
| Payee      | `Tab`, `f` `a` `s` `t`, **`Enter`** (Tab does not accept here; it leaves the field empty) | `Tab`, `f` `a` `s` `t`, `Tab`                                         |
| Account    | `Tab`, `b` `a` `n` `k`, `Enter`                                                           | `b` `a` `n` `k`, `Tab`                                                |
| Amount     | `Tab` three times (operator, sign, amount), `4` `5`                                       | `Tab` (operator), `4` `5`                                             |
| Save       | `Tab` eight times to Add, `Enter`. Enter in the fields does not save                      | `Enter`                                                               |
| Afterwards | Focus on "Add new schedule". No message                                                   | Focus on the new row                                                  |
| **Total**  | **1 click, 16 keys, 10 characters**                                                       | **0 clicks, 6 keys, 10 characters**                                   |

### J. Add a rule

Example: payee is Kroger → set category to Food (the default shape of a new
rule).

| Step            | Today                                                                                                  | Refresh                                                                      |
| --------------- | ------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------- |
| Open            | 1 click on "Add new rule"; a modal opens with focus on the dialog itself                               | `N` (or 1 click); the editor opens in the list with focus in the payee value |
| Condition value | 1 click in the field (or `Tab` eight times), type, `Enter`                                             | type, `Enter` (moves to the next empty value)                                |
| Action value    | 1 click (or `Tab` five times), type, `Enter`                                                           | type, `Enter` (moves to Save)                                                |
| Save            | 1 click on Save (or `Tab` seven times, `Enter`)                                                        | `Enter`                                                                      |
| **Total**       | **4 clicks, 2 keys** with the mouse, or **1 click, 23 keys** by keyboard (from the measured tab order) | **0 clicks, 4 keys**                                                         |

Measured variant, "imported payee contains AMZN → set category": today 1 click
and 36 keystrokes by keyboard, or 8 clicks and 9 keystrokes with the mouse.
The field and operator menus have no type-ahead and hold Tab while open. In
the refresh the selects take type-ahead and never hold Tab: `N`, `Shift+Tab`
twice, `i`, `Tab`, `c`, `Tab`, `AMZN`, `Enter`, `gen`, `Enter`, `Enter` is 8
keys.

`Tab` still visits every control in order, including each line's add and
remove buttons. `Alt+Enter` adds a line below the current one and
`Alt+Backspace` removes the current line.

### K. Payees

| Step                          | Today (measured)                                                                                                          | Refresh                                                                                |
| ----------------------------- | ------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| Rename                        | click the name, type, `Enter` (moves to the next name, still editing)                                                     | the same, or arrows and `Enter`                                                        |
| Change of mind while renaming | Escape restores the name but stays in the field with the caret at the end, so the next typing is appended to the old name | Escape restores and leaves edit mode                                                   |
| Delete selected               | menu, Delete (immediate, nothing offered)                                                                                 | selection bar, Delete; Undo toast                                                      |
| Merge selected                | menu, Merge, confirm                                                                                                      | selection bar, Merge, confirm (kept: a merge rewrites transactions and removes payees) |

## Part 3. Mobile flows

Mockups: [`mobile/transaction-entry.html`](mockups/mobile/transaction-entry.html),
[`mobile/budget.html`](mockups/mobile/budget.html),
[`mobile/account.html`](mockups/mobile/account.html),
[`mobile/reconcile.html`](mockups/mobile/reconcile.html).

### 3.1 Rules that hold on every mobile screen

| Rule                                | Detail                                                                                                                                                                                         |
| ----------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Add is always in the same place     | Centre of the tab bar, on every list screen, including an account's transactions. The tab bar does not hide on scroll                                                                          |
| Primary action at the bottom        | Save, Done, Lock, Add schedule and similar are full-width buttons anchored above the home indicator, or the keypad's forward key                                                               |
| Back and Cancel top left            | Back for pushed screens and steps, Cancel for sheets. Sheets also close by swiping down                                                                                                        |
| Targets                             | 44px minimum, 52px for primary actions and list rows, 60px for transaction rows                                                                                                                |
| Amounts use the in-app keypad       | `inputmode="none"` plus the keypad component. No wait for the system keyboard, no iOS autofocus restriction, the same layout on both platforms. A hardware keyboard still types into the field |
| Text uses the right system keyboard | Payee and notes: text. Search fields: search. Nothing asks for a number through a text keyboard                                                                                                |
| Destructive actions                 | Swipe left on a row or the Delete row in its sheet; acts at once with an Undo toast above the tab bar                                                                                          |
| No hidden-only gestures             | Every swipe or long-press action is also reachable by tapping                                                                                                                                  |
| Motion                              | Sheets rise 320ms with the standard easing, pushes slide 200ms; both are instant with reduced motion                                                                                           |
| Zoom                                | Pinch zoom is allowed (today it is disabled)                                                                                                                                                   |

### 3.2 Keyboard types

| Field                                                       | Keyboard                                                     |
| ----------------------------------------------------------- | ------------------------------------------------------------ |
| Amount (transaction, budget, transfer, reconcile, schedule) | In-app keypad: digits, decimal, backspace, +, −, forward key |
| Payee search / create                                       | Text, capitalised words, return key "next"                   |
| Category, account search                                    | Search                                                       |
| Notes                                                       | Text, sentences, return key "done"                           |
| Filter and search fields                                    | Search                                                       |
| Names (category, account, schedule, payee)                  | Text, capitalised words                                      |

### L. Add a transaction on mobile

Example as measured: Kroger, Food, 12.34, today, no rule for the payee.

| Step     | Today, from an account page (measured)                                                                                                  | Refresh                                               |
| -------- | --------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Open     | tap **+** (30×30, top right; the navigation bar is hidden on this page)                                                                 | tap Add (centre tab, same place on every list screen) |
| Amount   | **tap the amount** (it is not focused), digits, **tap away or press return** (while the amount has focus every other field is disabled) | active with the keypad up; digits                     |
| Payee    | tap Payee, tap Kroger                                                                                                                   | tap the Kroger chip                                   |
| Category | tap Category, tap Food                                                                                                                  | the category step has opened by itself; tap Food      |
| Save     | tap "Add transaction"                                                                                                                   | tap Save                                              |
| **Taps** | **8**                                                                                                                                   | **4**                                                 |

| Case                                                        | Today                                                        | Refresh                                                       |
| ----------------------------------------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------- |
| From the navigation bar in a fresh session (no account yet) | **10** taps (measured): the account has to be picked as well | 5 (the account step joins the chain when there is no default) |
| The payee has a rule that fills the category                | 6 (source)                                                   | **3** (Add, chip, Save)                                       |
| The payee is not among the five suggestions                 | 8                                                            | **5** (Add, Next, payee, category, Save)                      |

Why it is shorter:

- The amount is ready the moment the sheet opens.
- Nothing is locked while the amount is active, so there is no tap to leave
  it.
- The five most used payees are one tap away, above the keypad.
- The steps chain: after the payee, the category step opens by itself when no
  rule filled it; after the category, the form returns with Save under the
  thumb. Today every picker returns to the form and the next field needs its
  own tap.
- The keypad is shown while the amount is active. Its forward key is always
  bottom right and always moves forward: it reads **Next** while a required
  field is empty and **Save** when none is (**Done** when editing an existing
  transaction). When the last required field is filled from a chip or a
  step, the keypad gives way to the Save bar in the same bottom zone.

Also fixed on the way:

- Today a transaction can be saved at 0.00 without touching the amount
  (measured). In the refresh Save with a zero amount asks for the amount
  first.
- Sums work on the keypad. Today `5+5` in the amount gives 5.05.
- Leaving with something typed offers "Restore". Today Back discards
  silently.

One-handed use: every target in the flow except Cancel is in the lower two
thirds of the screen.

**Several in a row.** "Save and add another" keeps the sheet open, confirms
inside it with Undo, keeps account and date, and makes the amount active
again. Each further transaction with a suggested payee and a rule: digits + 2
taps. Today each one costs the full flow plus a tap to reopen the screen.

**Editing.** Tapping a transaction opens the same sheet. Nothing is active
until a field is tapped. Fields can be changed in any order. Measured today:
tap the row, tap the amount, digits, return, "Save changes".

### M. Budget amounts on mobile

Example: budget five categories.

| Step                         | Today (measured)                                                                             | Refresh                                                                            |
| ---------------------------- | -------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| Open a category's amount     | tap Budgeted (a 52×25 target); a sheet opens with the amount **not** focused; tap the amount | tap Budgeted (44px high); the sheet opens with the amount active and the keypad up |
| Enter                        | digits                                                                                       | digits                                                                             |
| Commit                       | return, or tap the backdrop; the sheet closes                                                | **Next ↓** commits and moves the same sheet to the next category                   |
| Feedback                     | Toast "Food budget has been updated to 150.00 · Undo"                                        | The row flashes behind the sheet; Undo toast after Done                            |
| **Taps for five categories** | **15** (3 each)                                                                              | **6** (1 to open, Next four times, Done)                                           |

Quick-fill chips (last month, 3 month average, 6 month average) sit above the
keypad, so a common amount is one tap. Today they are rows in the same sheet.

### N. Other mobile entry

| Flow                               | Today                                                                                      | Refresh                                                                              |
| ---------------------------------- | ------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------ |
| Delete a transaction               | Open it, tap Delete, confirm ("Are you sure you want to delete the transaction?") (source) | Swipe left, tap Delete; or open it and tap Delete. Undo toast either way             |
| Mark cleared                       | Open it and toggle Cleared, or long-press to select and use the Cleared action (source)    | Swipe left, tap Cleared                                                              |
| Reconcile: tick a transaction      | The same two routes as marking cleared (source)                                            | Tap the 44px cleared toggle on the row                                               |
| Reconcile: finish                  | "Lock transactions" in the banner at the top of the list (source)                          | "Lock transactions" anchored at the bottom                                           |
| Add a schedule or rule             | The desktop form on a small screen                                                         | The same fields as grouped rows; amount uses the keypad; Save anchored at the bottom |
| Reach Reports, Schedules, Settings | Drag the navigation bar up to reveal its second row, then tap (measured)                   | Reports is a tab; Schedules and Settings are in More (2 taps)                        |

## Part 4. Comparison

"Today" is measured unless marked (source). Keys exclude the characters of the
text itself, which are the same on both sides.

| Flow                                          | Today                                 | Refresh                          | Result                                              |
| --------------------------------------------- | ------------------------------------- | -------------------------------- | --------------------------------------------------- |
| A. Add a transaction, fastest path            | 6 keys                                | 6 keys                           | Equal, kept on purpose                              |
| A. Add, Tab only (from Payment to saved)      | 5 keys                                | 3 keys                           | Better                                              |
| A. Add, accepting the payee with Enter        | Saves a transaction with no amount    | Works                            | Better                                              |
| B. Each further transaction                   | 5 keys                                | 5 keys                           | Equal, with visible confirmation and immediate undo |
| B. Finish a run                               | 2 keys                                | 1 key                            | Better                                              |
| C. Categorise 3 rows                          | 1 click, 6 keys                       | 1 click, 3 keys                  | Better                                              |
| D. Split into two                             | 30 keystrokes                         | 5 fewer Tabs; remainder is 1 key | Better                                              |
| E. Delete a row                               | 1 click, 2 keys                       | 1 click, 1 key                   | Better                                              |
| F. Bulk set category                          | Modal                                 | Popover, same keys               | Equal keys, context kept                            |
| G. Budget 5 categories                        | 1 click, 5 keys                       | The same, or 0 clicks, 6 keys    | Equal; keyboard-only route added                    |
| H. Reconcile, 6 ticks                         | 8 clicks, 1 key                       | The same, or 1 click, 8 keys     | Equal; keyboard route added                         |
| I. Add a schedule                             | 1 click, 16 keys                      | 0 clicks, 6 keys                 | Better                                              |
| J. Add a rule                                 | 4 clicks, 2 keys, or 1 click, 23 keys | 0 clicks, 4 keys                 | Better                                              |
| K. Rename payees in a run                     | Enter moves down                      | The same                         | Equal; Escape fixed                                 |
| L. Mobile add, from an account                | 8 taps                                | 4 taps                           | Better                                              |
| L. Mobile add, payee has a rule               | 6 taps (source)                       | 3 taps                           | Better                                              |
| L. Mobile add, fresh session from the nav bar | 10 taps                               | 5 taps                           | Better                                              |
| M. Mobile budget, 5 categories                | 15 taps                               | 6 taps                           | Better                                              |

No flow costs more inputs than it does today. Where a count is equal, the
existing path was kept on purpose and the refresh adds feedback, undo or a
keyboard-only route beside it.
