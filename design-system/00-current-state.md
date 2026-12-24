# Current state audit

What the app looks like and how it behaves today, read from the source at the
commit this branch started from and then checked in the running app (see
"Checked in the running app" below). Everything in the refresh is measured against
this. File references are relative to `packages/`.

Live keystroke and tap counts for the current app are in
[04-interaction-specs.md](04-interaction-specs.md), next to the counts for the
new design.

## 1. Visual language

### Themes

The app ships three themes, plus a "System default" option that picks light or
the user's preferred dark theme (`desktop-client/src/style/theme.tsx`). Custom
themes and a CSS override sit on top of whichever base theme is active.

| Role            | Light               | Dark                | Midnight            |
| --------------- | ------------------- | ------------------- | ------------------- |
| Page            | `#e8ecf0` navy100   | `#080811` gray900   | `#373b4a` gray600   |
| Surface         | `#ffffff`           | `#243b53` navy800   | `#141520` gray800   |
| Raised          | `#ffffff`           | `#243b53` navy800   | `#242733` gray700   |
| Row hover       | `#f7fafc` navy50    | `#334e68` navy700   | `#4d5768` gray500   |
| Border          | `#e8ecf0` navy100   | `#486581` navy600   | `#373b4a` gray600   |
| Control border  | `#9fb3c8` navy300   | `#829ab1` navy400   | `#747c8b` gray400   |
| Text            | `#272630`           | `#d9e2ec` navy150   | `#e8ecf0` gray100   |
| Secondary text  | `#627d98` navy500   | `#9fb3c8` navy300   | `#bdc5cf` gray200   |
| Tertiary text   | `#9fb3c8` navy300   | `#829ab1` navy400   | `#98a1ae` gray300   |
| Accent fill     | `#8719e0` purple500 | `#9446ed` purple400 | `#9446ed` purple400 |
| Positive number | `#147d64` green700  | `#65d6ad` green300  | `#65d6ad` green300  |
| Negative number | `#e12d39` red500    | `#ff9b9b` red200    | `#ff9b9b` red200    |
| Sidebar         | `#102a43` navy900   | `#102a43` navy900   | `#080811` gray900   |

Source: `component-library/src/themes/source/colors.ts` and `palette.ts`.

What is good:

- There is a real token architecture: a palette, about twenty foundation tokens
  (`background`, `text`, `accent`, `border`, ...), and component tokens that
  mostly reference them. The accent and status sets are derived, so a custom
  theme can set one colour and get a consistent set.
- One accent, used sparingly. Money colours are semantic and never the only
  signal.

What is not:

- **Text contrast.** In light, secondary text is 4.28:1 on white and 3.61:1 on
  the page, and tertiary text is 2.15:1. Negative amounts are 4.53:1 on white,
  which leaves no margin on a hovered or selected row. In dark, tertiary text is
  3.95:1 on a card. The repo's own contrast test holds secondary and tertiary
  text to 3:1, which is the large-text threshold.
- **Control boundaries.** The input and checkbox outline is 2.15:1 on white,
  below the 3:1 that WCAG 1.4.11 asks for.
- **Elevation is inconsistent across themes.** Light and dark put lighter cards
  on a darker page. Midnight puts dark cards on a lighter page. In dark, the
  page is a violet near-black while the cards are blue navy, so the two sit in
  different hue families.
- **The autocomplete menu is dark navy in every theme**, including light, so it
  looks like a different product from the menus around it.
- **The body text colour (`#272630`) belongs to neither neutral ramp.**
- **The sidebar is mid-redesign.** A light sidebar palette exists
  (`themes/sidebar-redesign-light.css`) alongside the classic navy one.

### Typography

Inter Variable everywhere, with `tnum`, `ss01`, `ss04` on financial figures
(`FinancialText`, `styles.tnum`). The named sizes are 30/600, 20/700 with 0.5px
tracking, 15/500, 16, 13, 12 and 10 (`component-library/src/styles.ts`), plus a
newer `ComponentSize` scale for Button, Text and Input
(`component-library/src/tokens.ts`). Desktop tables run at 13px. Line heights
are mostly unset.

### Spacing, radius, elevation

- A 4px spacing scale exists (2, 4, 8, 12, 16, 24) but most screens predate it
  and use 5, 10, 15 and 20.
