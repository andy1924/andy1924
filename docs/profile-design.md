# Profile design

Updated December 1, 2026. The GitHub profile is an editorial notebook: warm paper, forest ink, copper accents, a serif display voice, and restrained technical drawings. Native GitHub text carries the identity, project descriptions, navigation, and calls to action.

## Research translated into decisions

- [GitHub Primer designer checklist](https://primer.style/accessibility/tools-and-resources/checklists/designer-checklist/): sequential headings, concise sections, descriptive links, text alternatives, and content available outside illustrations. The README uses one H1, H2 sections, H3 project headings, and native text for all essential facts.
- [Carbon spacing](https://www.carbondesignsystem.com/building-blocks/foundations/spacing/overview): repeat a small spacing scale rather than choosing independent offsets. Cover assets share a 32 px inset, repeated rules, aligned category labels, and consistent illustration bounds. GitHub controls the actual README spacing.
- [Material typography](https://m3.material.io/styles/typography/applying-type): use expressive typography for short display statements and readable body type for descriptions. Georgia is restricted to display/decorative annotations; actual descriptions remain native GitHub text.
- [WCAG contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum): at least 4.5:1 for ordinary text and 3:1 for large text. Check each theme's primary, secondary, and accent text against the cover backgrounds. Fine grids and separator lines are decorative.
- [Primer resizing and spacing](https://primer.style/accessibility/design-guidance/text-resize-and-spacing/): preserve readable, resizable text. Artwork is supplemental, not a screenshot of the README. Essential descriptions remain HTML/Markdown rather than embedded into images.
- [GitHub formatting](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/quickstart-for-writing-on-github): use supported Markdown, HTML, and picture elements for light/dark artwork. No custom README CSS or JavaScript.

## Artwork

Run `python3 scripts/build_profile.py` to rebuild the ten self-contained SVG assets in `assets/editorial/`. The generator uses the standard library, and retains the original approved desk artwork from the existing tracked header SVG without altering its raster bytes. New project drawings are editable vectors, conceptual rather than screenshots. No external fonts, analytics, badge services, or runtime image services are required.

Color tokens, in generator order: background, primary ink, secondary ink, decorative line, copper accent, illustration wash, illustration panel. Light and dark themes share geometry and content.

Projects use a single-column reading order with wide, compact illustration plates. This keeps native project text at full width on phones, avoids layout tables, and preserves the same hierarchy on desktop. All critical text remains visible if artwork is unavailable, and all images have text alternatives. Desktop and narrow mobile previews are checked in both themes.

## Content sourcing

Project descriptions were checked against the public default-branch READMEs of Notch Player, BRAVIA TV Launcher, Khetify, Kintsugi, CARRICK, and Graph-RAG. Upstream PRs were found using `author:andy1924 -user:andy1924`, sorted by recent updates. Contributions are described as pull requests without assuming merged status. Existing team attribution and research limitations are retained.

Only the profile README, design notes, artwork generator, and explicitly allowed profile assets are intended for this repository. Local resume files, generated review previews, private data, and other workspace material stay ignored.
