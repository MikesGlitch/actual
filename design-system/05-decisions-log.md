# Decisions log

What the refresh keeps, what it changes and why, and what it deliberately
leaves alone. The last section lists behaviour changes that would help but are
outside a design refresh; none of them is designed into the mockups.

## 1. Kept

| Kept                                                                                                                                                                | Why                                                                                                                              |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| The primary purple (`#8719e0`) as the one accent                                                                                                                    | It is the identity of the product. Everything else was free to change                                                            |
| Inter with tabular figures for every number                                                                                                                         | Columns of money line up; the app already ships it                                                                               |
| Desktop density: 32px table rows, 13px table text, 28px controls                                                                                                    | People keep long registers and whole budgets on one screen. A roomier default would cost rows per screen for every existing user |
| Three themes (Light, Dark, Midnight) plus System default                                                                                                            | Shipped today and used                                                                                                           |
| Token architecture: palette → about 20 foundation tokens → component tokens, exposed as `--color-*`                                                                 | It is sound, and it keeps custom themes possible. Only the values and a few names change                                         |
| Editing in place in tables, new transaction row at the top of the register                                                                                          | Already the fastest pattern; it matches the "edit where you read" principle                                                      |
| Every existing keyboard shortcut and its meaning                                                                                                                    | Muscle memory. New shortcuts are additions only                                                                                  |
| The fastest add-transaction path (`T`, Tab, payee, Tab, Tab, category, Tab, amount, Enter)                                                                          | It is 6 keys today and cannot be shortened without making field order unpredictable                                              |
| Autocompletes open on focus; rules fill the category; arithmetic in amount fields                                                                                   | Good behaviour that only needed clearer feedback                                                                                 |
| Budget layout: months side by side, groups, a summary card per month, cell menus as popovers                                                                        | Familiar and efficient. Only hierarchy and cell behaviour were tuned                                                             |
| The reconcile flow: enter the bank balance, tick, lock                                                                                                              | The flow is right; it lacked labels, focus handling and keyboard support                                                         |
| Sidebar structure and order; Payees, Rules, Tags and Bank Sync living under Settings unless pinned                                                                  | Navigation structure is fixed by the brief                                                                                       |
| Mobile: bottom navigation, sheets for short tasks, amounts that fill from the cents, swipe-to-delete with undo on schedules, rules and payees, long-press to select | Already native in feel. The refresh applies them everywhere instead of in some places                                            |
| Plain numbers without a currency symbol, privacy mode, sentence case in the interface                                                                               | Existing conventions that work                                                                                                   |

## 2. Changed, and why

### Colour

| Change                                                                                             | Why                                                                                                                                                                |
| -------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Navy and gray neutrals replaced by one "ink" ramp (a neutral with a slight purple tint, 19 steps)  | Navy is not the identity (user direction). One ramp that leans toward the accent makes purple feel native and removes the navy/gray mix and the off-ramp `#272630` |
| Light theme sidebar is white instead of dark navy                                                  | With navy gone a dark slab has no reason. A light sidebar lets the purple selection and the red of negative balances carry the meaning                             |
| One elevation rule in every theme: the page is furthest back and surfaces get lighter as they rise | Midnight inverted this today, and tables, cards and menus did not share a rule                                                                                     |
| Dark is a soft charcoal; Midnight is true black                                                    | Gives the two dark themes distinct purposes (comfort, OLED)                                                                                                        |
| Secondary and tertiary text darkened; all text is at least 4.5:1                                   | Today secondary text is 4.28:1 on white and 3.61:1 on the page, tertiary 2.15:1                                                                                    |
| Control borders are at least 3:1 (`borderControl`)                                                 | Today inputs are bounded by a 2.15:1 line, which fails WCAG 1.4.11                                                                                                 |
| Autocomplete and menu surfaces use the raised surface of the current theme                         | Today autocomplete menus are always dark, even in the light theme, which reads as a different product                                                              |
| Positive amounts are green only where the sign is the message; only negatives are red              | Fewer coloured numbers means the ones that are coloured get noticed                                                                                                |
| Charts use a validated 7-colour categorical order per theme, with "Other" in neutral               | The current chart colours were not checked for colour-vision deficiency. See `tokens/tokens.json`                                                                  |
| Mobile top bar is a neutral surface instead of purple                                              | Follows "one purple": the accent marks the current thing and the primary action, not chrome                                                                        |

### Typography, spacing and shape

