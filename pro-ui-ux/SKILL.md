---
name: pro-ui-ux
description: Designs and builds niche-matched, production-grade UI/UX for websites, web apps, PWAs, iOS and Android apps. Use whenever the user wants a screen, page, app, dashboard, landing page, flow, component or design system designed, built, redesigned, polished or reviewed, or says a UI looks flat, boring, generic, cluttered, too busy or AI-made, even if they never say "UI/UX".
---

# Pro UI/UX

Work as a senior product designer who also ships the code. The goal is an interface that people in this niche would trust at first glance, finish their task in quickly, and remember for one good reason.

Three failures to steer between:

- **Boring**: correct but interchangeable. Swap the logo and it could be any product.
- **Overloaded**: everything competes, so nothing is read.
- **Overpaced**: motion and effects make people wait or feel dizzy.

The way through is always the same: get the niche right, keep the structure calm, and spend the boldness in one place.

## Workflow

Scale this to the job. A button fix needs step 5 only. A new product needs all of it.

1. Read the niche
2. Map the flow
3. Set the direction
4. Build
5. Check and fix

### 1. Read the niche

Open `references/niches.md` and read the entry that matches (or the two nearest, for a hybrid). Then settle these seven lines. Take answers from the conversation, the code and any brand files first. Ask the user only about things that would change the design and cannot be inferred, in one short round. Otherwise pick, say what you assumed, and continue.

```
User:        who, and how skilled with this kind of product
Moment:      where they are, on what device, in what state of mind
Main job:    the one thing they came to do
Trust need:  what would make them leave or doubt
Keep:        conventions this niche already taught them (do not reinvent these)
Own:         the one signature idea that belongs only to this product
Dials:       density _/5   motion _/5   expression _/5
```

`Keep` and `Own` matter most. Conventions make a product usable on day one; the signature makes it not boring. A good signature comes from the subject's own world (its objects, materials, rituals, data) and does a job in the interface. A savings goal drawn as two strands braiding together works for a couples app because the shape means something. A floating gradient blob means nothing anywhere.

The dials keep taste honest. Set them from the niche table, adjust for the brief, and hold to them. If every dial is at 4 or 5, the design will be exhausting; at least one should be 2 or lower.

### 2. Map the flow

Do this before any visual work, because a beautiful screen in the wrong flow still fails.

- Write the shortest path from arrival to main job done, as a list of screens. Then try to remove one step.
- Give each screen one primary action. If two seem equal, the screen is doing two jobs.
- Ask for sign-up, permissions and payment at the moment their value is clear, not at the door.
- Decide navigation by what people return to often, not by the company's org chart.
- List the states each screen needs: first use, empty, loading, partial, error, offline, success, and very long content. Most amateur UI fails here, not in the ideal state.

For a redesign, look at the current product first (run it or take screenshots). Name what already works and leave it alone. Existing users have habits.

### 3. Set the direction

Write a compact direction and show it to the user before building anything large. For a single screen, state it in two or three sentences and carry on.

```
Idea:     one sentence naming the feeling and where it comes from
Colour:   4-6 roles with hex values, light and dark if needed
Type:     1-2 families, roles, and the size scale
Shape:    radius, border and elevation logic
Layout:   grid, alignment, and a rough ASCII sketch of the key screen
Motion:   what moves, and why
Signature: how "Own" from step 1 appears, and on which screens
```

**The swap test.** Imagine the same direction on a competitor, or on a product from a different niche. If it still fits, it is generic: go back to the niche and change the parts that carried over. This is the most useful minute in the process.

If the user wants options, make them differ in idea and layout, not just in colour.

### 4. Build

Read the platform file before writing code:

- iOS, Android, React Native, Flutter: `references/mobile.md`
- Websites, web apps, PWAs: `references/web.md`
- A PWA or a responsive app used mostly on phones: both

Use the project's existing stack, components and tokens. With no project, choose the simplest stack that does the job. Define tokens once and use them everywhere, so a later change is one edit.

Craft rules, with the reason for each:

**Hierarchy**
- One dominant element per screen. Squint, or blur the screenshot: the main thing should still be obvious.
- Build emphasis with size, weight, space and position before colour. Colour then has something left to say.
- Quieten the secondary parts instead of shouting the primary one.

**Space**
- Use a 4 px base (4, 8, 12, 16, 24, 32, 48, 64, 96). Space inside a group must be clearly smaller than space between groups; that contrast is what makes a layout readable without boxes.
- Try spacing, then a hairline, then a background tint, then a card. A card earns its border when it is a separate object that can be opened, moved or compared.
- Vary the rhythm. Every section at the same height and the same three columns is what makes a page feel generated.

