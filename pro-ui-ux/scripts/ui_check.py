#!/usr/bin/env python3
"""Render a page at phone, tablet and desktop widths and report common UI defects.

Usage: python ui_check.py <file.html | http(s)://url> [--out DIR] [--dark]
Needs: pip install playwright && playwright install chromium
Exit code: 0 = no errors, 1 = errors found, 2 = could not run.
"""
import argparse, json, pathlib, sys

VIEWS = [("phone", 375, 812), ("tablet", 820, 1180), ("desktop", 1440, 900)]

JS = r"""
(touch) => {
  const out = {errors: [], warnings: [], stats: {}};
  const add = (k, m, el) => out[k].push(el ? `${m}  <${desc(el)}>` : m);
  const desc = el => {
    const t = (el.innerText || el.getAttribute('aria-label') || '').trim().replace(/\s+/g, ' ').slice(0, 40);
    const c = typeof el.className === 'string' && el.className.trim() ? '.' + el.className.trim().split(/\s+/)[0] : '';
    return el.tagName.toLowerCase() + (el.id ? '#' + el.id : c) + (t ? ` "${t}"` : '');
  };
  const cv = document.createElement('canvas'); cv.width = cv.height = 1;
  const cx = cv.getContext('2d', {willReadFrequently: true});
  const cache = {};
  const rgba = s => {                       // lets the browser parse any colour syntax, oklch included
    if (cache[s]) return cache[s];
    cx.clearRect(0, 0, 1, 1); cx.fillStyle = '#000'; cx.fillStyle = s; cx.fillRect(0, 0, 1, 1);
    const d = cx.getImageData(0, 0, 1, 1).data;
    return cache[s] = [d[0], d[1], d[2], d[3] / 255];
  };
  const over = (a, b) => [0, 1, 2].map(i => a[i] * a[3] + b[i] * (1 - a[3])).concat(1);
  const lum = c => { const f = c.slice(0, 3).map(v => { v /= 255; return v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; });
    return .2126 * f[0] + .7152 * f[1] + .0722 * f[2]; };
  const ratio = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05); };
  const visible = el => {
    if (!el.checkVisibility || !el.checkVisibility({visibilityProperty: true})) return false;
    const r = el.getBoundingClientRect();
    if (r.width <= 1 || r.height <= 1) return false;
    for (let e = el; e; e = e.parentElement) { const s = getComputedStyle(e); if (s.clipPath === 'inset(50%)') return false; }
    return true;
  };
  const faded = el => { let o = 1; for (let e = el; e; e = e.parentElement) o *= +getComputedStyle(e).opacity; return o; };
  // Background behind an element, or null when an image, gradient or positioned media makes it unknowable from CSS.
  const backdrop = el => {
    const layers = [];
    for (let e = el; e; e = e.parentElement) {
      const s = getComputedStyle(e);
      if (s.backgroundImage !== 'none') return null;
      const c = rgba(s.backgroundColor);
      if (c[3] > 0) layers.push(c);
      if (c[3] === 1) break;
      if (['absolute', 'fixed', 'sticky'].includes(s.position)) return null;
    }
    let bg = rgba(getComputedStyle(document.documentElement).colorScheme.includes('dark') && matchMedia('(prefers-color-scheme: dark)').matches ? '#121212' : '#fff');
    for (const c of layers.reverse()) bg = over(c, bg);
    return bg;
  };
  const all = [...document.body.querySelectorAll('*')].filter(e => !['SCRIPT', 'STYLE', 'TEMPLATE', 'NOSCRIPT'].includes(e.tagName));
  const seen = all.filter(visible);

  // Sideways scroll
  const W = document.documentElement.clientWidth, sw = document.documentElement.scrollWidth;
  if (sw > W + 1) {
    const wide = seen.filter(e => e.getBoundingClientRect().right > W + 1).slice(0, 3).map(desc).join(', ');
    add('errors', `Page scrolls sideways: ${sw}px content in ${W}px. Widest: ${wide}`);
  }

  // Text: contrast, size, hidden by animation
  const sizes = {}, fams = {}, low = {};
  let unknown = 0, hidden = 0, caps = 0, tinyCount = 0;
  for (const el of seen) {
    const own = [...el.childNodes].filter(n => n.nodeType === 3 && n.textContent.trim()).map(n => n.textContent.trim()).join(' ');
    if (!own || el.closest('svg')) continue;
    const s = getComputedStyle(el), px = parseFloat(s.fontSize);
    sizes[Math.round(px)] = (sizes[Math.round(px)] || 0) + 1;
    fams[s.fontFamily.split(',')[0].replace(/["']/g, '').trim()] = 1;
    if (px < 11) { if (tinyCount++ < 4) add('errors', `Text is ${px}px, too small to read`, el); }
    if (s.textTransform === 'uppercase' && px <= 14) caps++;
    if (s.webkitBackgroundClip === 'text' || s.backgroundClip === 'text') { add('warnings', 'Gradient or clipped text, a common generated look', el); continue; }
    if (el.closest('[disabled],[aria-disabled="true"],[aria-hidden="true"],[inert]')) continue;
    const op = faded(el);
    if (op < .05) { hidden++; continue; }
    const bg = backdrop(el);
    if (!bg) { unknown++; continue; }
    const fg = rgba(s.color).slice(); fg[3] *= op;
    const r = ratio(over(fg, bg), bg), big = px >= 24 || (px >= 18.66 && +s.fontWeight >= 700);
    if (r < (big ? 3 : 4.5)) {
      const key = s.color + bg.map(Math.round);
      if (!low[key]) low[key] = {r, need: big ? 3 : 4.5, el, n: 0};
      low[key].n++;
    }
  }
  for (const k in low) add('errors', `Contrast ${low[k].r.toFixed(2)}:1, needs ${low[k].need}:1 (${low[k].n} place${low[k].n > 1 ? 's' : ''})`, low[k].el);
  if (hidden) add('errors', `${hidden} text element(s) still invisible (opacity 0) after the page was scrolled through`);
  if (unknown) add('warnings', `${unknown} text element(s) sit over an image, gradient or floating layer: judge contrast in the screenshot`);

  // Controls
  const ctl = seen.filter(e => e.matches('a[href],button,input:not([type=hidden]),select,textarea,summary,[role=button],[role=tab],[role=switch],[role=checkbox]'));
  const need = touch ? 44 : 24; let small = 0, extra = 0;
  for (const el of ctl) {
    let r = el.getBoundingClientRect();
    const inline = el.tagName === 'A' && getComputedStyle(el).display === 'inline' && el.parentElement.innerText.trim().length > el.innerText.trim().length + 12;
    const lab = el.matches('input,select,textarea') && (el.closest('label') || (el.labels && el.labels[0]));
    let w = r.width, h = r.height;
    if (lab && el.matches('[type=checkbox],[type=radio]')) { const l = lab.getBoundingClientRect(); w = Math.max(w, l.width); h = Math.max(h, l.height); }
    if (!inline && (w < need - .5 || h < need - .5)) {
      if (Math.min(w, h) < 24) { if (small++ < 6) add('errors', `Tap target ${Math.round(w)}x${Math.round(h)}px, under the 24px minimum`, el); }
      else if (extra++ < 4) add('warnings', `Tap target ${Math.round(w)}x${Math.round(h)}px, aim for 44px on touch`, el);
    }
    const name = (el.innerText || '').trim() || el.getAttribute('aria-label') || el.getAttribute('aria-labelledby') || el.title || lab ||
      el.querySelector('img[alt]:not([alt=""]),svg title,[aria-label]') || (el.matches('[type=submit],[type=button],[type=reset]') && el.value);
    if (!name) add('errors', el.placeholder ? 'Field has only a placeholder, no label' : 'Control has no accessible name', el);
    if (touch && el.matches('input:not([type=checkbox]):not([type=radio]):not([type=range]):not([type=color]),select,textarea') && parseFloat(getComputedStyle(el).fontSize) < 16)
      add('warnings', 'Input text under 16px makes iOS Safari zoom in', el);
  }
  if (small > 6) add('errors', `...and ${small - 6} more tap targets under 24px`);
  if (extra > 4) add('warnings', `...and ${extra - 4} more tap targets under 44px`);

  // Pinned layers fighting each other or eating the screen
  const pins = seen.filter(e => getComputedStyle(e).position === 'fixed' && getComputedStyle(e).pointerEvents !== 'none' && faded(e) > .05);
  let covered = 0, clash = 0;
  pins.forEach((p, i) => {
    const r = p.getBoundingClientRect();
    if (r.width > W * .6 && r.height < innerHeight * .9) covered += Math.max(0, Math.min(r.bottom, innerHeight) - Math.max(r.top, 0));
    for (const q of pins.slice(i + 1)) {
      if (p.contains(q) || q.contains(p)) continue;
      const t = q.getBoundingClientRect(), w = Math.min(r.right, t.right) - Math.max(r.left, t.left), h = Math.min(r.bottom, t.bottom) - Math.max(r.top, t.top);
      if (w > 8 && h > 8 && clash++ < 4) add('errors', `Pinned element overlaps another pinned element, <${desc(q)}>`, p);
    }
  });
  if (covered > innerHeight * .25) add('warnings', `Pinned bars cover ${Math.round(covered / innerHeight * 100)}% of the screen height`);

  // Structure
  for (const i of seen.filter(e => e.tagName === 'IMG' && !e.hasAttribute('alt'))) add('errors', 'Image has no alt attribute', i);
  if (!document.documentElement.lang) add('errors', 'No lang on <html>');
  if (!document.querySelector('meta[name=viewport]')) add('errors', 'No viewport meta tag, so phones show a shrunken desktop page');
  const h1 = document.querySelectorAll('h1').length;
  if (h1 !== 1) add('warnings', `${h1} h1 headings, expected 1`);
  if (!document.querySelector('main,[role=main]')) add('warnings', 'No <main> landmark');

  // Drift and generated-look signals
  const tally = f => { const m = {}; for (const e of seen) { const v = f(getComputedStyle(e)); if (v) m[v] = (m[v] || 0) + 1; } return m; };
  const radii = tally(s => s.borderTopLeftRadius !== '0px' && !s.borderTopLeftRadius.includes('%') && parseFloat(s.borderTopLeftRadius) < 100 ? s.borderTopLeftRadius : '');
  const shadows = tally(s => s.boxShadow !== 'none' ? s.boxShadow : '');
  const nS = Object.keys(sizes).length, nF = Object.keys(fams).length, nR = Object.keys(radii).length;
  if (nS > 8) add('warnings', `${nS} font sizes in use, aim for about 6: ${Object.keys(sizes).join(', ')}`);
  if (nF > 3) add('warnings', `${nF} font families: ${Object.keys(fams).join(', ')}`);
  if (nR > 5) add('warnings', `${nR} corner radii: ${Object.keys(radii).join(', ')}`);
  if (Object.keys(shadows).length > 4) add('warnings', `${Object.keys(shadows).length} different shadows`);
  if (caps > 4) add('warnings', `${caps} small ALL-CAPS labels: keep only those that inform`);
  const emoji = seen.filter(e => e.matches('button,a,h1,h2,h3,li,span,div,i') && !e.children.length && /^\p{Extended_Pictographic}\uFE0F?$/u.test((e.textContent || '').trim()));
  if (emoji.length) add('warnings', `${emoji.length} emoji used as icons`, emoji[0]);
  const blur = seen.filter(e => { const s = getComputedStyle(e); return (s.backdropFilter || 'none') !== 'none'; }).length;
  if (blur > 3) add('warnings', `${blur} blurred glass panels`);
  out.stats = {fontSizes: Object.keys(sizes).map(Number), fonts: Object.keys(fams), radii: Object.keys(radii), controls: ctl.length};
  return out;
}
"""

