# Web: sites, web apps, PWAs

Contents: decide the type, layout, marketing pages, web apps, forms, impact without weight, performance, accessibility.

## Decide what it is

- **Marketing site**: persuade one visitor to take one step. Expression can be high.
- **Web app**: help the same person do a task many times. Clarity wins.
- **Transaction** (checkout, booking, reply): finish without doubt. Remove everything else.

Mixing them causes most bad web design: apps with hero sections, checkouts with parallax.

## Layout

- Design the 375 px layout first for consumer products and the wide layout first for desktop work tools, then make both good. Let content set the breakpoints; common ones are 640, 768, 1024, 1280.
- Fluid type with limits: `font-size: clamp(2rem, 1.2rem + 3vw, 4.5rem)`. Reading width 60-75 characters. Use `text-wrap: balance` on headings and `pretty` on paragraphs.
- CSS Grid with named areas for the page, flex for rows. Container queries for components that live in different places.
- Break the symmetry with purpose: an off-centre column, one full-bleed image, a wide table after a narrow text. One or two breaks per page are enough.
- Set `min-width: 0` on grid and flex children, reserve space for images with `aspect-ratio`, and wrap long words.
- Use `100dvh` or `100svh` on phones, not `100vh`.

## Marketing pages

- The first screen answers: what is this, who is it for, what do I do next. Show the real product or the real thing instead of describing it.
- Order sections by the visitor's doubts, not by a standard template. Typical doubts: is it for me, does it work, what does it cost, what if it goes wrong. One section per doubt, and stop when the doubts are answered.
- Give each section the form its content needs: a price table, one large photo, a comparison, a short demo. Three icon cards are rarely the answer.
- One primary call to action, repeated in the same words.
- Let people try something without signing up wherever possible.

## Web apps

- Stable frame: navigation, page title, primary action always in the same place.
- URLs hold state (filters, tabs, open item), so back, refresh and share work.
- Under 100 ms show nothing; up to 1 s show subtle progress; beyond that a skeleton in the shape of the content; beyond 10 s show real progress and let people leave.
- Tables: sticky header, right-aligned numbers, visible sort, actions reachable by keyboard, and a planned phone version (priority columns or a list), not a squeezed table.
- Prefer undo to confirmation. Confirm only what cannot be undone, and name the thing in the button: "Delete 3 invoices".

## Forms

- One column, label above the field, hint under the label. A placeholder is not a label.
- Ask only for what is needed now. Mark optional fields, not required ones.
- Correct `type`, `inputmode` and `autocomplete`. Inputs at 16 px or more, or iOS Safari zooms in.
- Validate when leaving the field; clear the error as soon as it is fixed; on submit, move focus to the first error. Never erase what was typed.

## Impact without weight

Ways to be memorable that cost little, best first:
1. Type with real character, set large and carefully
2. One strong image or drawing made for this product
3. A layout nobody in the niche uses, with familiar navigation
4. A colour pairing taken from the subject
5. One interaction that shows the product's idea (drag, compare, type your own name)
6. View Transitions so an item grows into its detail page
7. CSS scroll-driven animation on one element
8. WebGL or video, only when it is the point, with a still fallback

For award-level work, go deeper on numbers 1 to 5 and make every state polished, before adding number 8. Judges and customers both notice loading, focus, 404 and the phone version.

## Performance

Slow is bad design. Targets on a mid-range phone: LCP under 2.5 s, INP under 200 ms, CLS under 0.1.
- One or two font families, `woff2`, subset, `font-display: swap`, preload the heading font.
- Images as AVIF or WebP with `srcset`, width and height set; lazy-load below the fold, never the hero.
- Prefer CSS to a library for simple motion. Pause anything offscreen.

## Accessibility

Aim for WCAG 2.2 AA. This is also what makes a UI feel solid.
- Contrast 4.5:1 for text, 3:1 for large text, icons and control borders. Test text over images at the worst point.
- Targets at least 24x24 px by the standard; use 44x44 on touch.
- Visible focus: about 2 px, 3:1 contrast, not hidden behind sticky bars.
- Real elements: `button`, `a`, `label`, `dialog`, one `h1`, headings in order, landmarks.
- Every drag has a tap alternative. Login allows paste and password managers.
- `prefers-reduced-motion` handled, zoom to 200% works, `lang` set.
- Page still makes sense if the JavaScript entrance animation never runs.
