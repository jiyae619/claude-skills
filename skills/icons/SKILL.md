---
name: icons
description: Icon library reference and selection guide. Browse curated indie and popular icon libraries, get recommendations based on project vibe, find specific icons across libraries.
user_invocable: true
---

# Icon Library Reference

## Usage

- `/icons` — show the full library catalog
- `/icons [search term]` — find icons matching a concept across libraries
- `/icons [library name]` — details about a specific library
- `/icons recommend [vibe]` — get library recommendations for a design direction

## Default Libraries (Use First)

### Apple SF Symbols
- **Style**: Native macOS/iOS system icons
- **When**: Any Apple-platform project, SSR (macOS app)
- **Access**: Built into Xcode, `systemName:` in SwiftUI
- **Strengths**: Variable weight, multicolor, accessibility built-in, 5000+ symbols
- **CDN/Package**: Native to Apple platforms

### Material Icons / Material Symbols
- **Style**: Google's design system icons
- **When**: Web projects, cross-platform, default choice
- **Variants**: Outlined, Rounded, Sharp, Two-tone
- **CDN**: `fonts.googleapis.com/css2?family=Material+Symbols+Outlined`
- **Package**: `@material-design-icons/svg`
- **Strengths**: Massive coverage, consistent, well-maintained

## Well-Crafted Indie Libraries

### Lucide
- **Style**: Clean, minimal, consistent 24x24 stroked icons
- **Vibe**: Modern SaaS, clean interfaces
- **Count**: 1500+
- **Package**: `lucide-react`, `lucide-vue`, `lucide-svelte`
- **Site**: lucide.dev
- **Why it's great**: Fork of Feather Icons with active maintenance, great tree-shaking

### Phosphor Icons
- **Style**: Flexible, six weights (thin, light, regular, bold, fill, duotone)
- **Vibe**: Friendly, approachable, versatile
- **Count**: 1200+ in 6 weights
- **Package**: `@phosphor-icons/react`, `phosphor-icons`
- **Site**: phosphoricons.com
- **Why it's great**: Weight flexibility means one library adapts to many vibes

### Radix Icons
- **Style**: Crisp 15x15, designed for UI components
- **Vibe**: Minimal, precise, developer-focused
- **Count**: 300+
- **Package**: `@radix-ui/react-icons`
- **Site**: icons.radix-ui.com
- **Why it's great**: Designed specifically for component libraries, pixel-perfect at small sizes

### Tabler Icons
- **Style**: 24x24, configurable stroke width
- **Vibe**: Clean, professional, versatile
- **Count**: 5000+
- **Package**: `@tabler/icons-react`
- **Site**: tabler.io/icons
- **Why it's great**: Huge coverage with consistent quality, configurable stroke

### Heroicons
- **Style**: Tailwind team's icon set, 24x24 and 20x20
- **Vibe**: Clean, modern, pairs perfectly with Tailwind
- **Variants**: Outline (24x24), Solid (24x24), Mini (20x20), Micro (16x16)
- **Package**: `@heroicons/react`
- **Site**: heroicons.com
- **Why it's great**: Official Tailwind companion, four size variants

## Specialized / Artistic Libraries

### Remix Icon
- **Style**: Neutral, versatile, system-style
- **Count**: 2800+
- **Package**: `remixicon`
- **Site**: remixicon.com
- **Note**: Good coverage of editor, media, and business icons

### Iconoir
- **Style**: Aesthetic, slightly rounded, hand-crafted feel
- **Vibe**: Indie, warm, personal
- **Count**: 1500+
- **Package**: `iconoir-react`
- **Site**: iconoir.com
- **Why it's great**: Beautiful default aesthetic, great for portfolio/personal projects

### Untitled UI Icons
- **Style**: Premium SaaS aesthetic
- **Vibe**: Enterprise, polished, Figma-first
- **Count**: 1100+
- **Site**: untitledui.com/icons
- **Note**: Paid but extremely high quality

### Simple Icons
- **Style**: Brand/logo icons
- **Count**: 3000+ brand icons
- **Package**: `simple-icons`
- **Site**: simpleicons.org
- **When**: Social media links, tech stack badges, integrations

## Vibe-to-Library Mapping

| Vibe | Primary | Secondary |
| --- | --- | --- |
| Clinical / Precise | Radix Icons | Lucide |
| Warm / Approachable | Phosphor (regular) | Iconoir |
| Bold / Confident | Phosphor (bold/fill) | Tabler |
| Minimal / Quiet | Lucide | Heroicons outline |
| Native Apple | SF Symbols | — |
| Enterprise SaaS | Heroicons | Untitled UI |
| Indie / Craft | Iconoir | Phosphor (duotone) |
| Playful | Phosphor (duotone) | Remix Icon |
| Accessibility-forward | SF Symbols | Material Symbols |

## For SSR Specifically

The SSR project is a **macOS native app** — use **SF Symbols** for the app itself. For the **landing page/web presence**, start with **Material Symbols** (outlined) and explore **Lucide** or **Phosphor** depending on the vibe direction chosen.
