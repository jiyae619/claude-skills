<!-- source: vibedesignlab.net/dictionary/design-movement, extracted 2026-12-09. English by model translation; Korean names kept as aliases. Read by explore only. -->
# Design Movement: Functionalism stream (functionalist) (part 3 of 4)

## Material You (머티리얼 유)  `material-you`
- stream: functionalist
- era: emerged: 2021; peak: 2023; revival: None
- origin: US-West
- oneLiner: A personalized third-generation material that extracts a palette from the user's wallpaper
- thesis: A reference model for teams that want to dynamically generate per-user color tokens from the same component set.
- context: Unveiled at Google I/O 2021. Internal codename Monet. Shipping from Android 12 and Pixel 6, it analyzes wallpaper colors in real time and rebuilds all system UI and app colors. Material's philosophy shifted once, toward "the system adapts to the user."
- visualCues: Dynamic Color palette; Large rounded buttons and widgets; Enlarged states and inactive contrast; Expressive motion; Large rounded corners
- antithesis: Material 1.0's enforced fixed brand palette
- lenses: region: US-West (Based in Google Mountain View.); dsFit: High (M3 tokens and the MCP color extraction algorithm are public, so porting into a system is easy.); cost: Mid (Properly implementing a per-user dynamic color pipeline on web and apps requires additional engineering.)
- crossRefs: material-design; fluent-design
- revivalOf: material-design
- sources: {"tier": 1, "url": "https://m3.material.io/", "note": "Google official M3 site."}; {"tier": 1, "url": "https://blog.google/products/android/android-12/", "note": "Google official Android 12 blog."}; {"tier": 2, "url": "https://en.wikipedia.org/wiki/Material_Design", "note": "Chronology cross-check."}
- _notes: Material You and Material Design 3 (M3) are different names for the same system. The internal algorithm name "Monet" is confirmed.
- exemplar: Material You (M3) light reference / Google / 2021 / site. The official reference screen showing the palette rebuild when Dynamic Color is applied. https://commons.wikimedia.org/wiki/File:Material_you_light.png
- exemplar: Android 12 on Pixel 6 / Google / 2021 / OS. The first OS to ship Material You. Principles are stated in the official blog announcement. https://blog.google/products/android/android-12/
- exemplar: Google Workspace Android app redesign / Google / 2021 / app. A case where the Workspace official blog records the stages of applying Material You. https://workspaceupdates.googleblog.com/2021/09/material-you-for-android.html

## Swiss Revival 2.0 (스위스 리바이벌 2.0)  `swiss-revival-2-0`
- stream: functionalist
- era: emerged: 2018; peak: 2022; revival: None
- origin: Global; Swiss
- oneLiner: Editorial Swiss style returning in the age of web typography
- thesis: The basic form for editorial teams who want to port 1960s Swiss principles directly to the web with grotesques, variable fonts, and CSS Grid.
- context: As variable fonts, CSS Grid, and grotesques from independent foundries such as Pangram Pangram and Klim became popular, editorial and brand sites have pulled Swiss principles back out since the late 2010s. A Kinfolk/Are.na-style editorial sensibility was reproduced on the web.
- visualCues: Neo-grotesques (Inter, Neue Haas Grotesk, GT America); Asymmetric placement on a manually configured grid; Large numerals and labels; Minimal decoration, sectioning with only lines and spacing; Black and white + a single accent color
- antithesis: Rich gradient and illustration landing pages of the mid-2010s
- lenses: region: Global (Spread without national identity, centered on independent foundries and editorial media.); dsFit: High (Can be systematized immediately once grid and type tokens are set.); cost: Low (Apart from paid typeface costs, almost no separate assets are needed.)
- crossRefs: swiss-style; editorial-utilitarian
- revivalOf: swiss-style
- sources: {"tier": 2, "url": "https://en.wikipedia.org/wiki/Swiss_Style_(design)", "note": "Swiss style overview (for confirming origins)."}; {"tier": 2, "url": "https://www.printmag.com/featured/swiss-style-principles-typefaces-designers/", "note": "PRINT Magazine: principles, typefaces, and designer context."}; {"tier": 2, "url": "https://blazetype.eu/blog/swiss-modernism/", "note": "Blaze Type: Swiss modernism and the lineage of typeface design."}
- _notes: "Swiss Revival 2.0" is a name in common industry use, but there is no official manifesto document. A movement for which Tier 1 sourcing is hard to obtain.
- exemplar: Inter / Rasmus Andersson / 2016 / product. The de facto default neo-grotesque of 2020s editorial and product web. https://github.com/rsms/inter
- exemplar: IBM Plex Sans / IBM / Mike Abbink / 2017 / product. An open neo-grotesque adopted by corporate brands. A case of corporate application of Swiss principles. https://commons.wikimedia.org/wiki/File:IBM_Plex_Sans_sample.svg
- exemplar: Neue Haas Grotesk / Christian Schwartz (1957 Max Miedinger original) / 2010 / product. A digital revival of the Helvetica original. The modern web version of the original Swiss typeface. https://commons.wikimedia.org/wiki/File:Neue_Haas_Grotesk_Text_Pro_typeface_specimen.svg

## Editorial Utilitarian (에디토리얼 유틸리테리언)  `editorial-utilitarian`
- stream: functionalist
- era: emerged: 2020; peak: 2024; revival: None
- origin: US-West; Global
- oneLiner: A tool-brand style that builds product trust through type, monochrome, and fine detail
- thesis: A reference for teams building tools for developers and designers who want to convey trust and quality with only type and spacing.
- context: A tone that converged in sites and products Linear, Vercel, and Stripe released around 2020. Common traits are custom typefaces (Geist, Inter Display, Söhne), monochrome + 1 to 2 accent colors, hairline borders, and subpixel alignment. It ported an editorial layout sensibility into utility products.
- visualCues: Monochrome + single accent; Custom variable typeface; Hairline borders that feel under 1px; Delicate micro-interactions; Left alignment and tight line spacing
- antithesis: Illustration-centered marketing design of late-2010s SaaS
- lenses: region: US-West (Spread worldwide, centered on SF and New York product brands.); dsFit: Mid (Tokenization is possible, but the cost of keeping fine details (subpixel, motion) consistent is not small.); cost: Mid (Custom typefaces and fine motion are the core of the polish, so copying without that investment looks cheap.)
- crossRefs: swiss-revival-2-0; minimalism-digital; k-fintech-minimal
- revivalOf: swiss-style
- sources: {"tier": 1, "url": "https://vercel.com/design/guidelines", "note": "Vercel official design principles."}; {"tier": 1, "url": "https://linear.app/now/behind-the-latest-design-refresh", "note": "Linear official design refresh retrospective."}; {"tier": 2, "url": "https://blog.logrocket.com/ux-design/linear-design/", "note": "LogRocket: Linear design analysis."}
- _notes: Not an official name but an industry observation term. The official design documents of Linear, Vercel, and Stripe are the Tier 1 sources.
- exemplar: Stripe / Stripe / 2016 / product. The book-style representative of editorial utilitarianism, pairing Ivar serif with a sans-serif. https://commons.wikimedia.org/wiki/File:Stripe_Logo,_revised_2016.svg
- exemplar: Vercel / Vercel / 2020 / product. A developer tool brand that defined the utilitarian tone with a hairline geometric logo. https://commons.wikimedia.org/wiki/File:Vercel_logo_black.svg
- exemplar: Linear brand site / Linear / 2022 / site. The reference point of utilitarian aesthetics through type, delicate motion, and monochrome. https://linear.app/

