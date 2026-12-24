#!/usr/bin/env python3
"""Stamp the shared stylesheet, icon sprite and theme switcher into every mockup.

The HTML files in mockups/ are the deliverable and open straight from disk.
Each one carries its own copy of the shared kit between marker comments. This
script only rewrites what is between those markers, so a token or kit change
reaches every page. It is a convenience for maintainers, not a build step:
nothing needs to run to view the mockups.

Usage: python3 design-system/tools/sync_mockups.py [page ...]
       e.g. sync_mockups.py desktop/budget.html (no arguments syncs every page)
"""
import base64
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SHARED = ROOT / 'mockups' / '_shared'
FONT = SHARED / 'inter-latin-wght-normal.woff2'

PAGES = [
    ('index.html', 'Index'),
    ('desktop/budget.html', 'Budget'),
    ('desktop/account.html', 'Account'),
    ('desktop/transaction-entry.html', 'Add and edit'),
    ('desktop/reconcile.html', 'Reconcile'),
    ('desktop/reports.html', 'Reports'),
    ('desktop/schedules.html', 'Schedules'),
    ('desktop/rules.html', 'Rules'),
    ('desktop/payees.html', 'Payees'),
    ('desktop/settings.html', 'Settings'),
    ('mobile/budget.html', 'Budget'),
    ('mobile/account.html', 'Account'),
    ('mobile/transaction-entry.html', 'Add and edit'),
    ('mobile/reconcile.html', 'Reconcile'),
    ('mobile/reports.html', 'Reports'),
    ('mobile/schedules.html', 'Schedules'),
    ('mobile/rules.html', 'Rules'),
    ('mobile/payees.html', 'Payees'),
    ('mobile/settings.html', 'Settings'),
]


def font_face():
    data = base64.b64encode(FONT.read_bytes()).decode()
    return (
        "/* Inter Variable (latin), SIL Open Font License 1.1, embedded so the page is self-contained. */\n"
        "@font-face{font-family:'Inter Variable';font-style:normal;font-display:swap;"
        "font-weight:100 900;src:url(data:font/woff2;base64," + data + ") format('woff2-variations');}\n"
    )


def nav_for(page):
    depth = page.count('/')
    up = '../' * depth
    group = page.split('/')[0] if depth else ''
    links = [f'<a href="{up}index.html"' + (' aria-current="page"' if page == 'index.html' else '') + '>Index</a>']
    for path, label in PAGES[1:]:
        g = path.split('/')[0]
        if group and g != group:
            continue
        if not group:
            continue
        cur = ' aria-current="page"' if path == page else ''
        links.append(f'<a href="{up}{path}"{cur}>{label}</a>')
    if group:
        other = 'mobile' if group == 'desktop' else 'desktop'
        name = page.split('/')[1]
        links.append(f'<a href="{up}{other}/{name}">Same screen on {other} &rarr;</a>')
    return '\n'.join(links)


def icon(name, extra=''):
    return f'<svg class="i{extra}"><use href="#i-{name}"/></svg>'


