# pro-ui-ux

A Claude skill for designing and building interfaces that fit their niche, without looking generic or overloaded.

## What it does

- Starts from the user, their main task and the conventions of the niche
- Gives each product one signature idea taken from its own subject
- Sets limits for density, motion and expression
- Follows iOS, Android, web and accessibility guidance (checked December 2026)
- Checks web output at phone, tablet and desktop sizes

## Contents

```
pro-ui-ux/
├── SKILL.md              # Workflow and design rules
├── references/
│   ├── niches.md         # 17 niche playbooks
│   ├── mobile.md         # iOS and Android
│   └── web.md            # Sites, web apps, PWAs
└── scripts/
    └── ui_check.py       # Automated design checks
```

## Install

In Claude Code, copy the `pro-ui-ux` folder to `~/.claude/skills/`. In the Claude app, upload the folder as a zip.

## Usage

> Use pro-ui-ux to redesign my landing page. Show me the direction first.

## Design checker

```bash
pip install playwright
playwright install chromium
python pro-ui-ux/scripts/ui_check.py page.html --out ui-check
```

It reports issues such as low contrast, small tap targets, sideways scroll, unlabelled controls and overlapping pinned elements. It checks web pages only, and it can't judge whether a design is dull, so review the screenshots too.

## Status

Early version. Tried on one web page; not yet tested on a native iOS or Android app.

## License

MIT. See [LICENSE](LICENSE).