- Radius tokens are 4, 18 (sheet) and pill. Table containers use an untokened 6.
- Three shadows: card, ambient, large. The rule is already "borders for
  persistent surfaces, shadows for transient ones".
- Desktop: table rows 32px (31px pitch), default controls about 28px, sidebar
  270px and resizable, titlebar 36px. Schedules rows are 43px.
- Mobile: minimum control height 40px, transaction rows 60px, budget rows 50px,
  header 50px, nav rows 70px.

### Icons

Three generations live side by side in
`component-library/src/icons/`: v0 (21), v1 (about 310, solid), v2 (about 50,
outline). Screens mix solid and outline icons at the same size.

### Focus

Inputs change border colour and gain a 1px shadow. Button-like table cells and
checkboxes get a small drop shadow (`table.tsx`). `Button` defines no focus
style of its own, so buttons fall back to the browser's outline. There is no single focus treatment, and in several places
focus is hard to see.

## 2. Structure and navigation

### Desktop

- **Sidebar**, top to bottom: file switcher and budget name with sync status;
  Budget, Reports, Schedules; accounts (All accounts, On budget, Off budget,
  Closed, with user-made groups and a find box); Settings at the foot. Payees,
  Tags, Rules and Bank Sync are hidden from the sidebar by default and reached
  through Settings; the user can pin them (`sidebar/Sidebar.tsx`,
  `sidebar/sidebarMenu.ts`).
- **Titlebar** (36px): back, month-count selector on the budget page;
  uncategorised count, privacy toggle, notifications, sync, user, help on the
  right (`Titlebar.tsx`).
- **Command bar** on Ctrl/Cmd+K for navigation.

### Mobile

- **Bottom nav** is a 3 by 2 grid: Budget, Transaction, Accounts, then Reports,
  Schedules, Settings on a second row that the user drags up. It hides when the
  page scrolls down and is not rendered on account, transaction, category,
  rule or payee screens (`mobile/MobileNavTabs.tsx`, `FinancesApp.tsx`).
- **Header** is a 50px accent-purple bar with a centred title and a "Back"
  button (`Page.tsx`).
- Sheets, pull to refresh, swipe-to-delete (schedules, rules, payees) and a
  floating bulk-action bar already exist.
- `packages/mobile-client` is a Capacitor wrapper around the same web app, so
  mobile design work lands in `desktop-client`'s narrow layout.

## 3. Data entry today

### Desktop transaction table

Source: `desktop-client/src/components/transactions/TransactionsTable.tsx`,
`table.tsx` (`useTableNavigator`), `autocomplete/Autocomplete.tsx`,
`select/DateSelect.tsx`.

- Columns: select, Date, [Account], Payee, Notes, Category, Payment, Deposit,
  [Balance], Cleared. Users can reorder and hide them.
- `T` or the "Add New" button opens a new row at the top with Date focused.
  Date defaults to the last entered date or today; the account is the current
  one.
- **Enter saves the new row from any field** and opens another with the same
  date, focused on Date. Ctrl/Cmd+Enter saves and closes.
- **Tab** commits a cell and moves right. From the last data cell it goes to
  Cancel, then Add, and stops there.
- In existing rows, **Enter** commits and moves down the same column; Tab moves
  right and wraps to the next row. A single click opens a cell for editing.
- **Autocompletes** open on focus with nothing highlighted. After typing, the
  first match is highlighted. Tab accepts and moves on. **Enter accepts and
  stays; a second Enter saves or moves.** "Create payee" is drawn first but the
  first match is the one highlighted.
- **Date:** arrows move by a day or a week while the picker is open. There are
  no shortcuts for today or plus/minus a day. Enter needs two presses, like
  autocompletes.
- **Category prefill** comes from rules, not a last-used lookup. A rule is
  learned once a payee has used the same category three times in its latest
  five transactions.
- **Escape differs by field.** In an autocomplete or date it closes the popup,
  then the row. In Payment and Deposit it restores the value and never closes
  the row.
- **Splits** start from "Split Transaction" in the category list. There is no
  keyboard route to "Distribute", and removing a split line needs the mouse.