def sidebar(current):
    def item(key, icon_name, label):
        cur = ' is-current' if key == current else ''
        return f'<a class="nav-item{cur}">{icon(icon_name)}{label}</a>'

    def acct(key, label, amount, neg=False):
        cur = ' is-current' if key == current else ''
        cls = 'num neg' if neg else 'num'
        return f'<a class="nav-item acct{cur}"><span class="truncate">{label}</span><span class="{cls}">{amount}</span></a>'

    return '\n'.join([
        '<aside class="sidebar" aria-label="Main navigation">',
        '<div class="sidebar-head"><span class="logo">' + icon('logo') + '</span>'
        '<div class="grow"><div class="name truncate">Hartley household</div>'
        '<div class="sync">' + icon('check', ' i-12') + 'Synced 2 min ago</div></div>'
        '<span class="btn btn-ghost btn-icon btn-xs" title="Switch file">' + icon('chev-down') + '</span></div>',
        item('budget', 'wallet', 'Budget'),
        item('reports', 'chart', 'Reports'),
        item('schedules', 'calendar', 'Schedules'),
        '<div class="nav-section">Accounts<span class="btn btn-ghost btn-icon btn-xs" style="margin-left:auto" title="Add account">' + icon('plus') + '</span></div>',
        acct('all', 'All accounts', '-130,310.27', True),
        '<div class="nav-section" style="margin-top:4px">On budget<span class="num">15,779.29</span></div>',
        acct('checking', 'Everyday Checking', '3,482.16'),
        acct('savings', 'Joint Savings', '12,940.00'),
        acct('visa', 'Visa Rewards', '-642.87', True),
        '<div class="nav-section" style="margin-top:4px">Off budget<span class="num">-146,089.56</span></div>',
        acct('mortgage', 'Mortgage', '-214,300.00', True),
        acct('401k', '401(k)', '68,210.44'),
        '<div class="sidebar-foot">' + item('settings', 'settings', 'Settings') + '</div>',
        '</aside>',
    ])


def tabbar(current):
    def tab(key, icon_name, label):
        cur = ' is-current' if key == current else ''
        aria = ' aria-current="page"' if key == current else ''
        return f'<a class="tab{cur}"{aria}>{icon(icon_name)}{label}</a>'

    return '\n'.join([
        '<nav class="tabbar" aria-label="Main">',
        tab('budget', 'wallet', 'Budget'),
        tab('accounts', 'bank', 'Accounts'),
        '<a class="tab-add" aria-label="Add transaction"><span>' + icon('plus', ' i-24') + '</span></a>',
        tab('reports', 'chart', 'Reports'),
        tab('more', 'menu', 'More'),
        '</nav>',
    ])


def replace_param(text, name, render):
    pattern = re.compile(r'<!--ds:' + name + r'=([\w-]+):start-->.*?<!--ds:' + name + r'=\1:end-->', re.S)
    return pattern.sub(lambda m: f'<!--ds:{name}={m.group(1)}:start-->\n{render(m.group(1))}\n<!--ds:{name}={m.group(1)}:end-->', text)


def replace(text, name, body, comment=('<!--', '-->')):
    start = f'{comment[0]}ds:{name}:start{comment[1]}'
    end = f'{comment[0]}ds:{name}:end{comment[1]}'
    pattern = re.compile(re.escape(start) + '.*?' + re.escape(end), re.S)
    if not pattern.search(text):
        return text, False
    return pattern.sub(lambda _m: start + '\n' + body + '\n' + end, text), True


def main():
    css = font_face() + (ROOT / 'tokens' / 'tokens.css').read_text() + (ROOT / 'tokens' / 'base.css').read_text() + (SHARED / 'kit.css').read_text()
    icons = (SHARED / 'icons.svg').read_text().strip()
    script = (SHARED / 'mock.js').read_text().strip()
    switch = (
        '<div class="seg" role="group" aria-label="Theme">'
        '<button data-set-theme="light">Light</button>'
        '<button data-set-theme="dark">Dark</button>'
        '<button data-set-theme="midnight">Midnight</button></div>'
    )
    missing = []
    only = set(sys.argv[1:])
    for page, _label in PAGES:
        if only and page not in only:
            continue
        path = ROOT / 'mockups' / page
        if not path.exists():
            missing.append(page)
            continue
        text = path.read_text()
        text, a = replace(text, 'css', css, ('/*', '*/'))
        text, b = replace(text, 'icons', icons)
        text, c = replace(text, 'js', script, ('/*', '*/'))
        text, _ = replace(text, 'nav', nav_for(page))
        text, _ = replace(text, 'theme-switch', switch)
        text = replace_param(text, 'sidebar', sidebar)
        text = replace_param(text, 'tabbar', tabbar)
        if not (a and b and c):
            print(f'warning: {page} is missing a css, icons or js marker')
        path.write_text(text)
        print(f'synced {page} ({len(text) // 1024} KB)')
    for page in missing:
        print(f'not found: {page}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