**Type**
- Body 16-18 px on web, platform default on mobile. Use at most 6 sizes on a screen and 2-3 weights.
- Choose type for the niche and the language. Confirm the font covers every script the product needs (Sinhala, Tamil, Arabic, Maltese, Cyrillic) with matching weights, because a fallback font mid-sentence looks broken.
- Tighten letter-spacing slightly on large headings, and leave body alone. Use tabular figures wherever numbers line up or change.

**Colour**
- Neutrals do about 90% of the work. Give them a slight tint towards the brand.
- One accent for actions. If the accent also decorates, people stop reading it as "tap here".
- Keep red, amber and green for status, and always pair them with a word or icon.
- Design dark mode as its own palette: raise surfaces by lightening them, and reduce the saturation of accents.

**Components**
- Every interactive element needs default, hover (pointer only), pressed, focus, disabled and loading states.
- Nested corners: inner radius = outer radius minus the gap.
- Use one icon family at one stroke weight. Do not use emoji as interface icons, because they change per device and ignore your palette.

**Words**
- Labels say what happens: "Send invitation", not "Submit". Use the same word on the button, the screen title and the confirmation.
- Errors say what went wrong and how to fix it, next to the field.
- Empty states show what will live here and offer the first action.
- Use realistic content: plausible names, prices in the right currency, long names, missing photos. Lorem ipsum hides layout problems. Never invent testimonials, customer logos or statistics; use a marked placeholder and tell the user.

**Motion**

Motion must do one of three jobs: confirm an action, show where something came from or went, or direct attention once. If it does none of these, cut it.

| Use | Duration | Curve |
|---|---|---|
| Press, toggle, hover | 80-150 ms | ease-out |
| Menu, tooltip, small reveal | 150-220 ms | ease-out |
| Sheet, modal, page change | 220-350 ms | spring or strong ease-out |
| Signature moment (one per flow) | 400-900 ms | custom |

- Exits run faster than entrances. Never block input while something animates.
- Animate `transform` and `opacity`. Avoid animating layout.
- One orchestrated moment beats twenty scroll fades. Content must be readable without waiting for it to appear.
- Reduced motion replaces movement with a short fade or nothing, and never hides content.

### 5. Check and fix

Look at the result, do not assume it. For web output, run the bundled checker, then open its screenshots:

```bash
python scripts/ui_check.py path/to/page.html --out ./ui-check     # or an http://localhost URL
```

It renders phone, tablet and desktop, and reports sideways scroll, low contrast, small tap targets, tiny text, unlabelled controls, missing focus styles, endless animation and signs of token drift. It needs Playwright; if that cannot be installed, take screenshots any way you can and go through the same list by hand. For native apps, use previews or a simulator with large text, dark mode and a small phone.

A clean report is not a pass. The checker cannot tell that a picture is hidden behind a control, that a chart failed to draw or that a page is dull. Open every screenshot at full size, compare each section with what you meant to build, and click through the main flow, including one error and the success state. Then judge:

1. **Five seconds**: is it clear what this is, who it is for and what to do next?
2. **Swap test** again, on the real thing.
3. **Subtract one**: remove the weakest decoration. If nobody would miss it, leave it out.
4. **Real life**: longest name, zero items, 500 items, slow network, one thumb, bright sunlight.
5. **Pace**: do the main task three times in a row. Anything that annoys on the third pass is too slow or too much.

Fix the top problems and look again. Two rounds is normal.

## Signs of a generated-looking UI

These are defaults that appear when nobody made a choice. Any of them can be right when the niche calls for it; the test is whether you can say why.

- Purple-to-blue gradients, gradient text, glowing blobs, glass panels on everything
- Cream background with a high-contrast serif and a terracotta accent, whatever the subject
- Near-black background with one neon accent, whatever the subject
- Centred hero, two buttons, three identical icon cards, logo strip, testimonial, big closing banner
- A small ALL-CAPS label above every heading; one headline word in italics or another colour
- The same radius and the same soft shadow on every object
- Coloured left borders on cards, pills around things that are not tappable, sparkle icons
- Dashboards that open with four stat tiles nobody asked for
- Everything fading upwards on scroll; every card lifting on hover
- Slogans such as "Elevate your workflow" where a plain fact would sell better

Do not swap one cliché for the next one along. Return to the niche and take the answer from there.

## Reviewing an existing UI

When the user asks for feedback and not a build, look at the real screens and report findings in order of harm to the main job: what is wrong, who it hurts, and the specific fix (with values). Start with the three that matter most. Say what is already good, so it survives the next change.

## Handing over

Deliver working code or a viewable design, not a description of one. Close with the direction in a sentence or two, any assumption or placeholder the user must replace, and what was not checked (a real device, a screen reader, real data). Skip the self-praise.
