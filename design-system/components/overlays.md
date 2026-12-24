# Overlays and feedback

Popovers, menus, dialogs, sheets, and everything the app uses to tell the user
what happened: toasts, banners, empty and loading states.

Shared key and focus rules are in
[04-interaction-specs.md](../04-interaction-specs.md), part 1. The Escape
ladder ([04, 1.1](../04-interaction-specs.md#11-keys)) and the focus-return
rule ([04, 1.2](../04-interaction-specs.md#12-focus)) apply to every overlay
here.

Choosing the right one:

| Need                                                       | Use                                                              |
| ---------------------------------------------------------- | ---------------------------------------------------------------- |
| Edit or choose something that belongs to a visible element | [Popover](#popover) on desktop, [sheet](#mobile-sheet) on mobile |
| A list of actions                                          | [Menu](#menu)                                                    |
| Name an icon or show a shortcut                            | [Tooltip](#tooltip)                                              |
| A task with no home on the page (import, account setup)    | [Modal dialog](#modal-dialog)                                    |
| One of the few confirmations that are kept                 | [Anchored confirmation](#anchored-confirmation)                  |
| Say that something happened, with Undo                     | [Toast](#toast-and-notification)                                 |
| Say something about the page that stays true               | [Banner](#banner)                                                |

## Popover

A raised surface anchored to the element it belongs to. It holds a small
form, a picker or a confirmation. It is not modal: the page behind stays
visible and readable.

### Anatomy

1. **Surface.** `--color-backgroundRaised`, `--radius-md`,
   `--shadow-overlay` (which includes a 1px `--color-border` ring so the edge
   holds in dark themes). No arrow.
2. **Position.** 4px from its anchor, leading edges aligned. It flips above
   or aligns to the trailing edge when there is no room, and never covers its
   anchor.
3. **Content.** Menus use 4px padding; forms use 12px or 16px padding with
   12px between fields.
4. **Title** (forms and confirmations). 14px semibold. Supporting text 13px
   `--color-textSecondary`.
5. **Footer hint strip** (optional). As in [Menu](#menu).

### Variants and sizes

| Variant      | Width                                           | Used for                                                  |
| ------------ | ----------------------------------------------- | --------------------------------------------------------- |
| List         | Anchor width, minimum 200, typically 280 to 340 | Autocomplete lists, selects                               |
| Calendar     | 262                                             | Date picker                                               |
| Form         | 280 to 360                                      | Reconcile balance, budget transfer, recurrence, bulk edit |
| Confirmation | 320 to 360                                      | See [Anchored confirmation](#anchored-confirmation)       |

There is no dark-only popover: the always-dark autocomplete menu is retired.

### States

| State          | What changes                                              | Notes                               |
| -------------- | --------------------------------------------------------- | ----------------------------------- |
| Opening        | Fades in and rises 4px over `--duration-fast`             | Input is not gated by the animation |
| Open           | As anatomy; the anchor shows its pressed or editing state |                                     |
| Closing        | Fades over `--duration-fast` with `--ease-in`             |                                     |
| Reduced motion | Appears and disappears with no movement                   |                                     |

### Keyboard and focus

| Key                  | Result                                                                                                                                                             |
| -------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Opening              | A field's own list or calendar leaves focus in the field. A form or confirmation popover takes focus on its first field or default button                          |
| Tab                  | Moves through the popover's controls, then on to the next control on the page, closing the popover and committing a field's pending choice. Focus is never trapped |
| Enter                | In a single-line field: apply and close. Otherwise activates the focused control                                                                                   |
| Escape               | Close the popover without applying; focus returns to the anchor. If a list is open inside the popover, the first Escape closes that list                           |
| Click or tap outside | Closes it. A form popover with edits keeps them only if it was applied                                                                                             |

### Touch

On the narrow layout popovers are replaced by [sheets](#mobile-sheet), so
choices are in thumb reach. On touch screens at desktop width a popover's
rows are at least 32px high.

### Accessibility

- A field's list is a `listbox` owned by its combobox ([inputs.md](inputs.md)).
- A form or confirmation popover is a non-modal `dialog` with
  `aria-labelledby` its title. The page behind is not made inert.
- The anchor has `aria-expanded` and `aria-controls`.
- Contrast pairs relied on: `text`, `textSecondary` and `textTertiary` on
  `backgroundRaised`.

### Mockups

- [desktop/transaction-entry.html#keyboard-entry](../mockups/desktop/transaction-entry.html#keyboard-entry) (payee list)
- [desktop/transaction-entry.html#date](../mockups/desktop/transaction-entry.html#date)
- [desktop/reconcile.html#start](../mockups/desktop/reconcile.html#start)
- [desktop/budget.html#menus](../mockups/desktop/budget.html#menus)
- [desktop/schedules.html#repeat](../mockups/desktop/schedules.html#repeat)
- [desktop/reports.html#range](../mockups/desktop/reports.html#range)

## Menu

A list of actions or options inside a popover (desktop) or a sheet (mobile).

### Anatomy

1. **Container.** A [popover](#popover) with 4px padding, minimum width 200.
2. **Item.** 28px high (`--row-menu`), 8px side padding, `--radius-xs`,
   13px text, 8px gap after a 16px leading icon.
3. **Trailing hint.** Right aligned, 12px `--color-textTertiary`: a key cap,
   a value (the category a payee's rule fills, a category's balance) or both.
4. **Section label.** 11px semibold uppercase with +0.04em tracking,
   `--color-textTertiary`, padding 8px 8px 4px. This is the only uppercase
   text in the system.
5. **Separator.** 1px `--color-border`, full width, 4px above and below.
6. **Match highlight** (in filtered lists). The matched letters are semibold
   and underlined in `--color-accentBorder`.
7. **Footer hint strip.** Full width at the bottom, `--color-backgroundSunken`
   with a 1px `--color-border` top line: key caps with their meaning in 11px
   `--color-textSecondary`, 12px apart. Used on lists where the keys are not
   obvious (autocompletes, date picker, bulk edit).

On mobile a menu is a list of sheet rows: 52px high, 20px side padding, 16px
text, 1px dividers, a 20px leading icon where it helps.

### Variants and sizes

| Variant                            | Difference                                                                                                         |
| ---------------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| Action menu                        | Items run a command and close the menu                                                                             |
| Option list (select, autocomplete) | One item is current and shows a 16px check at the trailing edge; the highlighted item is the one Enter will choose |
| With values                        | Trailing value column, tabular                                                                                     |
| Danger item                        | Text and icon in `--color-errorText`; placed last, after a separator                                               |

### States

| State                               | What changes                                                                                                             | Notes                                                        |
| ----------------------------------- | ------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------ |
| Default                             | Transparent                                                                                                              |                                                              |
| Highlighted (hover or keyboard)     | `--color-backgroundActive`                                                                                               | One item at a time; pointer and keyboard share the highlight |
| Current value                       | Check in `--color-accentText`; when it is also the only cue, fill `--color-accentSubtle` with `--color-accentSubtleText` |                                                              |
| Pressed                             | `--color-backgroundActive`                                                                                               |                                                              |
| Disabled                            | Text `--color-textDisabled`; skipped by the arrows; a tooltip gives the reason                                           |                                                              |
| Empty (filtered list with no match) | "Create payee …" is the highlighted item for payees; other lists show "No matches" in `--color-textTertiary`             |                                                              |

### Keyboard and focus

| Key                                 | Result                                                                                                                                                                    |
| ----------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Opening an action menu              | Focus on the first item                                                                                                                                                   |
| Up, Down                            | Move the highlight; it does not wrap in autocomplete lists and wraps in action menus                                                                                      |
| Home, End                           | First, last item                                                                                                                                                          |
| A letter (action menus and selects) | Jump to the next item starting with it                                                                                                                                    |
| Enter                               | Activate the highlighted item and close. In an autocomplete this also commits and moves on ([04, 1.3](../04-interaction-specs.md#13-autocomplete-payee-category-account)) |
| Space                               | Activate, in action menus                                                                                                                                                 |
| Tab                                 | Autocomplete and select: accept the highlighted item and move to the next field. Action menu: close and move on without acting                                            |
| Escape                              | Close without acting; focus returns to the trigger                                                                                                                        |

### Touch

- Rows are 52px. The sheet's rows fill its width, so the whole row is the
  target.
- The current option shows a check; tapping an option applies it and closes
  the sheet.
- No footer hint strip on mobile.

### Accessibility

- Action menu: `menu` with `menuitem`s; the trigger has `aria-haspopup`.
- Option list: `listbox` with `option`s and `aria-selected` on the current
  one. The highlighted option is tracked with `aria-activedescendant`, so it
  is announced as it changes.
- Section labels are `group` names.
- Key caps in items are exposed with `aria-keyshortcuts`, not read as part of
  the name.

### Mockups

- [desktop/transaction-entry.html#keyboard-entry](../mockups/desktop/transaction-entry.html#keyboard-entry)
- [desktop/transaction-entry.html#edit](../mockups/desktop/transaction-entry.html#edit)
- [desktop/schedules.html#actions](../mockups/desktop/schedules.html#actions)
- [desktop/settings.html#select-open](../mockups/desktop/settings.html#select-open)
- [mobile/account.html#account-menu](../mockups/mobile/account.html#account-menu)
- [mobile/budget.html#month-menu](../mockups/mobile/budget.html#month-menu)

## Tooltip

A short label for an icon-only control, a truncated value or a shortcut. It
never holds an action or anything the user must read to proceed.

### Anatomy

1. **Surface.** `--color-inverseBackground`, `--radius-sm`, padding 4px 8px.
2. **Text.** 12/16 `--color-inverseText`, one line, at most about 40
   characters.
3. **Key cap** (optional). After the text, outlined in `--color-inverseText`
   at 40%.
4. **Position.** 6px from its trigger, centred, flipping to stay on screen.

### Variants and sizes

| Variant           | Content                                        |
| ----------------- | ---------------------------------------------- |
| Name              | "Hide amounts"                                 |
| Name and shortcut | "Clear selection" with the `Esc` key cap       |
| Full value        | The untruncated text of a truncated cell       |
| Reason            | Why a control is disabled                      |
| Result preview    | "= 67.57" under an amount being typed as a sum |

### States

| State                  | What changes                                                              | Notes |
| ---------------------- | ------------------------------------------------------------------------- | ----- |
| Hidden                 |                                                                           |       |
| Shown on hover         | After 500ms; at once when another tooltip was open within the last second |       |
| Shown on focus-visible | At once                                                                   |       |
| Dismissed              | On pointer leave, blur, Escape, or when the trigger is activated          |       |

### Keyboard and focus

Never focusable. Escape hides a visible tooltip without moving focus. When a
popover or list is also open, that Escape press closes it as well, so a
tooltip never adds a level to the Escape ladder.

### Touch

There is no hover on touch. Icon-only controls on the narrow layout are
limited to universally understood ones (back, close, more, search) and every
other action has a text label. A long-press on an icon button shows its
tooltip for two seconds.

### Accessibility

- An icon-only control's name is its `aria-label`; the tooltip repeats it for
  sighted users and is not announced twice.
- A reason or full-value tooltip is tied to its trigger with
  `aria-describedby`.
- It stays visible while the pointer is over it and can be dismissed with
  Escape (WCAG 1.4.13).

### Mockups

- [desktop/transaction-entry.html#edit](../mockups/desktop/transaction-entry.html#edit) (result preview under an amount)
- [desktop/account.html#default](../mockups/desktop/account.html#default) (icon buttons in the titlebar carry tooltips)

## Modal dialog

A centred surface over a scrim that takes the whole screen's attention. In
the refresh it is the exception. Use it only for a task that has no home on
the page and needs several steps or a lot of room: importing or exporting a
file, adding or linking an account, setting up encryption, choosing a budget
file. Editing a transaction, schedule, rule, payee or budget amount never
uses a modal.

### Anatomy

1. **Scrim.** `--color-scrim` over the whole window.
2. **Surface.** `--color-backgroundRaised`, `--radius-lg`, `--shadow-modal`.
3. **Header.** Padding 16px 20px 12px. Title 16/24 semibold. A 28px Close
   icon button at the trailing end.
4. **Body.** Padding 4px 20px 20px. Scrolls when taller than the window minus
   48px; the header and footer stay.
5. **Footer.** Padding 12px 20px, 1px `--color-border` top line,
   `--color-backgroundSunken`. Buttons right aligned, 8px apart: Cancel, then
   the primary action last. A back or secondary action may sit at the left.

### Variants and sizes

| Size   | Width | Used for                                 |
| ------ | ----- | ---------------------------------------- |
| Small  | 400   | A short form (account name, password)    |
| Medium | 560   | Add account, export                      |
| Large  | 880   | Import transactions (file preview table) |

On the narrow layout a modal is presented as a full-height
[sheet](#mobile-sheet).

### States

| State   | What changes                                                                      | Notes                                                           |
| ------- | --------------------------------------------------------------------------------- | --------------------------------------------------------------- |
| Opening | Scrim fades; surface fades and scales from 0.98 over `--duration-base`            |                                                                 |
| Busy    | The primary button shows its loading state; the form stays readable               | The dialog does not close until the work has finished or failed |
| Error   | An error [banner](#banner) at the top of the body, and field errors on the fields |                                                                 |

### Keyboard and focus

| Key                | Result                                                                                                                                   |
| ------------------ | ---------------------------------------------------------------------------------------------------------------------------------------- |
| Opening            | Focus on the first field, or on the primary button when there is no field                                                                |
| Tab, Shift+Tab     | Cycle inside the dialog. This is the one place focus is contained, because a dialog is modal by definition; Escape is always the way out |
| Enter              | In a single-line field: the primary action                                                                                               |
| Ctrl/Cmd+Enter     | The primary action, from anywhere in the dialog                                                                                          |
| Escape             | Close the open list, then restore the field, then close the dialog. Closing a dialog that had edits shows a "Restore" toast              |
| Click on the scrim | Closes it, with the same Restore toast if there were edits                                                                               |

Focus returns to the control that opened the dialog.

### Touch

As a full-height sheet: Cancel top left, the primary action anchored at the
bottom, swipe down to close.

### Accessibility

- `role="dialog"`, `aria-modal="true"`, `aria-labelledby` the title. The page
  behind is inert.
- The Close button's name is "Close".
- Contrast pairs relied on: `text` and `textSecondary` on `backgroundRaised`
  and `backgroundSunken`.

### Mockups

No screen in the mockup set needs a modal; that is the point of the change.
The parts are in the kit (`.modal`, `.modal-head`, `.modal-body`,
`.modal-foot` in [`_shared/kit.css`](../mockups/_shared/kit.css)).

## Anchored confirmation

The form the few remaining confirmations take
([04, 1.7](../04-interaction-specs.md#17-destructive-actions)): a popover
anchored to the thing being changed, never a modal.

### Anatomy

1. **Popover.** [Form popover](#popover), 320 to 360 wide, 16px padding,
   anchored to the row, cell or button the action was started from.
2. **Title.** 14px semibold. It names the consequence in plain words: "This
   transaction is reconciled".
3. **Text.** 13px `--color-textSecondary`. One or two sentences: what will
   change and what cannot be undone.
4. **Input** (only where the action needs an answer). The transfer category
   for a category in use; the typed word for an irreversible reset.
5. **Buttons.** Right aligned: Cancel with its `Esc` key cap, then the
   confirming button with its `Enter` key cap. The confirming button is
   labelled with the action ("Edit anyway", "Merge 3 payees", "Delete and
   move"), never "OK" or "Yes". It uses the danger style when data is
   removed, otherwise the primary style.

### Variants and sizes

| Confirmation                                                       | Anchor                  | Default focus                                                                             |
| ------------------------------------------------------------------ | ----------------------- | ----------------------------------------------------------------------------------------- |
| Edit a reconciled transaction's amount, payee, account or date     | The cell                | Edit anyway                                                                               |
| Delete a reconciled transaction                                    | The row                 | Delete anyway                                                                             |
| Merge payees                                                       | The selection bar       | Merge                                                                                     |
| Delete a category in use                                           | The row                 | The transfer category field; the confirming button is disabled until a category is chosen |
| A bulk action whose selection includes reconciled rows             | The selection bar       | Cancel                                                                                    |
| Close an account                                                   | The account menu button | The first field of the existing close form                                                |
| Reset sync and the other irreversible actions in Advanced settings | The action's button     | The typed-word field; the confirming button is disabled until the word matches            |

### States

| State                      | What changes                                                                      | Notes |
| -------------------------- | --------------------------------------------------------------------------------- | ----- |
| Open                       | The anchor keeps its focus ring or selection so it is clear what is being changed |       |
| Confirming button disabled | Until the required input is given; the reason is the field's label                |       |
| Busy                       | The confirming button shows its loading state                                     |       |

### Keyboard and focus

**The default-focus rule.** Focus starts on the confirming button only when
the popover restates exactly the action the user just asked for, on exactly
the thing they asked it for: they pressed Enter on a reconciled cell, pressed
D on a reconciled row, chose Merge. In those cases one more Enter confirms,
so the kept confirmation costs one key. When the consequence reaches further
than what was asked (a bulk action that happens to include reconciled rows,
anything in Advanced settings), focus starts on Cancel or on the required
input, and confirming takes a deliberate Tab or typed answer.

| Key            | Result                                                                                         |
| -------------- | ---------------------------------------------------------------------------------------------- |
| Enter          | Activates the focused button. With default focus on the confirming button, this confirms       |
| Escape         | Cancel. Focus returns to the anchor: the cell cursor stays where it was, the selection is kept |
| Tab, Shift+Tab | Move between the input, Cancel and the confirming button, then on to the page, which cancels   |
| Click outside  | Cancel                                                                                         |

After confirming, focus follows
[04, 1.2](../04-interaction-specs.md#12-focus): into the cell in edit mode for
"Edit anyway", to the row that took the deleted row's place for a delete, to
the surviving payee for a merge.

### Touch

On the narrow layout the confirmation is a content-height
[sheet](#mobile-sheet) with the confirming button above Cancel, both 52px and
full width. Swipe down or a tap outside cancels.

### Accessibility

- `role="alertdialog"`, non-modal, `aria-labelledby` the title and
  `aria-describedby` the text, so both are read when it opens.
- The confirming button's name is the full action.
- A confirmed action that can still be undone (unlocking for an edit) also
  shows an Undo toast.

### Mockups

- [desktop/reconcile.html#edit-reconciled](../mockups/desktop/reconcile.html#edit-reconciled)
- [desktop/payees.html#merge](../mockups/desktop/payees.html#merge)
- [desktop/budget.html#delete](../mockups/desktop/budget.html#delete)
- [desktop/settings.html#advanced](../mockups/desktop/settings.html#advanced)
- [mobile/reconcile.html#edit-reconciled](../mockups/mobile/reconcile.html#edit-reconciled)
- [mobile/payees.html#select](../mockups/mobile/payees.html#select)

## Mobile sheet

A surface that rises from the bottom edge on the narrow layout. It replaces
popovers, menus, pickers and modals there, so choices and the primary action
are in thumb reach.

### Anatomy

1. **Scrim.** `--color-scrim` over the screen behind, including the tab bar.
2. **Surface.** `--color-backgroundRaised`, top corners `--radius-sheet`
   (16px), `--shadow-sheet`. A full-height sheet that holds grouped lists uses
   `--color-backgroundPage` so the groups read as surfaces.
3. **Grabber.** 36 by 5px, pill radius, `--color-borderStrong`, centred, 6px
   from the top.
4. **Header.** 48px. Leading action (Cancel, Back with a chevron, or empty),
   centred title 16px semibold, optional trailing action (Close, or a
   secondary step such as Split). Each action is a 44px high target in
   `--color-accentText`.
5. **Body.** Sheet rows (52px, see [Menu](#menu)), a form of field rows, an
   amount with the keypad, or a picker list with its search field first.
6. **Bottom zone.** Exactly one of: the in-app keypad (whose forward key is
   the primary action), a footer with the primary button, or nothing for a
   plain menu. Footer: padding 12px 16px, `--color-backgroundRaised`, 1px
   `--color-border` top line, buttons 52px high. The bottom zone is extended
   by the bottom safe-area inset.

### Variants and sizes

| Variant        | Height                                       | Used for                                                                                                                                                                                                                                                    |
| -------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Content height | Fits its content, up to 92% of the screen    | Menus, option lists, confirmations, the budget amount                                                                                                                                                                                                       |
| Full height    | From just under the status bar to the bottom | Add or edit a transaction, pickers with search, anything with the system keyboard                                                                                                                                                                           |
| With steps     | Either                                       | A flow inside one sheet: the header's leading action becomes Back, the title names the step, and the body slides sideways. Steps chain forward without returning to the first step ([04, flow L](../04-interaction-specs.md#l-add-a-transaction-on-mobile)) |

A sheet is never stacked on another sheet. A choice inside a sheet is a step
of that sheet.

### States

| State          | What changes                                                                                               | Notes                                                               |
| -------------- | ---------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------- |
| Opening        | Slides up over `--duration-slow` with `--ease-sheet`; the scrim fades                                      | A key or tap during the transition is handled as if it had finished |
| Dragging       | The sheet follows the finger; the scrim fades in proportion                                                |                                                                     |
| Closing        | 25% faster than opening                                                                                    |                                                                     |
| Keyboard up    | The sheet's bottom zone sits directly above the system keyboard; the focused field is scrolled clear of it |                                                                     |
| Reduced motion | A short fade in place of the slide                                                                         |                                                                     |

### Keyboard and focus

With a hardware keyboard a sheet behaves as a [modal dialog](#modal-dialog):
focus moves into it, Tab cycles inside it, Enter runs the primary action from
a single-line field, and Escape steps back one level (close a list, go back a
step, close the sheet). Focus returns to the row or button that opened it.

### Touch

| Gesture                                   | Result                                                                | Tap alternative               |
| ----------------------------------------- | --------------------------------------------------------------------- | ----------------------------- |
| Swipe down on the grabber or header       | Close (same as Cancel)                                                | Cancel or Close in the header |
| Tap the scrim                             | Close                                                                 | The same                      |
| Swipe right from the left edge, on a step | Back one step                                                         | Back in the header            |
| Scroll inside the body                    | Scrolls the body; at the top, continuing to pull down drags the sheet |                               |

- Closing a sheet that had edits does not ask. A "Restore" toast brings the
  draft back.
- The primary action is always in the bottom zone. The header never holds the
  primary action.
- Top: a full-height sheet stops below the status bar. Bottom: 34px home
  indicator inset under the keypad or footer.

### Accessibility

- `role="dialog"`, `aria-modal="true"`, named by its title. The screen behind
  is inert.
- The grabber is a button named "Close" for switch and screen-reader users.
- When a step changes, the new title is announced and focus moves to the
  step's first control.

### Mockups

- [mobile/transaction-entry.html#fast-path](../mockups/mobile/transaction-entry.html#fast-path)
- [mobile/transaction-entry.html#next-chain](../mockups/mobile/transaction-entry.html#next-chain)
- [mobile/transaction-entry.html#steps](../mockups/mobile/transaction-entry.html#steps)
- [mobile/budget.html#edit-budgeted](../mockups/mobile/budget.html#edit-budgeted)
- [mobile/budget.html#balance](../mockups/mobile/budget.html#balance)
- [mobile/settings.html#more](../mockups/mobile/settings.html#more)
- [mobile/settings.html#formatting](../mockups/mobile/settings.html#formatting)
- [mobile/reconcile.html#start](../mockups/mobile/reconcile.html#start)

## Toast and notification

A short message that appears after something happened and leaves by itself.
Its main job in the refresh is to carry Undo. An error that needs action is
never shown only in a toast: it is also on the field or in a banner.

### Anatomy

1. **Surface.** `--color-inverseBackground`, `--radius-md`,
   `--shadow-overlay`, minimum height 44px, padding 8px 8px 8px 16px, 12px
   gap.
2. **Icon.** 16px, matching the event (check, trash, cloud, alert).
3. **Message.** 13px `--color-inverseText`. Past tense, with the object:
   "Deleted Amazon, 54.18", "12 transactions locked". A second line, if any,
   is in `--color-inverseTextSecondary`.
4. **Action.** One text button, 28px high, semibold, in
   `--color-inverseAccentText`, with an icon: **Undo**, **Restore** (a
   discarded draft), or **View**. On desktop the Undo action shows its
   `Ctrl Z` key cap.
5. **Dismiss.** A 24px icon button, desktop only.

### Variants and sizes

| Layout  | Position                                                                                                                   | Width               |
| ------- | -------------------------------------------------------------------------------------------------------------------------- | ------------------- |
| Desktop | Bottom right, 24px from the edges; a stack grows upward with 8px between toasts, newest at the bottom, at most three shown | 400                 |
| Mobile  | Above the tab bar: 12px above it, 12px from each side. Above the pinned footer button on screens that have one             | Full width minus 24 |

| Kind                                           | Duration                                                           |
| ---------------------------------------------- | ------------------------------------------------------------------ |
| Information ("Synced", "Saved on this device") | 6.5 seconds (as today)                                             |
| With Undo or Restore                           | 10 seconds                                                         |
| Error that needs the user                      | Stays until dismissed, and is repeated in a banner or on the field |

### States

| State    | What changes                                                                                              | Notes |
| -------- | --------------------------------------------------------------------------------------------------------- | ----- |
| Entering | Fades and rises 8px over `--duration-base`                                                                |       |
| Paused   | The timer stops while the pointer is over it, while it has focus, and while a screen reader is reading it |       |
| Replaced | A second Undo toast for the same kind of action replaces the first; Ctrl/Cmd+Z still undoes both in order |       |
| Leaving  | Fades over `--duration-base`; on mobile it can also be swiped away sideways                               |       |

### Keyboard and focus

A toast never takes focus, so it never interrupts typing.

| Key                             | Result                                                                                                                         |
| ------------------------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| Ctrl/Cmd+Z                      | The toast's Undo or Restore, from anywhere, including after the toast has gone ([04, 1.1](../04-interaction-specs.md#11-keys)) |
| Tab                             | While a toast is shown, its action and Dismiss are the last stops in the page's tab order                                      |
| Escape, with focus in the toast | Dismiss; focus returns to where it was                                                                                         |

After Undo, focus goes to the restored row
([04, 1.2](../04-interaction-specs.md#12-focus)).

### Touch

- The action is a 44px high target.
- The toast sits above the tab bar and never covers the Add button or a
  pinned primary button.
- Swipe sideways to dismiss; the same result as waiting.

### Accessibility

- The stack is a `region` named "Notifications" containing a polite live
  region (`role="status"`). Errors use `role="alert"`.
- The message and the action are announced together: "Deleted Amazon, 54.18.
  Undo available, Control Z."
- Ten seconds is not the only chance to undo: Ctrl/Cmd+Z keeps working after
  the toast has gone (WCAG 2.2.1).
- Contrast pairs relied on: `inverseText`, `inverseTextSecondary` and
  `inverseAccentText` on `inverseBackground`.

### Mockups

- [desktop/account.html#delete-undo](../mockups/desktop/account.html#delete-undo)
- [desktop/transaction-entry.html#cancel](../mockups/desktop/transaction-entry.html#cancel)
- [desktop/reconcile.html#locked](../mockups/desktop/reconcile.html#locked)
- [mobile/transaction-entry.html#fast-path](../mockups/mobile/transaction-entry.html#fast-path)
- [mobile/account.html#swipe](../mockups/mobile/account.html#swipe)

## Banner

An inline message that is part of the page and stays while it is true:
reconcile progress, uncategorised transactions, a sync problem, a first-run
hint. Use a toast for events and a banner for conditions.

### Anatomy

1. **Surface.** `--radius-md` (`--radius-lg` on mobile), 1px border, padding
   8px 12px, 12px gap, 13px text (14px on mobile, minimum height 48px).
2. **Icon.** 16px, matching the kind.
3. **Message.** One or two lines. A semibold lead may come first.
4. **Figures** (reconcile). [Stats](data.md#stat-and-balance-display) on the
   right; the one that matters is at Title size.
5. **Actions.** At the trailing end: at most one primary and one quiet
   action. Dismiss, where the banner is only a hint.

### Variants and sizes

| Kind    | Fill / border / text                              | Used for                                                                     |
| ------- | ------------------------------------------------- | ---------------------------------------------------------------------------- |
| Neutral | `background` / `borderStrong` / `text`            | Plain notices                                                                |
| Info    | `infoSubtle` / `infoBorder` / `infoText`          | First-run hints, "what this page is for"                                     |
| Success | `successSubtle` / `successBorder` / `successText` | "All reconciled", "All 54.18 assigned"                                       |
| Warning | `warningSubtle` / `warningBorder` / `warningText` | Uncategorised transactions, overspending, "12.00 left to assign"             |
| Error   | `errorSubtle` / `errorBorder` / `errorText`       | Sync failed, a save that could not complete, a form that cannot be saved yet |
| Accent  | `accentSubtle` / none / `accentSubtleText`        | A mode the user entered (reconciling)                                        |

### States

| State                                   | What changes                                                                          | Notes |
| --------------------------------------- | ------------------------------------------------------------------------------------- | ----- |
| Default                                 | As above                                                                              |       |
| Changing kind (reconcile reaching zero) | Fill, icon and message change in place; nothing moves and focus is not moved          |       |
| Dismissed                               | Removed; a hint banner does not return                                                |       |
| Pinned                                  | In reconcile mode on mobile the banner stays under the top bar while the list scrolls |       |

### Keyboard and focus

A banner is not a tab stop; its buttons are, in reading order. Shortcuts shown
in a banner (the `Ctrl Enter` hint on "Lock transactions") work from anywhere
on the page, so the user does not have to reach the banner.

### Touch

Actions are 44px high. A banner with a single action is a single target: the
whole banner activates it.

### Accessibility

- `role="status"` for info, success and warning; `role="alert"` for error.
  A banner that changes kind is announced again.
- The icon and the wording carry the kind; colour only reinforces it.
- Contrast pairs relied on: each `…Text` on its `…Subtle`.

### Mockups

- [desktop/reconcile.html#reconciling](../mockups/desktop/reconcile.html#reconciling)
- [desktop/reconcile.html#balanced](../mockups/desktop/reconcile.html#balanced)
- [desktop/budget.html#first-run](../mockups/desktop/budget.html#first-run)
- [desktop/settings.html#experimental](../mockups/desktop/settings.html#experimental)
- [mobile/budget.html#states](../mockups/mobile/budget.html#states)
- [mobile/transaction-entry.html#errors](../mockups/mobile/transaction-entry.html#errors)

## Empty state

What a list, table, card or screen shows when it has nothing to show. It says
why it is empty and offers the one thing to do next.

### Anatomy

1. **Glyph.** A 20px icon in a 44px square, `--radius-lg`,
   `--color-accentSubtle` with `--color-accentSubtleText`.
2. **Heading.** 16/24 semibold, `--color-text`. States the situation: "No
   schedules yet", "No transactions match “kroger fuel”".
3. **Text.** 13px `--color-textSecondary` (16px on mobile), at most 380px
   wide, one or two sentences. For a first-run state it explains the concept
   once in plain words.
4. **Primary action.** One button: the same action, with the same label and
   shortcut, as the page's own primary action.
5. **Secondary action** (optional). A quiet button or link: "Import", "Find
   schedules in my transactions", "Clear search".

Padding 40px 24px, content centred, 8px between parts.

### Variants and sizes

| Variant               | Content                                                            |
| --------------------- | ------------------------------------------------------------------ |
| First run             | Explains what the thing is, primary action to create the first one |
| No results            | Repeats what was searched or filtered; the action clears it        |
| Empty range (reports) | "No transactions in this range"; the action changes the range      |
| In a card             | Glyph omitted, 16px padding                                        |

### States

An empty state has no states of its own; its buttons have theirs.

### Keyboard and focus

The primary action is the first tab stop in the content area. The page's
shortcut for the same action (`T`, `N`) works as usual.

### Touch

On mobile the primary action stays where it always is (the tab bar's Add
button, or the pinned footer button) and the empty state points to it in
words instead of adding a second button in the middle of the screen. Secondary
actions are 44px high.

### Accessibility

- The heading is a real heading. The glyph is decorative.
- A "no results" state is announced through a polite live region when a
  search produces it.

### Mockups

- [desktop/account.html#empty](../mockups/desktop/account.html#empty)
- [desktop/schedules.html#empty](../mockups/desktop/schedules.html#empty)
- [desktop/payees.html#no-results](../mockups/desktop/payees.html#no-results)
- [desktop/reports.html#states](../mockups/desktop/reports.html#states)
- [mobile/account.html#empty](../mockups/mobile/account.html#empty)
- [mobile/schedules.html#empty](../mockups/mobile/schedules.html#empty)
- [mobile/budget.html#first-run](../mockups/mobile/budget.html#first-run)

## Loading and skeleton

How waiting is shown. Most of the app reads from a local database and should
show nothing at all; these are for the cases that take longer than 300ms.

### Anatomy

1. **Skeleton bar.** 10px high, pill radius, `--color-backgroundActive`,
   placed where text will be, at a typical width for that column.
2. **Skeleton block.** For a plot or image: the final shape with
   `--radius-sm`, same fill.
3. **Spinner.** 16px (20px on mobile), 2px stroke, `--color-textSecondary`,
   always with a text label ("Syncing…", "Importing 240 transactions…").
4. **Progress bar.** 4px high, pill radius, `--color-backgroundActive` track
   and `--color-accent` fill, for work with a known length.

### Variants and sizes

| Situation                                  | Use                                                                |
| ------------------------------------------ | ------------------------------------------------------------------ |
| A table or list loading for the first time | Skeleton rows in the real row height and column layout             |
| A card or chart loading for the first time | Skeleton block in its final shape                                  |
| Refreshing something already shown         | Keep the old content; show nothing, or the sync indicator          |
| A button's action in progress              | The button's loading state ([actions.md](actions.md))              |
| Sync, import, bank sync                    | Spinner with a label, or the progress bar when the length is known |
| Pull to refresh                            | Spinner with "Syncing…" under the header; the list stays usable    |

### States

| State       | What changes                                             | Notes                       |
| ----------- | -------------------------------------------------------- | --------------------------- |
| Under 300ms | Nothing is shown                                         | Avoids a flash              |
| Loading     | Skeleton or spinner                                      | Still: no shimmer, no pulse |
| Done        | Content replaces the skeleton without a layout shift     |                             |
| Failed      | An error [banner](#banner) in the same place, with Retry |                             |

### Keyboard and focus

Loading never takes or blocks focus. Controls that cannot work yet are
disabled with a reason; everything else stays usable.

### Touch

Pull to refresh needs a pull of at least 64px and can be cancelled by pushing
back up. The sync button in the top bar does the same thing
([navigation.md](navigation.md#sync-status-indicator)).

### Accessibility

- The loading region has `aria-busy="true"`; skeletons are hidden from
  assistive technology.
- A spinner's label is a polite `status`. Completion is announced once
  ("Synced. 3 new transactions").
- The spinner's rotation is replaced by a static icon with reduced motion.

### Mockups

- [desktop/reports.html#states](../mockups/desktop/reports.html#states)
- [mobile/account.html#sync](../mockups/mobile/account.html#sync)

## Inline save confirmation

A quiet confirmation next to the thing that was just saved, for actions that
happen many times in a row or apply immediately. It replaces a toast where a
toast would be too loud or too far from where the user is looking.

### Anatomy

1. **In the new-row strip.** A 16px check-circle icon and "Added Kroger,
   86.42" in 12px `--color-successText`, followed by an **Undo** text button
   with its `Ctrl Z` key cap in `--color-accentText`. It takes the place of
   the key hints at the left of the
   [key-hint strip](data.md#table-row-and-cell-states).
2. **Beside a setting.** A 12px check and "Saved" in 12px
   `--color-successText`, immediately before the control that changed (or by
   the group label on mobile).
3. **Inside the entry sheet** (mobile, after "Save and add another"). A
   success [banner](#banner) at the top of the sheet with the same wording and
   a 44px Undo action.

### Variants and sizes

| Where         | Stays                                                                                                        |
| ------------- | ------------------------------------------------------------------------------------------------------------ |
| New-row strip | Until the next row is saved or the row is closed. The key hints return on the first key press in the new row |
| Setting       | 2 seconds, then fades                                                                                        |
| Entry sheet   | Until the next save or until the sheet closes                                                                |

### States

| State       | What changes                                                                                                     | Notes |
| ----------- | ---------------------------------------------------------------------------------------------------------------- | ----- |
| Shown       | As anatomy; the saved row also flashes                                                                           |       |
| Replaced    | A newer confirmation replaces it in place                                                                        |       |
| Failed save | The same place shows the error in `--color-errorText` with Retry, and the control keeps the value the user chose |       |

### Keyboard and focus

It never takes focus. Ctrl/Cmd+Z runs its Undo at once, including while the
Date field of the next row has focus
([04, 1.1](../04-interaction-specs.md#11-keys)).

### Touch

The Undo action in the entry sheet is 44px high. The "Saved" text beside a
setting is not interactive.

### Accessibility

- A polite live region: "Added Kroger, 86.42" or "Saved". It is announced
  once per save and does not repeat when it is replaced by identical text for
  a different row; the payee and amount make each one distinct.
- Contrast pair relied on: `successText` on `backgroundSunken` and on
  `background`.

### Mockups

- [desktop/transaction-entry.html#keyboard-entry](../mockups/desktop/transaction-entry.html#keyboard-entry) (step 6)
- [desktop/settings.html#budget-type](../mockups/desktop/settings.html#budget-type)
- [mobile/transaction-entry.html#add-another](../mockups/mobile/transaction-entry.html#add-another)
- [mobile/settings.html#budget-type](../mockups/mobile/settings.html#budget-type)

## Command bar

The existing quick switcher, opened with Ctrl/Cmd+K: type to jump to a page,
an account or a command. Its behaviour is unchanged; this is a restyle only.

### Anatomy

1. **Scrim.** `--color-scrim`.
2. **Surface.** `--color-backgroundRaised`, `--radius-lg`, `--shadow-modal`,
   560px wide, placed in the upper third of the window.
3. **Search field.** 40px high, no border, 16px text, a 16px search icon,
   with a 1px `--color-border` line under it.
4. **Results.** A [menu](#menu) option list with section labels (the existing
   groups) and items at 32px. Trailing hints show a destination's shortcut
   where one exists.
5. **Footer hint strip.** "↑↓ choose · Enter open · Esc close".

### Variants and sizes

One size. This spec covers the desktop layout only.

### States

| State       | What changes                           | Notes |
| ----------- | -------------------------------------- | ----- |
| Empty query | The existing default list              |       |
| Typing      | The best match is highlighted          |       |
| No results  | "No matches" in `--color-textTertiary` |       |

### Keyboard and focus

| Key        | Result                               |
| ---------- | ------------------------------------ |
| Ctrl/Cmd+K | Open, with focus in the field        |
| Up, Down   | Move the highlight                   |
| Enter      | Go to the highlighted item and close |
| Escape     | Close; focus returns to where it was |

### Touch

No touch-specific behaviour is specified.

### Accessibility

- `role="dialog"`, `aria-modal="true"`, named "Command bar". The field is a
  `combobox` controlling a `listbox`; the highlighted option is announced.

### Mockups

Not drawn. It is built from the [Modal dialog](#modal-dialog) surface and the
[Menu](#menu) option list.