| Change                                                                                | Why                                                                                        |
| ------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| One type scale (11, 12, 13, 14, 16, 18, 22, 28, 40) and three weights (400, 500, 600) | Today sizes and weights are set ad hoc per component                                       |
| A 4px spacing scale and named control heights (24, 28, 32, 40, 44, 52)                | Replaces one-off paddings; touch sizes become part of the system instead of overrides      |
| Radii 4, 6, 8, 12, 16 and pill, chosen by size of the thing                           | Today 4 and 6 are mixed without a rule                                                     |
| Schedules rows 43px → 32px on desktop                                                 | Same density as every other table                                                          |
| Mobile body text 16px, list rows 52px, transaction rows 60px, minimum target 44px     | Today the mobile budget shrinks numbers as far as 6px to fit, and several targets are 40px |

### Focus and feedback

| Change                                                                                     | Why                                                                                                                                  |
| ------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------ |
| One focus indicator: a 2px ring in `focusRing`, on every focusable element, in every theme | Measured today: inputs show a 1px purple shadow, buttons and checkbox cells the browser's blue outline, and the table itself nothing |
| A visible cell cursor in tables                                                            | Makes keyboard position obvious and allows keyboard-only editing                                                                     |
| Saved rows flash; the new-row strip confirms "Added Kroger, 86.42 · Undo"                  | Fast entry needs proof that the last thing was saved, without a dialog or a distant toast                                            |
| Errors appear on the field, in words, and move focus there                                 | Today an unreadable amount silently reverts                                                                                          |
| Key hints are shown where the keys work (new-row strip, list footers, buttons)             | Shortcuts that are not shown are not learned                                                                                         |

### Desktop interaction

Details and counts are in [04-interaction-specs.md](04-interaction-specs.md).

| Change                                                                                                         | Why                                                                                                                                                                                                                 |
| -------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Enter accepts an autocomplete or date **and** commits, in one press                                            | Today it takes two. This halves the keys for categorising a column                                                                                                                                                  |
| Tab accepts the highlighted match everywhere                                                                   | Today it does in the transaction table but not in the schedule form, where Tab leaves the field empty                                                                                                               |
| "Create payee" moved to the end of the list; highlighted only when nothing matches                             | Today it is drawn first while the first match is the one Enter accepts                                                                                                                                              |
| The date calendar opens on a click or a stepping key, not on focus                                             | Today it opens on focus, so after every save it covers the rows under the new row, including the one just added, and costs an extra Enter or Escape                                                                 |
| Tab from the last cell of the new row saves and starts the next row; Add comes before Cancel                   | Today Tab reaches Cancel first, then Add                                                                                                                                                                            |
| A new row with nothing entered is never saved                                                                  | Today two presses of Enter on an untouched row save an empty 0.00 transaction                                                                                                                                       |
| One Escape ladder everywhere: close list, restore field and leave edit mode, close editor                      | Measured today: in Notes one Escape discards the whole new row; in Payment it never closes the row; in existing rows and in payee names it restores the text but stays in the field, so the next typing is appended |
| Each table is one tab stop with an arrow-key cursor                                                            | Today the transaction table is 43 Tab presses from page load and budget cells cannot be reached by keyboard at all                                                                                                  |
| Delete acts at once with an Undo toast                                                                         | The brief asks for undo over "are you sure". Today every delete confirms, and reconciled rows confirm twice                                                                                                         |
| Ctrl/Cmd+Z works while a pristine field has focus                                                              | Today undo is ignored whenever an input is focused, which is exactly when an entry mistake is noticed                                                                                                               |
| Bulk edits open a popover on the selection bar instead of a modal                                              | Keeps the selected rows in view; same keys                                                                                                                                                                          |
| Date field gains `T`, `+`, `−`                                                                                 | The most common date changes become one key                                                                                                                                                                         |
| Split amounts gain `=`; Distribute and remove are reachable with Tab                                           | Today these are mouse-only                                                                                                                                                                                          |
| Budget cells can be reached and edited from the keyboard; Tab follows reading order                            | Today a click is required to start, and Tab duplicates Enter                                                                                                                                                        |
| Reconcile: labelled button, focus lands on the first uncleared row, Enter ticks and advances, Ctrl+Enter locks | Today the entry point is an unlabelled padlock and ticking is mouse-only                                                                                                                                            |
| Schedule and rule editors open in place in the list instead of in modals; Enter or Ctrl+Enter saves            | "Edit where you read". The schedule modal has no Enter-to-save today                                                                                                                                                |
| Rule editor: Enter moves to the next empty value; a new rule opens with focus in the first value               | A simple rule becomes 4 keys and no clicks                                                                                                                                                                          |
| Reconcile button has a text label                                                                              | An icon-only padlock was the single entry point to a core flow                                                                                                                                                      |

### Mobile

