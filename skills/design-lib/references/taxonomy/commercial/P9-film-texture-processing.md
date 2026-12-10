<!-- source: vibedesignlab.net/dictionary/commercial-photographic-taxonomy v1.0, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Commercial Photographic Taxonomy, Part 9: film texture & processing

Texture arising from analog film's emulsion grain, halation, anti-halation structure, expiry and development

## film texture & processing

Covers the grain feel, bleeding and color degradation produced by analog film's emulsion, anti-halation structure, storage condition and development conditions.

#### film grain (Print Grain Index) (필름 그레인)
- definition: Texture produced by emulsion grain. Quantified by PGI
- spec: 4 units = 90% observer JND, 25 = visibility threshold. Portra 400 16x20 = 89 [C9]
- visualSignature: Fine to coarse grain texture, proportional to enlargement
- promptFragment: film grain texture, analog grain
- verification: Confirmed [C9], MJ token [C19]
- status: confirmed

#### halation (할레이션)
- canonicalId: cp.halation
- relation: cross-reference
- definition: Phenomenon where, without a rem-jet backing, highlight light reflects off behind the emulsion and spreads red
- spec: Removal of Vision3's rem-jet is the origin of Cinestill halation [C11]
- visualSignature: Red halo around bright light sources
- promptFragment: red halation glow around highlights
- verification: Probable [C11]
- status: probable

#### RMS granularity (RMS 그래뉼래러티)
- definition: Manufacturer's quantitative index of grain coarseness
- spec: Velvia 9, Provia 100F 8, Astia 7, Provia 400F 13, Pro 400H 4 [C12][C13]
- visualSignature: Larger values mean coarser grain
- promptFragment: (conceptual index)
- verification: Confirmed [C12][C13]
- status: confirmed

#### expired film (만료 필름)
- definition: Color degradation and cast texture of film past its expiry date
- spec: MJ 'Expired 35mm/65mm Film' token [C19]
- visualSignature: Unpredictable color shift, stains, discoloration
- promptFragment: expired 35mm film, faded color shift
- verification: Probable, model-specific reference [C19]
- status: probable

#### rem-jet backing (렘젯 백킹)
- definition: Carbon anti-halation layer on the back of cine film. Whether it is removed determines the presence of halation
- spec: Rem-jet is present on Vision3's acetate base [C11]
- visualSignature: (halation occurs when removed)
- promptFragment: (concept, not a prompt token)
- verification: Probable [C11]
- status: probable
