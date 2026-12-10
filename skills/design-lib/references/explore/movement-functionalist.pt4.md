<!-- source: vibedesignlab.net/dictionary/design-movement, extracted 2026-12-09. English by model translation; Korean names kept as aliases. Read by explore only. -->
# Design Movement: Functionalism stream (functionalist) (part 4 of 4)

## Bento Grid (벤토 그리드)  `bento-grid`
- stream: functionalist
- era: emerged: 2023; peak: 2024; revival: None
- origin: JP; US-West
- oneLiner: An asymmetric modular tile layout from the Japanese bento box
- thesis: A tool for landing and presentation teams who want to express visual priority through size and weight for several features on one screen.
- context: Apple applied asymmetric tile compositions heavily in its WWDC 2023 keynote summary slides, the internal name "bento" leaked, and it spread across the industry. The roots are the compartment composition of the Japanese bento box; digitally it appeared earlier in 1980s Japanese magazine and PC magazine layouts.
- visualCues: Asymmetric card sizes; Rounded corners; Single message per card; Large image or number + short label; One view of roughly 6 to 9 boxes
- antithesis: Uniform grid with repeated same-size cards
- lenses: region: JP (Originates in the bento box's compartment composition; US-West (Apple) popularized its digital application.); dsFit: Mid (The card component itself can be tokenized, but the asymmetric placement is custom per page.); cost: Mid (Custom visuals per card (3D, video) raise asset production cost.)
- crossRefs: material-design; editorial-utilitarian
- sources: {"tier": 1, "url": "https://developer.apple.com/videos/play/wwdc2023/101/", "note": "Apple Developer official WWDC 2023 keynote."}; {"tier": 2, "url": "https://www.deck.gallery/deck/wwdc-23-apple-developer-conference-bento-slides", "note": "Deck.Gallery: WWDC23 bento slide analysis."}; {"tier": 2, "url": "https://bentogrids.com/", "note": "Bentogrids industry spread index."}
- _notes: The internal name "Bento" is known from an observer leak, not an official Apple announcement. The primary source is the keynote video itself.
- exemplar: Apple WWDC 2023 keynote summary slide / Apple / 2023 / poster. The original source, applied in an official Apple keynote. The point where the name "bento" became popular. https://developer.apple.com/videos/play/wwdc2023/101/
- exemplar: FEM Bento Grid (MIT community implementation) / Hicham Abderrahim / 2024 / site. A representative implementation of the Frontend Mentor challenge. Shows how the pattern is replicated in open source. https://github.com/hichamweblog/FEM-Bento-Grid
- exemplar: Bento Generator / Arun Temme / 2024 / site. A case of the bento grid becoming a tool. Evidence of the pattern's industry spread. https://github.com/aruntemme/bento-generator

## K-Fintech Friendly Minimal (K-핀테크 친화 미니멀)  `k-fintech-minimal`
- stream: functionalist
- era: emerged: 2018; peak: 2023; revival: None
- origin: KR
- oneLiner: The "friendly simplicity" standard of Korean finance apps since Toss
- thesis: A Korean mobile simplification formula that softens finance's stiffness without losing information density.
- context: After the success of Toss (Viva Republica)'s easy money transfer, Korean mobile finance apps, including KakaoBank, Toss Bank, and K Bank, formed a shared grammar of a single CTA, large numerals, friendly sentence-style copy, and one or two accent colors. Toss announces this philosophy yearly at its Simplicity conference.
- visualCues: One task per screen; Large display of numbers and amounts; Friendly sentence-style copy; Single accent color (Toss blue, etc.); Large buttons with rounded corners
- antithesis: Traditional banking apps built up with menu trees and matrices
- lenses: region: KR (A local shared grammar centered on three Korean fintechs (Toss, Kakao Bank, K Bank).); dsFit: High (Clear token and component rules make replication and learning within a team fast.); cost: Low (Centered on type and numerals rather than illustration, so the asset production burden is low.)
- crossRefs: minimalism-digital; editorial-utilitarian
- revivalOf: minimalism-digital
- sources: {"tier": 1, "url": "https://toss.im/simplicity", "note": "Toss official Simplicity conference archive."}; {"tier": 1, "url": "https://toss.tech/design", "note": "Toss official design blog (Toss Tech)."}; {"tier": 2, "url": "https://en.wikipedia.org/wiki/Viva_Republica", "note": "Viva Republica company overview."}
- _notes: The movement name is an industry observation term. Toss's official materials are rich, but academic literature defining "K-fintech" as a whole is lacking.
- exemplar: Toss / Viva Republica / 2015 / app. The prototype of Korean-style friendly minimalism. Publicly shares its philosophy through the Simplicity conference. https://commons.wikimedia.org/wiki/File:Toss.svg
- exemplar: KakaoBank / Kakao Bank / 2017 / app. A twin case that, with Toss, popularized mobile banking simplification in Korea. https://commons.wikimedia.org/wiki/File:KakaoBank_logo.svg
- exemplar: Toss Simplicity design conference / Toss / 2021 / site. A primary source channel where Toss itself announces its simplicity principles every year. https://toss.im/simplicity

## Command Palette (커맨드 팔레트)  `command-palette`
- stream: functionalist
- era: emerged: 2011; peak: 2022; revival: None
- origin: US-West
- oneLiner: A power-user pattern that packs every action into the keyboard with Cmd+K alone
- thesis: A core pattern for product teams who want to unify commands, search, and navigation into one input without a menu maze.
- context: It began in 2011 when Jon Skinner introduced the Command Palette (Ctrl/Cmd+Shift+P) to Sublime Text. Its lineage runs from Emacs's M-x and macOS menu search, and VS Code inherited it with the same shortcut in 2015. Around 2020, passing through Slack, Notion, and Linear, web Cmd+K became the de facto standard.
- visualCues: Central overlay input box; Fuzzy search result list; Keyboard shortcut preview; Unified actions, documents, and settings; Group headers by category
- antithesis: Reliance on multi-level menu trees and right-click context menus
- lenses: region: US-West (Sublime HQ (Australian in origin, but the Silicon Valley developer community was the axis of spread).); dsFit: High (Open-source components like kbar and cmdk are the de facto standard.); cost: Low (Can be implemented with a library; custom cost is low.)
- crossRefs: editorial-utilitarian; minimalism-digital
- sources: {"tier": 1, "url": "https://docs.sublimetext.io/guide/extensibility/command_palette.html", "note": "Sublime Text official documentation."}; {"tier": 1, "url": "https://code.visualstudio.com/docs/getstarted/userinterface", "note": "VS Code official UI documentation."}; {"tier": 2, "url": "https://digitalseams.com/blog/why-do-sublime-text-and-vs-code-use-ctrl-shift-p-for-the-command-bar", "note": "Digital Seams: shortcut lineage summary."}; {"tier": 2, "url": "https://www.vendr.com/blog/consumer-dev-tools-command-palette", "note": "Analysis of industry spread context."}
- _notes: Cmd+K is a separate lineage popularized by the Slack quick switcher. It runs in parallel with Ctrl/Cmd+Shift+P (commands).
- exemplar: Sublime Text / Jon Skinner (Sublime HQ) / 2011 / app. The practical starting point of the modern command palette. Early Sublime screenshots are Commons CC0. https://commons.wikimedia.org/wiki/File:Premi%C3%A8re_capture_d%27%C3%A9cran_de_Sublime_Text.png
- exemplar: VS Code / Microsoft / 2015 / app. A case of porting the Sublime pattern into a mainstream editor. The web/desktop standard for Cmd+Shift+P. https://commons.wikimedia.org/wiki/File:VS_Code_Screenshot.png
- exemplar: Linear Command Menu / Linear / 2020 / app. A representative case of Cmd+K becoming the core entry point in web products. https://linear.app/method