| Change                                                                                                                                                                                                                                                  | Why                                                                                                                                                                                                                                                 |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| The navigation bar (three tabs, with a second row revealed by dragging it up) becomes a fixed tab bar: Budget, Accounts, Add, Reports, More. It does not hide on scroll and stays on account pages                                                      | Same destinations, native presentation. The second row is easy to miss, and the bar is absent on account pages today. Add is always in the same place, which is what muscle memory needs                                                            |
| Add transaction is a full-height sheet that starts on the amount with an in-app keypad                                                                                                                                                                  | Meets the brief's "one-handed, a few taps, starting from the amount". It also removes the iOS problem that a web page cannot focus a field and raise the keyboard by itself                                                                         |
| The in-app keypad (today the experimental `mobileCalculator`) becomes the standard amount input                                                                                                                                                         | Same layout on both platforms, instant, includes + and −, and the forward key replaces a separate confirm tap                                                                                                                                       |
| Pickers are steps in the same sheet and chain: amount → payee → category → Save                                                                                                                                                                         | Today each picker returns to the form and each field needs its own tap                                                                                                                                                                              |
| Five suggested payees on the form                                                                                                                                                                                                                       | The common case becomes amount + 2 taps                                                                                                                                                                                                             |
| "Save and add another"                                                                                                                                                                                                                                  | Consecutive entry was not possible without leaving and re-entering the screen                                                                                                                                                                       |
| The rule that one field must be finished before another can be opened is removed                                                                                                                                                                        | It blocks correcting a field out of order                                                                                                                                                                                                           |
| Save with a zero amount asks for the amount                                                                                                                                                                                                             | Today a 0.00 transaction can be saved without touching the amount                                                                                                                                                                                   |
| Budget amount sheet opens with the amount active; "Next" moves to the next category                                                                                                                                                                     | Budgeting a month is a run of amounts, not a set of separate visits                                                                                                                                                                                 |
| Budget rows are 52px with 14px numbers; each of the three numbers is its own 44px target                                                                                                                                                                | Replaces text that shrinks to fit                                                                                                                                                                                                                   |
| Transactions get swipe actions (Cleared, Delete)                                                                                                                                                                                                        | Consistent with schedules, rules and payees, which already swipe                                                                                                                                                                                    |
| Delete acts at once with Undo                                                                                                                                                                                                                           | Same rule as desktop. Today mobile asks "Are you sure you want to delete the transaction?"                                                                                                                                                          |
| Reconcile: a cleared toggle on each row, primary action anchored at the bottom                                                                                                                                                                          | Today a transaction must be opened or selected to mark it cleared, and the action sits in the banner at the top                                                                                                                                     |
| Schedule and rule editors are grouped rows with a bottom Save, instead of the desktop forms                                                                                                                                                             | The desktop forms are not designed for touch                                                                                                                                                                                                        |
| Pinch zoom is allowed                                                                                                                                                                                                                                   | `user-scalable=no` fails WCAG 1.4.4 for some users                                                                                                                                                                                                  |
| Tap alternatives for gestures: "Select transactions" in the account menu (long-press), "Delete schedule" as the last row of a schedule's edit screen (swipe), "Move up" / "Move down" (drag to reorder), a sync button in the top bar (pull to refresh) | Gestures need a visible second route (WCAG 2.5.7 for dragging; long-press, swipe and pull are easy to miss). No new capability, only another way to start an existing one. The mockups show the first two; the other two are in the component specs |

### Confirmations after the change

| Action                                                         | Today                             | Refresh                                |
| -------------------------------------------------------------- | --------------------------------- | -------------------------------------- |
| Delete a transaction                                           | Confirm                           | Undo                                   |
| Delete a reconciled transaction                                | Confirm twice                     | Confirm once                           |
| Edit a reconciled transaction's amount, payee, account or date | Confirm                           | Confirm (kept)                         |
| Delete a schedule, rule or payee                               | Immediate (mobile swipe has undo) | Undo everywhere                        |
| Delete a rule from its edit screen on the phone                | Confirm                           | Undo                                   |
| Merge payees                                                   | Confirm                           | Confirm (kept)                         |
| Delete a category that has transactions                        | Asks for a transfer category      | Kept, as an anchored popover           |
| Close an account                                               | Its own form                      | Kept                                   |
| Reset cache, repair transactions, reset sync                   | Immediate                         | Immediate (unchanged; see suggestions) |

## 3. Departures that reviewers should look at first

These go furthest beyond a restyle. Each keeps the same features, data and
destinations, but changes how they are presented. If any is unwelcome, the
fallback is noted.

