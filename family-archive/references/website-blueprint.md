# Interactive Archival Website Blueprint

Build a fast, warm, **zero-backend archival web app** using **React 19 + Vite + `lucide-react`**, driven by a single `src/data/familyTree.json` file and compilable into **one portable offline HTML file** you can send to any relative.

---

## 1. Visual Design System (Warm Archival Parchment)

```css
:root {
  --bg-canvas: #f5f2ea;
  --bg-surface: #fbf9f3;
  --bg-elevated: #f0ece3;
  --bg-card: #fcfaf5;
  --bg-hover: #ebe6d9;
  --border-subtle: #e3ddd0;
  --border-medium: #d6cebd;
  --border-strong: #a69b83;

  --ink-primary: #252921;
  --ink-secondary: #505449;
  --ink-muted: #616354;
  --accent-gold: #61502c;
  --accent-gold-dim: #eae2ce;

  /* Confidence Tier Badges */
  --tier-proven: #315f49;      --tier-proven-bg: #deebdf;
  --tier-strong: #6a4d20;      --tier-strong-bg: #f3e8ce;
  --tier-moderate: #35536b;    --tier-moderate-bg: #e1ebf0;
  --tier-speculative: #634771; --tier-speculative-bg: #efe5f2;
  --tier-conflict: #923f31;    --tier-conflict-bg: #f5e5df;

  /* Soft Branch Colors (customize per family!) */
  --branch-1: #e2cba5;
  --branch-2: #bdd0b6;
  --branch-3: #bcced7;
  --branch-4: #dec1b8;
  --branch-5: #d6c9dd;
  --branch-root: #e6dac1;

  --font-serif: 'Iowan Old Style', 'Palatino Linotype', 'Book Antiqua', Georgia, serif;
  --font-sans: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', sans-serif;
  --font-rtl: 'Heebo', 'Arial Hebrew', sans-serif;
  --font-mono: 'SFMono-Regular', Menlo, Monaco, Consolas, monospace;
}
```

---

## 2. Recommended File Structure

```text
app/
├── index.html
├── package.json              # react 19, react-dom 19, lucide-react, vite 6
├── vite.config.js
├── scripts/
│   └── build-offline.mjs     # Inlines built JS + CSS into one standalone Archive.html
└── src/
    ├── main.jsx
    ├── App.jsx               # Shell, topbar, tabs, Research dropdown, Export menu, EN/HE toggle
    ├── styles/theme.css
    ├── data/
    │   ├── familyTree.json   # Canonical data (see data-contract.md)
    │   ├── researchUpdates.json
    │   └── profileArtifacts.json
    ├── utils/
    │   ├── treeData.js       # Hooks, indexing, search matcher, pedigree-collapse helpers
    │   ├── i18n.js           # Optional LTR/RTL dictionary (e.g. EN + HE)
    │   └── exportUtils.js    # One-click GEDCOM 5.5.1 + JSON download (with privacy mask)
    └── components/
        ├── FanChartView.jsx          # Concentric SVG Ahnentafel fan (click to inspect / refocus root)
        ├── PedigreeGraphView.jsx     # Interactive DAG handling pedigree collapse cleanly
        ├── MapView.jsx               # Geographic pins & migration arcs across historical towns
        ├── FamilyBookView.jsx        # Readable generational narrative with inline citations
        ├── ArtifactsGalleryView.jsx  # Searchable scans, photos & documents with lightbox
        ├── ArchiveRecordsView.jsx    # Timeline & Places explorer
        ├── EvidenceLogView.jsx       # 4-tier confidence audit + Conflict Ledger table
        ├── ResearchUpdatesView.jsx   # Chronological research log & breakthroughs
        ├── YdnaLineView.jsx          # Direct patrilineal chain & earliest-surname tracker
        ├── FilterBar.jsx             # ⌘K instant search + branch / town / generation / tier filters
        └── DetailDrawer.jsx          # Slide-over profile with dates, family links, sources, badges
```

---

## 3. Must-Have UX Details That Beat Basic Trees

1. **Click-to-refocus Root:** Let visitors set *any* ancestor as the center of the Fan Chart or Pedigree Graph, with a `"Back to <Proband>"` reset button in the topbar.
2. **Pedigree Collapse Support:** If the same couple appears twice via cousin marriage (e.g., Ahnentafel #55/#57), show a subtle badge (`×2`) instead of duplicating their record.
3. **Quarantined Candidates Drawer/Filter:** Render `[MODERATE]` and `[SPECULATIVE]` candidate nodes distinctly (dashed borders or muted tint) so visitors immediately see what is proven vs. under investigation.
4. **Conflict Highlighting:** Flag people who have an open conflict in `conflicts[]` right inside their Detail Drawer with side-by-side conflicting values and the planned next test.
5. **Global `⌘K` / `Ctrl+K` Search:** Matches display name, Hebrew/alternate names, *kinnuim*, towns, and Ahnentafel numbers.
6. **Optional Bilingual / RTL Toggle:** Wrap `.app-shell` in `dir={isRtl ? 'rtl' : 'ltr'} lang={lang}` and use CSS logical properties (`margin-inline-start`, `inset-inline-end`) so English and Hebrew/Arabic layouts flip cleanly.
7. **URL Hash State (optional upgrade):** Sync `?person=I12&tab=fan` so relatives can share deep links to specific ancestors.
8. **Mobile-Friendly Layout:** Stack the topbar cleanly on narrow screens, allow pinch/button zoom on the SVG Fan Chart, and make the Detail Drawer a bottom sheet on `<768px`.

---

## 4. Single-File Offline HTML Bundler (`scripts/build-offline.mjs`)

Run `"build": "vite build && node scripts/build-offline.mjs"` so anyone can double-click `<Family> Archive.html` **with no server or internet**:

```js
import { readFile, writeFile } from 'node:fs/promises';

const dist = new URL('../dist/', import.meta.url);
const template = await readFile(new URL('index.html', dist), 'utf8');
const scriptTag = /<script\b[^>]*\bsrc="([^"]+)"[^>]*><\/script>/g;
const styleTag = /<link\b[^>]*\brel="stylesheet"[^>]*\bhref="([^"]+)"[^>]*>/g;
const scripts = [...template.matchAll(scriptTag)];
const styles = [...template.matchAll(styleTag)];

if (scripts.length !== 1 || styles.length !== 1 || template.includes('rel="modulepreload"')) {
  throw new Error('Offline archive requires a single JS bundle and stylesheet.');
}

const [[scriptMarkup, scriptPath]] = scripts;
const [[styleMarkup, stylePath]] = styles;
const [script, style] = await Promise.all(
  [scriptPath, stylePath].map((p) => readFile(new URL(p.replace(/^\//, ''), dist), 'utf8'))
);

const html = template
  .replace(scriptMarkup, () => '')
  .replace(styleMarkup, () => `<style>${style.replace(/<\/style/gi, '<\\/style')}</style>`)
  .replace(
    '</body>',
    () => `  <script type="module">\n${script.replace(/<\/script/gi, '<\\/script')}\n    </script>\n  </body>`
  );

await writeFile(new URL('../../Family Archive.html', import.meta.url), html);
```

> **Tip:** Avoid `vite-plugin-singlefile` unless needed—the 25-line script above has zero extra dependencies! Note that some browsers block ES modules over `file://` if `crossorigin` or external fonts fail; keep fonts system-stacked with graceful fallbacks and test opening the generated HTML directly in your browser.
