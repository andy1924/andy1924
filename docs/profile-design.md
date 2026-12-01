# Profile visual system

Updated December 1, 2026.

## Direction

A typographic engineering portfolio, with an architectural A as its signature. The oversized wordmark is retained, while a layered vector extrusion gives the identity a distinctive physical form. Terracotta is the single accent. Every asset has a transparent canvas so the graphics sit directly on GitHub’s native page rather than inside an unrelated panel.

The initial A uses the actual Arial-BoldMT glyph outline at 1000 em, including its cap height and advance, matching the surrounding name. A shallow extrusion extends to the left with a copper material gradient and six fine contour ribs. Its front face remains fixed on the baseline; only edge highlights animate over eight seconds. Reduced-motion preferences stop those highlights. The name and all project information remain continuously visible.

A linked contact wordmark closes the page using the same type, accent, and fine rule as the header. The native opportunity statement and contact links remain available below it.

Four project rows use the same number, typography, baseline, category, arrow, and alignment. Their schematics communicate the actual subject of each project: music/playback for Notch Player, staged activities for CARRICK, focus navigation for BRAVIA TV Launcher, and satellite field contours for Khetify. The diagrams are conceptual illustrations rather than product screenshots. No screenshot strip is used.

## Responsive composition

Desktop mastheads use a 1200 × 552 viewBox; mobile mastheads are separately composed at 640 × 410. The animated A is the actual first letter of Arnav, scaled to the surrounding type’s cap height and aligned to its baseline. The font glyph keeps its original orientation while its extrusion extends left, away from the remaining letters. The separate corner monogram is removed. The letter receives the same integration on mobile. Project rows have separate desktop and mobile compositions: mobile puts the number, title, and category across the available width and omits the desktop schematic to preserve legibility.

The README uses one H1 and four linked H3 project headings. Image alternatives provide their accessible names. Descriptions, technology emphasis, repository links, research attribution, project notes, and contribution history remain native HTML/Markdown. All four project images link directly to their repositories.

## Design references applied

- [GitHub Primer designer checklist](https://primer.style/accessibility/tools-and-resources/checklists/designer-checklist/): sequential headings, accessible image alternatives, descriptive links, and concise sections.
- [Carbon spacing](https://www.carbondesignsystem.com/building-blocks/foundations/spacing/overview): repeated spacing and alignment relationships. All project rows use a common construction; GitHub controls the surrounding native text spacing.
- [Material typography](https://m3.material.io/styles/typography/applying-type): identity, project titles, metadata, and body text have distinct roles. A single sans-serif family handles display typography; monospace is limited to indices and the username.
- [WCAG contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum): primary, secondary, and accent text target 4.5:1 against the default GitHub light and dark canvases. Fine construction lines and schematics are decorative.
- [Primer resizing and spacing](https://primer.style/accessibility/design-guidance/text-resize-and-spacing/): dedicated mobile compositions and native descriptions preserve usable text at small widths.
- [GitHub formatting](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/quickstart-for-writing-on-github): supported headings, pictures, links, and disclosures; no page CSS or JavaScript. Self-contained SVG animation is limited to decorative artwork.

## Source and maintenance

`python3 scripts/build_profile.py` builds four mastheads, sixteen project headers, and four contact wordmarks from the Python standard library. Geometry, palettes, content, animation, and responsive composition are reproducible from this source. No external fonts, raster images, image services, analytics, or badge services are needed.

Only SVG assets referenced by the README, the generator, and these notes are published. Legacy notebook artwork remains available separately. Kintsugi remains excluded. Project descriptions and recent upstream PR references retain the verified sources from the earlier content refresh; no additional achievements or merged-PR claims are introduced by the redesign.

## Verification

Inspect the rendered profile using GitHub’s actual styles in both themes at desktop, 390 px, and 320 px widths. Check image loading, responsive source selection, overflow, all five accessible image headings, and project-link targets. Compare normal-motion frames and verify a stable reduced-motion frame. Generated review artifacts remain local and ignored.