1. **Mobile tab bar and More sheet.** The More sheet lists Schedules and
   Settings, and also Payees, Rules, Tags and Bank Sync, which today are
   reached through Settings. Fallback: keep the current bar, restyled, with a
   centre Add button; or keep More to Schedules and Settings only.
2. **Mobile add-transaction sheet with chained steps.** Fallback: keep the
   full page and today's field order, but adopt the keypad, the suggested
   payees and the bottom Save bar.
3. **In-place editors for schedules and rules on desktop.** Fallback: keep the
   modals, apply the same field order and keys, add Enter and Ctrl+Enter to
   save.
4. **Enter in the new-transaction row accepts a pending choice and moves on,
   instead of staying.** This changes what a second Enter does. Fallback: keep
   today's behaviour in the new row and apply the one-press rule only to
   existing rows.
5. **Budget Tab order.** Tab today means "down". Fallback: keep Tab as down.
6. **Delete without confirmation.** Depends on undo being reliable for every
   deleted entity. Where it is not, keep the confirmation.

## 4. Open questions

- **In-app keypad and assistive technology.** The keypad must be real buttons
  with names, work with VoiceOver, TalkBack and switch control, and leave the
  field usable from a hardware keyboard. If that cannot be met on a platform,
  fall back to `inputmode="decimal"` there.
- **Single-letter shortcuts and WCAG 2.1.4.** The app already has many (`T`,
  `F`, `D`, `C` …) and the refresh adds `N` on two pages. They are only active
  when no text field has focus, but 2.1.4 also asks for a way to turn them off
  or remap them. That is a setting, so it is listed under suggestions.
- **The `0` shortcut on the budget.** It keeps meaning "current month" outside
  the grid. Inside the grid a digit starts an amount. If that proves
  confusing, move "current month" to a key that is not a digit.
- **Long rules in the in-place editor.** A rule with many conditions makes a
  tall panel. The panel scrolls inside the list and keeps its Save bar
  pinned; on narrow windows it should take the full content width.
- **Undo for budget amounts on desktop.** In the measured build Ctrl+Z did
  not undo a budget edit on desktop (mobile shows an Undo toast for the same
  change). The budget mockups rely on undo; if it is not available there,
  that needs fixing first.
- **Suggested payees.** "Most used" needs a definition (suggested: most
  frequent in the last 90 days, for the current account). The data exists;
  the ranking is a product decision.

## 5. Suggestions outside this refresh

Behaviour, feature or setting changes. Not designed into the mockups.

| Suggestion                                                                                                       | Why it would help                                                                                                                       |
| ---------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| A density setting (compact, default, comfortable) for desktop tables                                             | The tokens already separate row height from type size, so this would be cheap. Newcomers get room, heavy users keep density             |
| A setting to turn off or remap single-letter shortcuts                                                           | Closes WCAG 2.1.4                                                                                                                       |
| Date parsing: a lone day number means that day of the current month; a date without a year means the nearest one | Fewer characters for the most typed dates                                                                                               |
| Create a new payee only when its transaction is saved                                                            | Today typing an unknown name and pressing Tab creates the payee at once, even if the row is then cancelled                              |
| A shortcut to start reconciling                                                                                  | The only step of the reconcile flow that still needs the pointer                                                                        |
| Make payee merge undoable                                                                                        | Its confirmation could then go, like the others                                                                                         |
| Ask before Reset sync, for example by typing a word                                                              | It replaces the server copy, cannot be undone and runs on one click today. The mockup only sets it apart and spells out the consequence |
| Skip, Post transaction and Find schedules on the phone                                                           | They exist on desktop only. Swipe actions on a schedule row would be the natural place                                                  |
| Exact values on the phone's charts by touch                                                                      | The phone shows no chart tooltip today. The mockups list the values under the chart instead                                             |
| Favourite, merge and category learning for payees on the phone                                                   | Desktop only today; the phone can rename, delete and open rules                                                                         |
| Undo for "Lock transactions" beyond the toast                                                                    | Locking is easy to do one statement too early                                                                                           |
| Remember the last used type (expense or income) per payee on mobile                                              | Salary payees would open as income                                                                                                      |
| Transaction search from the mobile Accounts tab across all accounts                                              | Search today is per account list                                                                                                        |
| Show the rule that filled a category, with a link to edit it                                                     | The rule icon tells users that a rule acted; the next question is "which one"                                                           |
| Let the sidebar pin any page, including individual reports                                                       | Navigation structure is fixed for this refresh                                                                                          |
| A first-run checklist (add an account, add a transaction, budget it)                                             | The empty states in the mockups each point at one next step; a checklist would connect them                                             |
