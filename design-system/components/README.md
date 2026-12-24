# Component specs

Specs for every component the app uses, in five files. Each component is
written the same way so that any two can be compared.

| File                           | Components                                                                                                                                                        |
| ------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [actions.md](actions.md)       | Button, menu button, link and inline action, key cap hint, checkbox, radio and radio card, toggle, segmented control, cleared indicator, pill and chip            |
| [inputs.md](inputs.md)         | Text input, search field, notes, form field, amount field and keypad, autocomplete (payee, category, account), select, date picker, recurrence picker, validation |
| [data.md](data.md)             | Data table, rows and cells, new-transaction row, selection bar, budget grid, stat and balance display, card, mobile list rows, chart frame                        |
| [overlays.md](overlays.md)     | Popover, menu, tooltip, modal dialog, anchored confirmation, mobile sheet, toast, banner, empty state, loading, inline confirmation, command bar                  |
| [navigation.md](navigation.md) | Sidebar, titlebar, page header and toolbar, month picker, settings sub-navigation, mobile tab bar, mobile top bar, More sheet, back and close rules, sync status  |

## How each spec is laid out

1. **What it is for**, and when not to use it.
2. **Anatomy**: numbered parts with size, radius, padding, type style and the
   tokens each part uses.
3. **Variants and sizes.**
4. **States**: what changes in each state, by token.
5. **Keyboard and focus**: what each key does and where focus goes next.
6. **Touch**: target size, feedback, gestures and their tap alternative, and
   the on-screen keyboard the component asks for.
7. **Accessibility**: role, name, announcements, the contrast pairs it relies
   on.
8. **Mockups**: where to see it.

## Rules every component follows

These are defined once here and in [01-foundations.md](../01-foundations.md)
and are not repeated in each spec.

### States

| State              | Rule                                                                                                                                                              |
| ------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Hover              | Background steps to `backgroundHover`. Hover never carries information that is not available another way                                                          |
| Pressed            | Background steps to `backgroundActive`. On touch this is the only feedback, so it must appear within 80ms                                                         |
| Focus-visible      | A 2px ring in `focusRing`, offset 2px outside the control, or drawn inside when the control sits flush in a table or list. The same in every theme. Never removed |
| Selected / current | `backgroundSelected` fill with `accentSubtleText` text, plus a non-colour cue (check, bar, weight)                                                                |
| Disabled           | `textDisabled` text and `border` outline. Not focusable. If the reason is not obvious, the control stays enabled and explains on activation instead               |
| Read-only          | Looks like text, not like a greyed field. Focusable and selectable                                                                                                |
| Invalid            | `errorBorder` outline, message in `errorText` attached to the field, `aria-invalid`. Never colour alone                                                           |
| Loading            | Keeps its size. Shows a spinner or a still skeleton; no shimmer                                                                                                   |

### Sizes

| Size        | Desktop | Touch layout | Token                                | Used for                                                       |
| ----------- | ------- | ------------ | ------------------------------------ | -------------------------------------------------------------- |
| small       | 24      | not used     | `--control-xs`                       | Controls inside table rows, selection bar actions              |
| medium      | 28      | not used     | `--control-sm`                       | Desktop default                                                |
| large       | 32      | 44           | `--control-md`, `--control-touch`    | Desktop forms and page-level actions; every mobile control     |
| extra-large | 40      | 52           | `--control-lg`, `--control-touch-lg` | The one primary action of a dialog or screen; mobile list rows |

A control keeps its visual height on touch devices only if its hit area is
extended to 44px.

### Keys

The key contract (Tab, Enter, Escape, arrows, Space, undo) is in
[04-interaction-specs.md, part 1](../04-interaction-specs.md#part-1-the-contract).
A component spec lists only what is specific to that component and must never
contradict the contract.

### Naming

Tokens are written as CSS custom properties (`--color-textSecondary`,
`--space-12`, `--radius-sm`). Their values per theme are in
[tokens/tokens.css](../tokens/tokens.css); sizes and motion are in
[tokens/base.css](../tokens/base.css).

## Mapping to today's components

For orientation when implementing. The left column is this system; the right
is where the equivalent lives today.

| Spec                                                              | Today                                                                   |
| ----------------------------------------------------------------- | ----------------------------------------------------------------------- |
| Button, toggle, input, select, menu, popover, tooltip, card, text | `packages/component-library/src/`                                       |
| Autocomplete (payee, category, account)                           | `packages/desktop-client/src/components/autocomplete/`                  |
| Date picker                                                       | `packages/desktop-client/src/components/select/DateSelect.tsx`          |
| Data table, cells                                                 | `packages/desktop-client/src/components/table.tsx`                      |
| Transaction table and new row                                     | `packages/desktop-client/src/components/transactions/`                  |
| Budget grid                                                       | `packages/desktop-client/src/components/budget/`                        |
| Modal dialogs                                                     | `packages/desktop-client/src/components/modals/` and `common/Modal.tsx` |
| Notifications                                                     | `packages/desktop-client/src/components/Notifications.tsx`              |
| Sidebar, titlebar                                                 | `packages/desktop-client/src/components/sidebar/`, `Titlebar.tsx`       |
| Mobile screens                                                    | `packages/desktop-client/src/components/mobile/`                        |