- **Bulk edits** (keys E, A, P, N, C, M on a selection) each open a modal.
- **Delete always asks for confirmation.** Reconciled rows ask twice.
- **Undo** is Ctrl/Cmd+Z, but it is ignored while any input has focus, which
  includes the Date field straight after adding a transaction. Desktop shows no
  undo toast.

### Budget table

Source: `desktop-client/src/components/budget/`.

- A single click on a Budgeted cell starts editing with the text selected.
  There is no way to start editing from the keyboard.
- Enter and Tab both commit and move down one category. Shift reverses. Arrow
  keys only move the caret. Escape restores the text but stays in edit mode.
- Arithmetic is supported. The cell and balance menus are popovers.

### Reconciliation

A lock icon button (no text label, no shortcut) opens a popover with the bank
balance prefilled; Enter starts. A banner tracks the difference. Rows are
ticked by click, or Space on the cleared cell. "Lock transactions" finishes.

### Schedules, rules, payees

- Schedules and rules are edited in modals. The schedule form does not submit
  on Enter. The rule editor is 900px wide.
- Payees rename in place on click.
- Deleting a schedule, rule or payee is immediate.

### Mobile

Source: `desktop-client/src/components/mobile/`.

- **Add transaction** is a full page: amount, payee, category, account, date and
  cleared, notes. Payee, category and account each open a picker modal that
  returns to the form; they do not chain. The amount is not focused on open on
  iOS. While one field is active the other fields and the Add button are
  disabled. After saving, the app goes back one screen with no confirmation and
  no "add another".
- On an account screen the add button is at the top right, and there is no
  bottom nav.
- **Budget amounts:** tapping Budgeted opens a sheet whose amount field is not
  focused, so typing needs a second tap.
- Amounts use `inputmode="decimal"` and fill from the cents. An in-app
  calculator keypad exists behind an experimental flag.
- Swipe deletes on schedules, rules and payees are immediate with an undo
  toast. Deleting a transaction from its edit page asks for confirmation and
  offers no undo.
- The viewport meta disables zoom (`user-scalable=no`).

## 4. Checked in the running app

The behaviour above was then exercised in a production build of this branch
(Actual 26.12.0, demo budget, headless Chromium driven by Playwright; mobile
at 390×844 with touch). The source reading held. These points were only
visible in the running app:

- **Focus looks different on every kind of control.** Text inputs show a 1px
  purple shadow, buttons and checkbox cells show the browser's blue outline,
  and the transaction table shows nothing when it has focus.
- **The keyboard cannot reach the work.** The transaction table is 43 Tab
  presses from page load. Budgeted cells are not tab stops at all: 82 presses
  went round the page without landing on one.
- **The date picker opens on focus**, so after every save it reopens over the
  top rows of the table, including the transaction just added.
- **Enter on an untouched new row** closes the picker, and a second Enter
  saves an empty 0.00 transaction.
- **An unknown payee is created the moment Tab is pressed**, before the
  transaction is saved, and stays if the row is cancelled.
- **Escape in Notes** closes the new row and discards everything typed.
  Escape in an existing row or a payee name restores the text but stays in
  the field with the caret at the end, so the next typing is appended.
- **In the schedule form Tab does not accept the highlighted match**; the
  field is left empty. In the transaction table it does.
- **The rule editor opens with focus on the dialog**, not a field, and its
  field and operator menus hold Tab while open.
- **Mobile:** the bottom bar shows Budget, Transaction and Accounts; Reports,
  Schedules and Settings appear when the bar is dragged up. The first tap on
  another field while the amount is active only leaves the amount. A
  transaction can be saved at 0.00 without touching the amount. `5+5` in the
  amount gives 5.05. Back discards the form without a word.
- **Undo on the desktop budget** (Ctrl+Z after changing an amount) had no
  effect in three runs. On mobile the same change shows an Undo toast.

## 5. What this means for the refresh

1. The token architecture is right. The refresh changes values at the
   foundation layer and adds a small number of tokens; it does not replace the
   system.
2. The identity to protect is the primary purple, Inter with tabular figures,
   and dense money tables. The navy neutrals are not part of the identity and
   are free to change.
3. The biggest wins are behavioural consistency (one keyboard model, one focus
   treatment, one Escape rule, undo in place of confirmation) and bringing
   mobile up to platform conventions.