LOOPS = """() => document.getAnimations().filter(a => a.playState === 'running' && a.effect &&
  a.effect.getComputedTiming().iterations === Infinity).map(a => a.animationName || 'script animation')"""

FOCUS = """() => { const e = document.activeElement; if (!e || e === document.body) return null;
  const pick = n => { const s = getComputedStyle(n); return [s.outlineStyle, s.outlineWidth, s.outlineColor, s.boxShadow, s.borderColor, s.backgroundColor, s.textDecorationLine].join('|'); };
  const on = pick(e), wrap = e.parentElement ? pick(e.parentElement) : '';
  const tag = e.tagName.toLowerCase() + ' "' + (e.innerText || e.getAttribute('aria-label') || e.name || '').trim().slice(0, 30) + '"';
  e.blur(); const same = on === pick(e) && wrap === (e.parentElement ? pick(e.parentElement) : ''); e.focus(); return {tag, same}; }"""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("target")
    ap.add_argument("--out", default="ui-check")
    ap.add_argument("--dark", action="store_true", help="render in dark mode")
    a = ap.parse_args()
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("Playwright is missing. Run: pip install playwright && playwright install chromium")
        return 2
    url = a.target
    if "://" not in url:
        p = pathlib.Path(url).resolve()
        if not p.is_file():
            print(f"File not found: {p}")
            return 2
        url = p.as_uri()
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    report, total = {}, 0
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for name, w, h in VIEWS:
            touch = name != "desktop"
            ctx = browser.new_context(viewport={"width": w, "height": h}, has_touch=touch, is_mobile=touch,
                                      device_scale_factor=2 if name == "phone" else 1,
                                      color_scheme="dark" if a.dark else "light")
            page = ctx.new_page()
            fails = []
            page.on("pageerror", lambda e: fails.append(f"Script error: {e}"))
            try:
                page.goto(url, wait_until="load", timeout=30000)
            except Exception as e:
                print(f"Could not open {url}: {str(e).splitlines()[0]}")
                return 2
            page.wait_for_timeout(1200)
            page.screenshot(path=str(out / f"{name}-first-screen.png"))
            # Scroll through so lazy content and entrance animations have their chance to run.
            page.evaluate("""async () => { const s = innerHeight * .7; for (let y = 0, n = 0; y < document.documentElement.scrollHeight && n < 60; y += s, n++) {
                scrollTo({top: y, behavior: 'instant'}); await new Promise(r => setTimeout(r, 120)); }
                scrollTo({top: 0, behavior: 'instant'}); await new Promise(r => setTimeout(r, 700)); }""")
            res = page.evaluate(JS, touch)
            res["errors"] += fails
            page.screenshot(path=str(out / f"{name}-full.png"), full_page=True)
            if name == "desktop":
                missing, done = [], set()
                for _ in range(25):
                    page.keyboard.press("Tab")
                    f = page.evaluate(FOCUS)
                    if not f or f["tag"] in done:
                        break
                    done.add(f["tag"])
                    if f["same"]:
                        missing.append(f["tag"])
                if missing:
                    res["errors"].append(f"No visible focus style on: {', '.join(missing[:5])}")
                page.emulate_media(reduced_motion="reduce")
                page.reload(wait_until="load")
                page.wait_for_timeout(800)
                loops = page.evaluate(LOOPS)
                if loops:
                    res["errors"].append(f"Still looping with reduced motion on: {', '.join(sorted(set(loops)))}")
            else:
                loops = page.evaluate(LOOPS)
                if len(loops) > 1:
                    res["warnings"].append(f"{len(loops)} endless animations running: {', '.join(sorted(set(loops)))}")
            report[name] = res
            total += len(res["errors"])
            ctx.close()
        browser.close()
    for name, r in report.items():
        print(f"\n== {name}: {len(r['errors'])} errors, {len(r['warnings'])} warnings")
        for e in r["errors"]:
            print("  ERROR  ", e)
        for x in r["warnings"]:
            print("  warning", x)
    print(f"\nFonts: {', '.join(report['desktop']['stats']['fonts'])}   Sizes: {report['desktop']['stats']['fontSizes']}")
    (out / "report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False))
    print(f"Screenshots and report.json are in {out}/ . Open them: this script cannot see dull, missing or covered content.")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
