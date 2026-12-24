# Navigation

How the user moves around: the desktop sidebar, titlebar, page header and
toolbar; the mobile tab bar, top bar and More sheet; and the rules for going
back.

The navigation structure is unchanged: the same destinations exist and lead
to the same places. This file specifies how they look and behave. Shared key
and focus rules are in [04-interaction-specs.md](../04-interaction-specs.md),
part 1; mobile rules are in
[04, 3.1](../04-interaction-specs.md#31-rules-that-hold-on-every-mobile-screen).

## Desktop sidebar

The persistent list of destinations on the wide layouts: the budget file,
the primary pages and every account with its balance.

### Anatomy

1. **Container.** 240px wide by default (`--sidebar-width`),
   `--color-sidebarBackground` (white in the light theme), a 1px
   `--color-sidebarBorder` line on its trailing edge, padding 12px 8px.
2. **File header.** A 28px logo tile (`--color-accent`, `--radius-sm`), the
   budget name (14px semibold) with a chevron that opens the existing file
   menu, and under it the [sync status](#sync-status-indicator) in 11px
   `--color-sidebarTextSecondary`.
3. **Primary pages.** Budget, Reports, Schedules, plus any page the user has
   pinned in Settings. Items are 32px high, `--radius-sm`, 8px side padding,
   a 16px icon, 14px medium text in `--color-sidebarText`.
4. **Accounts header.** "Accounts" section label (12px semibold,
   `--color-sidebarTextSecondary`) with a 24px add button at its trailing end.
5. **All accounts row.** An account row with the total.
6. **Account groups.** On budget, Off budget, Closed. Each group header is a
   28px row with the group name, its total (12px medium, tabular) and a
   collapse chevron. Closed is collapsed by default.
7. **Account row.** 28px high, 12px leading padding, 13px regular. Name on
   the left (truncating), balance on the right in tabular figures,
   `--color-sidebarTextSecondary`; a negative balance uses
   `--color-numberNegative` with a minus sign.
8. **Footer.** Settings, separated by a 1px `--color-sidebarBorder` line,
   pinned to the bottom.
9. **Resize handle.** The trailing 4px edge.

### Variants and sizes

| Variant  | Difference                                                                                               |
| -------- | -------------------------------------------------------------------------------------------------------- |
| Docked   | As above; the content area starts after it                                                               |
| Floating | The existing floating mode is kept. When shown, the sidebar overlays the content with `--shadow-overlay` |
| Resized  | From 200px to one third of the window width (the existing limits). The width is remembered               |

### States

| State                         | What changes                                                                                                                       | Notes                                   |
| ----------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------- |
| Item default                  | Transparent                                                                                                                        |                                         |
| Item hover                    | `--color-sidebarItemHover`                                                                                                         |                                         |
| Item current                  | `--color-sidebarItemSelected` fill, text and icon in `--color-sidebarItemSelectedText`; an account's balance takes the same colour | `aria-current="page"`                   |
| Item focus-visible            | 2px `--color-focusRing`, inset                                                                                                     |                                         |
| Item pressed                  | `--color-sidebarItemHover`                                                                                                         |                                         |
| Account with new transactions | Name in semibold                                                                                                                   | As today's unread cue; no colour change |
| Account sync failed           | A 16px alert icon in `--color-errorText` before the balance, with a tooltip                                                        |                                         |
| Account being dragged         | Row at 60% opacity; a 2px `--color-accentBorder` line marks the drop position                                                      |                                         |
| Group collapsed               | Chevron points right; account rows hidden; the total stays                                                                         |                                         |
| Resize handle hover or drag   | 2px `--color-accentBorder` line on the edge                                                                                        |                                         |

### Keyboard and focus

The sidebar comes first in the tab order, after the skip link ("Skip to
content"). The choice made here:

- **Primary pages and Settings are plain tab stops.** There are few of them
  and they are links.
- **The account list is one tab stop** with arrow keys inside it, as the
  existing account tree already is. A budget with thirty accounts does not
  put thirty stops between the sidebar and the content.

| Key                        | Result                                                                                                               |
| -------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| Tab                        | File menu button, each primary page, the add-account button, the account list (one stop), Settings, then the content |
| Enter                      | Open the focused page or account. Focus stays in the sidebar; the next Tab enters the page                           |
| Up, Down (account list)    | Move between All accounts, group headers and account rows                                                            |
| Right, Left (account list) | Expand or collapse a group; Left on an account moves to its group                                                    |
| Home, End (account list)   | First, last row                                                                                                      |
| Shift+F10 or the menu key  | Open the account's existing menu (rename, close, and so on)                                                          |
| Ctrl/Cmd+K                 | The [command bar](overlays.md#command-bar) reaches any page or account without the sidebar                           |

Reordering accounts by keyboard uses "Move up" and "Move down" in the
account's menu.

### Touch

The sidebar is not shown on the narrow layout; the
[tab bar](#mobile-tab-bar) and the Accounts tab replace it. On touch screens
at desktop width, rows keep their heights (28px and 32px meet the 24px
desktop minimum) and drag to reorder starts after a long-press.

### Accessibility

- `nav` named "Main". The account list is a `tree` named "Accounts"; groups
  are `treeitem`s with `aria-expanded`.
- An account row is announced as "Everyday Checking, 3,482.16".
- The current page has `aria-current="page"`. It is marked by fill and text
  colour together, and both pass on their surfaces.
- Contrast pairs relied on: `sidebarText` and `sidebarTextSecondary` on
  `sidebarBackground` and `sidebarItemHover`; `sidebarItemSelectedText` on
  `sidebarItemSelected`; `numberNegative` on `sidebarBackground`.

### Mockups

- [desktop/account.html#default](../mockups/desktop/account.html#default) (an account is current)
- [desktop/budget.html#default](../mockups/desktop/budget.html#default) (a primary page is current)
- [desktop/settings.html#default](../mockups/desktop/settings.html#default) (Settings is current)

## Titlebar

The thin strip above the page content. It holds controls that are not part of
the page's own work.

### Anatomy

1. **Bar.** 36px high (`--titlebar-height`), transparent over
   `--color-backgroundPage`, padding 0 16px 0 24px, text 13px
   `--color-textSecondary`.
2. **Leading slot.** At most one page-specific control: the month-count
   selector on Budget, the sidebar toggle when the sidebar is floating.
   Otherwise empty.
3. **Trailing slot.** A notice pill when one applies (for example "1
   uncategorized transaction", a link to those transactions), then the global
   icon buttons, 28px each with 4px between them, in this fixed order: privacy
   (hide amounts), notifications, sync, help.

### Variants and sizes

One size. In the desktop app the bar is also the window drag region, and on
macOS the leading slot starts after the window buttons.

### States

| State                | What changes                                                                   | Notes                       |
| -------------------- | ------------------------------------------------------------------------------ | --------------------------- |
| Icon button          | Ghost button states from [actions.md](actions.md)                              |                             |
| Privacy mode on      | The privacy icon changes to its crossed form and stays in `--color-accentText` |                             |
| Unread notifications | A 6px `--color-accent` dot on the bell                                         | Also in its accessible name |
| Syncing, sync error  | See [Sync status indicator](#sync-status-indicator)                            |                             |

### Keyboard and focus

Tab reaches the titlebar after the sidebar and before the page content, in
visual order. The existing shortcuts are kept and shown in the tooltips:
privacy `Ctrl/Cmd+Shift+P`, sync `Ctrl/Cmd+S`, help `?`.

### Touch

Not shown on the narrow layout. Its functions move to the
[mobile top bar](#mobile-top-bar-and-large-title) (sync) and the More sheet
(help, through Settings).

### Accessibility

- `role="toolbar"` named "App". Every icon button has a name and a tooltip.
- The notice pill is a link with a full name ("1 uncategorized transaction,
  show").

### Mockups

- [desktop/account.html#default](../mockups/desktop/account.html#default)
- [desktop/budget.html#default](../mockups/desktop/budget.html#default) (month-count selector in the leading slot)

## Page header and toolbar

The top of every desktop page: what this page is, its headline numbers, and
the actions that apply to it.

### Anatomy

1. **Page header.** A row with the bottom edges aligned and 16px between
   parts.
   - **Title.** 22/28 semibold, -0.01em.
   - **Secondary line.** 13px `--color-textSecondary` under the title: "On
     budget · Last reconciled 9 days ago".
   - **Stats.** At the trailing end, 24px apart, right aligned
     ([Stat and balance display](data.md#stat-and-balance-display)). At most
     three, with only the last at Title size.
2. **Toolbar.** A row 12px under the header, 8px between controls, all at the
   28px control height.
   - **Primary action first**, in the primary style, with a plus icon and its
     key cap: "Add transaction `T`", "Add schedule `N`".
   - **Secondary actions** next, as labelled secondary buttons: Import,
     Filter. Actions a new user needs have a text label, never an icon alone.
   - **Trailing group:** the search field (240px, with its `Ctrl F` key cap
     as a hint), then page actions such as Reconcile (labelled), then the
     page's More menu (icon button).
3. **Applied filters** (when any). A row of removable chips under the toolbar.

Page gutter is 24px; 12px separates header, toolbar and table.

### Variants and sizes

| Page           | Header                                                                      | Toolbar                                                  |
| -------------- | --------------------------------------------------------------------------- | -------------------------------------------------------- |
| Account        | Title, secondary line, Cleared / Uncleared / Balance                        | Add transaction, Import, Filter; Search, Reconcile, More |
| Budget         | Replaced by the [month picker strip](#month-picker-strip) and summary cards | None; actions are in the grid                            |
| Reports        | Title                                                                       | Add widget, Edit dashboard; More                         |
| A full report  | Title with a back link to Reports                                           | Date range, Live / Static, Filter in one row             |
| Schedules      | Title                                                                       | Add schedule; filter field, More                         |
| Settings pages | Title                                                                       | Page-specific (Add rule, filter field)                   |

### States

| State                | What changes                                                                                                            | Notes |
| -------------------- | ----------------------------------------------------------------------------------------------------------------------- | ----- |
| Default              | As above                                                                                                                |       |
| Selection active     | Unchanged. Bulk actions live in the [selection bar](data.md#selection-bar), so the toolbar does not shift               |       |
| Filter applied       | The Filter button shows a count pill; chips appear under the toolbar                                                    |       |
| Search active        | The field shows its value and a clear button; the result count is announced                                             |       |
| Reconciling          | A [banner](overlays.md#banner) appears between toolbar and table; the Reconcile button shows its pressed state          |       |
| Narrow content width | Secondary actions collapse into the More menu from the trailing end first; the primary action and search never collapse |       |

### Keyboard and focus

| Key                                 | Result                                                                                                     |
| ----------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| Tab                                 | The primary action is the first stop in the content area, then the toolbar in visual order, then the table |
| The primary action's key (`T`, `N`) | Runs it from anywhere on the page when no text field has focus                                             |
| Ctrl/Cmd+F                          | Focus the search field (existing)                                                                          |
| Escape in the search field          | Clear it; a second Escape returns focus to the table                                                       |
| Enter in the search field           | Move focus to the first result row                                                                         |

Opening a page does not move focus by force
([04, 1.2](../04-interaction-specs.md#12-focus)).

### Touch

Not used on the narrow layout: the title moves to the
[mobile top bar](#mobile-top-bar-and-large-title), the primary action to the
tab bar's Add button or a pinned footer button, and search to a field under
the title.

### Accessibility

- The title is the page's `h1`.
- The toolbar is a `toolbar` named after the page ("Everyday Checking
  actions"). Key caps are exposed with `aria-keyshortcuts`.
- Stats are read with their labels.

### Mockups

- [desktop/account.html#default](../mockups/desktop/account.html#default)
- [desktop/account.html#all-accounts](../mockups/desktop/account.html#all-accounts) (applied filters)
- [desktop/schedules.html#default](../mockups/desktop/schedules.html#default)
- [desktop/reports.html#report](../mockups/desktop/reports.html#report)

## Month picker strip

The row at the top of the Budget page that shows which months are on screen
and moves between them.

### Anatomy

1. **Today button.** A secondary button at the leading end.
2. **Previous and next.** 28px icon buttons with chevrons, either side of the
   strip.
3. **Strip.** Month names in a centred row, 2px apart. Each month is at least
   48px wide and 28px high, `--radius-sm`, 13px `--color-textSecondary`. A
   year label (11px semibold, `--color-textTertiary`) sits where the year
   changes.
4. **Current-month marker.** A 4px dot under the month that contains today;
   its name is semibold.
5. **Month-count selector.** In the [titlebar](#titlebar)'s leading slot: calendar icons, one per month shown.

### Variants and sizes

The strip shows as many months as fit. The months currently in the grid are
marked as shown.

### States

| State                          | What changes                                                    | Notes                                              |
| ------------------------------ | --------------------------------------------------------------- | -------------------------------------------------- |
| Month default                  | `--color-textSecondary`                                         |                                                    |
| Month hover                    | `--color-backgroundHover`                                       |                                                    |
| Month shown in the grid        | `--color-accentSubtle` fill, `--color-accentSubtleText`, medium | Two or more adjacent months when several are shown |
| Month containing today         | Semibold with the dot                                           | Independent of being shown                         |
| Month before the budget starts | `--color-textDisabled`, not selectable                          |                                                    |
| Focus-visible                  | 2px `--color-focusRing`, 2px offset                             |                                                    |

### Keyboard and focus

| Key                                  | Result                                             |
| ------------------------------------ | -------------------------------------------------- |
| Left, Right (focus outside the grid) | Previous, next month (existing)                    |
| 0 (focus outside the grid)           | The current month (existing)                       |
| Tab                                  | Today, previous, the strip (one stop), next        |
| Left, Right (focus in the strip)     | Move between months; Enter shows the focused month |

Inside the budget grid these keys belong to the grid
([04, flow G](../04-interaction-specs.md#g-budget-amounts)).

### Touch

On the narrow layout the strip is replaced by the month switcher in the top
bar: previous and next chevrons either side of the month name, each 44px.
Tapping the name opens the month menu sheet. "Today" appears at the trailing
end only when another month is shown.

### Accessibility

- `group` named "Months". Each month is a button with its full name
  ("December 2026") and `aria-pressed` when shown; the month containing today
  has `aria-current="date"`.
- The dot is decorative; "current month" is in the accessible name.

### Mockups

- [desktop/budget.html#default](../mockups/desktop/budget.html#default)
- [mobile/budget.html#default](../mockups/mobile/budget.html#default)
- [mobile/budget.html#month-menu](../mockups/mobile/budget.html#month-menu)

## Settings sub-navigation

The second-level navigation inside Settings on desktop. It also holds the
pages that are hidden from the sidebar by default (Payees, Tags, Rules, Bank
Sync), so they have one stable home.

### Anatomy

1. **Layout.** Two columns under the page title: the sub-navigation (180px)
   and the page (the rest), 24px apart.
2. **Items.** A vertical list, 2px apart. Each is 28px high, `--radius-sm`,
   8px side padding, 13px medium, `--color-text`. Order: General, Payees,
   Tags, Rules, Bank Sync, Advanced, Experimental.

### Variants and sizes

One size. On the narrow layout it is replaced by the Settings index list and
the [More sheet](#more-sheet).

### States

| State         | What changes                                            | Notes                 |
| ------------- | ------------------------------------------------------- | --------------------- |
| Default       | Transparent                                             |                       |
| Hover         | `--color-backgroundHover`                               |                       |
| Current       | `--color-accentSubtle` fill, `--color-accentSubtleText` | `aria-current="page"` |
| Focus-visible | 2px `--color-focusRing`, inset                          |                       |

### Keyboard and focus

Each item is a tab stop (there are seven). Enter opens the page; focus stays
on the item and the next Tab enters the page. A page that is also pinned to
the sidebar is current in both places.

### Touch

See [More sheet](#more-sheet).

### Accessibility

`nav` named "Settings". Items are links.

### Mockups

- [desktop/settings.html#default](../mockups/desktop/settings.html#default)
- [desktop/payees.html#default](../mockups/desktop/payees.html#default)
- [desktop/rules.html](../mockups/desktop/rules.html)

## Mobile tab bar

The fixed bar at the bottom of the narrow layout. It replaces today's
six-item navigation that is dragged up and hides on scroll.

### Anatomy

1. **Bar.** `--color-backgroundRaised` with a 1px `--color-border` top line.
   56px high (`--tabbar-height`) plus the bottom safe-area inset. Padding 6px
   8px 0.
2. **Five fixed slots** of equal width, in this order: **Budget**,
   **Accounts**, **Add**, **Reports**, **More**.
3. **Tab.** A 24px icon over an 11/14 medium label, 2px apart, in a 48px high
   target, `--color-textSecondary`.
4. **Add button.** In the centre slot: a 56 by 44px pill, `--color-accent`,
   with a 24px plus icon in `--color-accentContrast`. It has no text label; its
   accessible name is "Add transaction".

The slots never change order, count or meaning.

### Variants and sizes

| Screen                                                                                                      | Tab bar                                                           |
| ----------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------- |
| Top-level tabs (Budget, Accounts, Reports)                                                                  | Shown                                                             |
| List screens pushed from a tab or from More (an account's transactions, Schedules, Payees, Rules, Settings) | Shown, with the originating tab current                           |
| Sheets (add or edit a transaction, pickers, menus)                                                          | Covered by the sheet                                              |
| Editor pages (schedule, rule, payee)                                                                        | Hidden; a pinned footer holds the one primary button              |
| Selection mode                                                                                              | Replaced, in the same position and height, by the bulk action bar |
| Reconcile mode                                                                                              | Replaced, in the same position, by the reconcile actions          |
| System keyboard up                                                                                          | Hidden behind the keyboard                                        |

### States

| State       | What changes                                                   | Notes                                                                                           |
| ----------- | -------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| Tab default | `--color-textSecondary`                                        |                                                                                                 |
| Tab current | Icon and label in `--color-accentText`                         | Label stays; colour is not the only cue because the current screen's title matches              |
| Tab pressed | Icon and label at 70% opacity for `--duration-instant`         |                                                                                                 |
| Add pressed | `--color-accentActive`                                         |                                                                                                 |
| More open   | The More tab is current while its sheet is open                |                                                                                                 |
| Badge       | A 6px `--color-accent` dot at the icon's top right             | Only for something that needs action today: a due schedule on More. Never a count, never on Add |
| Scrolling   | Unchanged. The bar does not hide, shrink or become translucent |                                                                                                 |

### Keyboard and focus

With a hardware keyboard the tab bar is last in the tab order; each slot is a
stop and Enter activates it. Focus shows the 2px ring.

### Touch

- Each slot is a target at least 64px wide and 48px high.
- Tapping the current tab scrolls its screen to the top; tapping it again at
  the top does nothing.
- Tapping a tab while on a pushed screen of that tab returns to the tab's
  first screen.
- **Add** opens the new-transaction sheet from anywhere. On an account's
  transaction list it prefills that account
  ([04, 1.6](../04-interaction-specs.md#16-defaults)).
- **More** opens the [More sheet](#more-sheet); it does not push a page.
- Toasts sit 12px above the bar and never cover it.
- The bar's background extends to the bottom edge; the home indicator sits
  over it.

### Accessibility

- `nav` named "Main". The current tab has `aria-current="page"`.
- Add is a `button` named "Add transaction"; More is a `button` with
  `aria-haspopup="dialog"`.
- Labels are always shown; there is no icon-only tab.
- Contrast pairs relied on: `textSecondary` and `accentText` on
  `backgroundRaised`; `accentContrast` on `accent`.

### Mockups

- [mobile/budget.html#default](../mockups/mobile/budget.html#default)
- [mobile/account.html#accounts](../mockups/mobile/account.html#accounts)
- [mobile/account.html#transactions](../mockups/mobile/account.html#transactions) (kept on a pushed list)
- [mobile/account.html#select](../mockups/mobile/account.html#select) (replaced by the action bar)
- [mobile/transaction-entry.html#fast-path](../mockups/mobile/transaction-entry.html#fast-path) (Add)

## Mobile top bar and large title

The top of every narrow-layout screen. It is a neutral surface; the purple
header is retired so that purple keeps meaning "primary action".

### Anatomy

1. **Status bar area.** The top safe-area inset, same surface as the screen.
2. **Top bar.** 44px high, `--color-backgroundPage`, padding 0 4px.
   - **Leading side** (at least 88px wide). Back: a chevron and the parent
     screen's name ("Accounts"), 16px `--color-accentText`, in a 44px high
     target. Long parent names shorten to "Back".
   - **Title.** Centred, 16px semibold, truncating.
   - **Trailing side** (at least 88px wide). At most one action: More (⋯),
     the sync button, "Today", or a text action. It is never the screen's
     primary action.
3. **Large title** (top-level tabs only). Under the bar's row, 28/34
   semibold, -0.02em, padding 4px 16px 12px. The top bar's centred title is
   empty while the large title is on screen and fades in when it has scrolled
   away.
4. **Search field** (list screens). Under the title, full width with 12px
   or 16px side margins, 44px high.
5. **Divider.** None at rest. A 1px `--color-border` line appears under the
   bar once content has scrolled beneath it.

### Variants and sizes

| Screen         | Leading                                                | Title                                                                 | Trailing                                                   |
| -------------- | ------------------------------------------------------ | --------------------------------------------------------------------- | ---------------------------------------------------------- |
| Top-level tab  | Empty                                                  | Large title ("Accounts"); Budget uses the month switcher as its title | Sync button; "Today" on Budget when another month is shown |
| Pushed screen  | Back with the parent's name                            | Screen name                                                           | More, or empty                                             |
| Editor page    | Back                                                   | "Edit schedule"                                                       | More (holds Delete and secondary actions)                  |
| Selection mode | Cancel                                                 | "3 selected"                                                          | Empty                                                      |
| Reconcile mode | Back is replaced by nothing; Exit is in the bottom bar | Account name                                                          | Empty                                                      |

Sheets have their own header ([Mobile sheet](overlays.md#mobile-sheet)).

### States

| State           | What changes                                                                  | Notes                                |
| --------------- | ----------------------------------------------------------------------------- | ------------------------------------ |
| At rest         | No divider                                                                    |                                      |
| Scrolled        | 1px `--color-border` bottom line; on top-level tabs the centred title appears | The bar itself does not move or hide |
| Action pressed  | 70% opacity for `--duration-instant`                                          |                                      |
| Action disabled | `--color-textDisabled`                                                        |                                      |

### Keyboard and focus

With a hardware keyboard: Back is the first tab stop, then the trailing
action, then the content. Escape goes back one screen when nothing else is
open.

### Touch

- Back and the trailing action are 44px high targets at the screen edges.
- Swipe right from the left edge goes back ([Back and close rules](#back-and-close-rules)).
- The bar's surface extends up under the status bar.

### Accessibility

- The title (large or centred) is the screen's `h1`.
- Back's name includes the destination ("Back to Accounts").
- An icon-only trailing action has a name ("More actions", "Sync").

### Mockups

- [mobile/account.html#accounts](../mockups/mobile/account.html#accounts) (large title)
- [mobile/account.html#transactions](../mockups/mobile/account.html#transactions) (pushed screen)
- [mobile/budget.html#default](../mockups/mobile/budget.html#default) (month switcher as title)
- [mobile/schedules.html#editor](../mockups/mobile/schedules.html#editor)
- [mobile/account.html#select](../mockups/mobile/account.html#select)

## More sheet

The sheet behind the fifth tab. It holds the destinations that are not tabs,
so each is two taps from anywhere.

### Anatomy

1. **Sheet.** A content-height [mobile sheet](overlays.md#mobile-sheet)
   titled "More", with Close at the trailing end of its header.
2. **Rows.** 52px, in this fixed order: **Schedules**, **Payees**, **Rules**,
   **Tags**, **Bank Sync**, **Settings**. Each has a 20px icon in a 32px
   tile, the name (16px), a short status on the right in
   `--color-textSecondary` ("1 due soon", "42", "Not set up") and a chevron.

### Variants and sizes

One. The order and content do not change with use.

### States

| State                              | What changes                                        | Notes                                                             |
| ---------------------------------- | --------------------------------------------------- | ----------------------------------------------------------------- |
| Row pressed                        | `--color-backgroundActive`                          |                                                                   |
| Row for the section the user is in | `--color-accentSubtle` fill                         | For example Payees, when the sheet is opened from the Payees list |
| Status needing attention           | The status text in `--color-warningText` with a dot | The same condition that puts a badge on the More tab              |

### Keyboard and focus

As [Mobile sheet](overlays.md#mobile-sheet). Rows are tab stops; Enter opens.

### Touch

- Opens from the More tab. Closes by swiping down, tapping outside or Close.
- Tapping a row closes the sheet and pushes that screen. Its Back button
  reads "More" and reopens the sheet over the screen the user came from.
- The pushed screen keeps the tab bar with More as the current tab.

### Accessibility

`dialog` named "More"; the rows are links in a `list`. A row is announced
with its status ("Schedules, 1 due soon").

### Mockups

- [mobile/settings.html#more](../mockups/mobile/settings.html#more)
- [mobile/settings.html#index](../mockups/mobile/settings.html#index)

## Back and close rules

One rule for leaving every kind of screen, so the way out is always in the
same place. This is a set of rules, not a visual component, so some sections
below are short.

### Anatomy

| Surface                                  | Way out                            | Position                              |
| ---------------------------------------- | ---------------------------------- | ------------------------------------- |
| Pushed screen                            | **Back** (chevron and parent name) | Top left                              |
| Step inside a sheet                      | **Back** (chevron and "Back")      | Top left of the sheet header          |
| Sheet that edits or creates              | **Cancel**                         | Top left of the sheet header          |
| Sheet that only shows a menu or options  | **Close**                          | Top right of the sheet header         |
| Selection mode                           | **Cancel**                         | Top left                              |
| Reconcile mode                           | **Exit**                           | Leading side of the bottom action bar |
| Desktop in-place editor, popover, dialog | Escape, and a Cancel button        | Cancel before the primary button      |

### Variants and sizes

Back and Cancel never appear together. A sheet with steps shows Cancel on its
first step and Back on later steps.

### States

| State                                 | Result                                                                                    |
| ------------------------------------- | ----------------------------------------------------------------------------------------- |
| Leaving with nothing changed          | Leaves at once                                                                            |
| Leaving an editor or sheet with edits | Leaves at once and shows a "Restore" toast for 10 seconds. No "Discard changes?" question |
| Leaving while a save is in progress   | The save completes; the toast reports it                                                  |

### Keyboard and focus

Escape follows the ladder in [04, 1.1](../04-interaction-specs.md#11-keys):
close the list, restore the field, then leave. Focus returns to the control
or row that opened the surface.

### Touch

| Gesture                                   | Result                                                                           | Tap alternative |
| ----------------------------------------- | -------------------------------------------------------------------------------- | --------------- |
| Swipe right from the left screen edge     | Back one screen, or one step inside a sheet                                      | Back            |
| Swipe down on a sheet's grabber or header | Close the sheet (same as Cancel or Close)                                        | Cancel or Close |
| Tap the scrim                             | Close the sheet                                                                  | The same        |
| Android system back                       | Back one level: close the keyboard, then a step, then the sheet, then the screen | Back            |

The primary action is never placed next to the way out. Save, Done and Lock
are at the bottom; Back and Cancel are at the top.

### Accessibility

Back, Cancel and Close are buttons with those names. The screen-reader
"escape" gesture (two-finger scrub on iOS) performs the same action.

### Mockups

- [mobile/transaction-entry.html#next-chain](../mockups/mobile/transaction-entry.html#next-chain) (Cancel, then Back on steps)
- [mobile/transaction-entry.html#edit](../mockups/mobile/transaction-entry.html#edit) (close with changes, Restore toast)
- [mobile/account.html#account-menu](../mockups/mobile/account.html#account-menu) (Close)
- [desktop/transaction-entry.html#cancel](../mockups/desktop/transaction-entry.html#cancel)

## Sync status indicator

Shows whether the budget is saved and in step with the server, and starts a
sync. The existing states and wording are kept.

### Anatomy

1. **Sidebar line** (desktop). Under the budget name: a 12px icon and the
   status in 11px `--color-sidebarTextSecondary`, for example "Synced 2 min
   ago".
2. **Titlebar button** (desktop). A 28px icon button with the sync icon;
   tooltip "Sync" with `Ctrl/Cmd+S`.
3. **Top bar button** (mobile). A 44px icon button in the trailing slot of
   top-level tabs.
4. **Pull-to-refresh label** (mobile). A spinner and "Syncing…" under the
   header while a pulled sync runs.

### Variants and sizes

| Status (existing wording)             | Icon                  | Colour                 |
| ------------------------------------- | --------------------- | ---------------------- |
| Synced                                | Check in a cloud      | `sidebarTextSecondary` |
| Syncing…                              | Sync arrows, rotating | `sidebarTextSecondary` |
| Offline                               | Cloud with a slash    | `warningText`          |
| Sync error                            | Alert                 | `errorText`            |
| Local only, Local file, Sync disabled | Device                | `sidebarTextSecondary` |

### States

| State                          | What changes                                                                                                  | Notes                                                    |
| ------------------------------ | ------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------- |
| Idle                           | Status text with the time since the last sync                                                                 |                                                          |
| Syncing                        | The icon rotates (a static icon with reduced motion); the text reads "Syncing…"                               | Input is never blocked while syncing                     |
| Offline                        | Warning colour and the word "Offline"; saving still works and a toast says the change is saved on this device |                                                          |
| Error                          | Error colour, "Sync error", and an error [banner](overlays.md#banner) on the page with what to do             | The indicator alone is never the only report of an error |
| Hover, focus, pressed (button) | Ghost button states from [actions.md](actions.md)                                                             |                                                          |

### Keyboard and focus

| Key                          | Result              |
| ---------------------------- | ------------------- |
| Ctrl/Cmd+S                   | Sync now (existing) |
| Enter or Space on the button | Sync now            |

Starting a sync does not move focus.

### Touch

- The top bar button is a 44px target.
- Pull down on any list to sync; the button is the tap alternative.

### Accessibility

- The status text is a polite `status` region. It announces changes of
  state ("Syncing", "Synced", "Offline"), not the passing of time.
- The button's name includes the state: "Sync. Last synced 2 minutes ago".
- State is always a word and an icon, with colour as reinforcement.

### Mockups

- [desktop/account.html#default](../mockups/desktop/account.html#default) (sidebar line and titlebar button)
- [mobile/account.html#sync](../mockups/mobile/account.html#sync)
- [mobile/transaction-entry.html#errors](../mockups/mobile/transaction-entry.html#errors) (saved offline)
