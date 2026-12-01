# Profile design

Updated December 1, 2026.

## Direction

A typography-led developer profile. Identity comes first, product evidence second, and contribution history third. The page uses GitHub’s own canvas and native body text; the masthead has no panel, background color, illustration crop, or marketing slogan. A single terracotta punctuation mark provides the accent.

The desktop masthead is 1200 × 428. A separately composed 640 × 312 masthead keeps the name readable on narrow screens. Both have light and dark variants selected with supported picture media queries. Name, metadata, and discipline labels have fixed alignment and a single sans-serif family.

Project previews are actual published product imagery: Notch Player’s public demo image and a locally captured CARRICK product tour. Complete image bounds are preserved with `preserveAspectRatio="xMidYMid meet"`. A desktop spread places them side by side, while a dedicated mobile spread stacks them. Project descriptions, technology, and links remain native text and can be read independently of the imagery.

The primary content is short. Four recent projects are followed by recent upstream PRs. Research, team attribution, evaluation caveats, and project maturity notes are accessible in disclosure sections. Kintsugi is excluded.

## Design references applied

- [GitHub Primer’s designer checklist](https://primer.style/accessibility/tools-and-resources/checklists/designer-checklist/): a sequential heading structure, accessible image alternatives, descriptive links, and concise sections. The masthead is the single H1, named through its image alternative.
- [Carbon spacing](https://www.carbondesignsystem.com/building-blocks/foundations/spacing/overview): a repeated spacing scale and alignment relationships. Product images share a 32 px desktop gutter; GitHub owns native text spacing.
- [Material typography](https://m3.material.io/styles/typography/applying-type): display and body have distinct roles. The oversized name supplies identity; body copy uses GitHub’s own readable text styles. No decorative phrases compete with project content.
- [WCAG contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum): masthead primary, secondary, and accent colors are checked against GitHub’s default light and dark canvases. Ordinary text targets at least 4.5:1.
- [Primer resizing and spacing](https://primer.style/accessibility/design-guidance/text-resize-and-spacing/): essential descriptions remain native, resizable text. The mobile artwork is composed for its actual aspect ratio instead of shrinking the desktop layout.
- [GitHub formatting](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/quickstart-for-writing-on-github): supported headings, pictures, links, and details; no custom README CSS or JavaScript.

## Assets and provenance

`python3 scripts/build_profile.py` generates four mastheads and two responsive image spreads using only the standard library. Product PNG bytes are embedded unchanged into the SVG composition.

- `assets/profile/notch-preview.png`: copied from [Notch Player’s public social preview](https://github.com/andy1924/notch-player/blob/main/assets/social-preview.png), blob `f4b64123c6689b330b3ad44faf96634a015781de`. Uses demo tracks.
- `assets/profile/carrick-preview.png`: browser capture of the `.product-window` in the public CARRICK landing page, using synthetic pump-station data. Source blobs: HTML `6e2aea0e750fc4d665540634513fe28ca328e2a2`, CSS `30ed94c2e600c4b0bfc4cfaa1cc74c7193c0af59`, JavaScript `5f24ebbbef46f35596084cfe8d216d99b47297be`. Captured December 1, 2026. No account data, server credentials, or private workspace state is included.

Previous notebook artwork remains in Git history and the original assets. The replaced editorial cover files are removed to avoid maintaining an unused competing design system.

## Verification

Inspect the rendered profile with GitHub’s actual stylesheet in both themes, at desktop, 390 px, and 320 px widths. Check image decoding, selected picture sources, overflow, accessible H1 naming, links, and disclosure content. Generated review screenshots remain local and ignored.

Repository descriptions and upstream PRs retain the verified sources from the preceding content refresh. PRs are presented as pull requests without claims about merged status. New work in this revision changes presentation and copy length rather than adding unverified achievements.
