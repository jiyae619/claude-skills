<!-- source: vibedesignlab.net/dictionary/commercial-photographic-taxonomy v1.0, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Commercial Photographic Taxonomy, Part 10: Physical consistency (anti-slop)

Shadow, reflection and Perspective Consistency, Skin Texture (avoid wax/plastic), Tone Avoidance. P1, P2, P5 cross tags

## Perspective Consistency

#### size-depth-consistency (크기·깊이 일관성)
- definition: Objects at the same distance have the same size, size proportional to distance
- visualSignature: Object size matches depth, no impossible size differences
- promptFragment: size-depth consistent scale relationship
- verification: [C8][C20] 2 sources
- status: confirmed

#### line-convergence-accuracy (선-집약 정확도)
- definition: Parallel lines converge at the vanishing point, consistent angles and distances
- visualSignature: Clear vanishing point, consistent convergence
- promptFragment: line convergence accurate perspective
- verification: [C8][C20] 2 sources
- status: confirmed

#### camera-angle-internal-consistency (카메라 앵글 내부 일관성)
- definition: Within one eye-level/high-angle image, all objects share the same camera height
- visualSignature: Clear camera position, no internal angle inconsistency
- promptFragment: single camera angle throughout
- verification: [C8][C20] 2 sources
- status: confirmed

#### vanishing-point-alignment (소실점 정렬)
- definition: Composition lines converge to exactly one or two vanishing points
- visualSignature: Geometric perspective consistency, clear vanishing point
- promptFragment: correct vanishing point alignment
- verification: [C8][C20] 2 sources
- status: confirmed

## Tone Avoidance

#### crushed-black-realism (검은색 과잉 회피: '톤 뭉개짐')
- definition: Phenomenon, regardless of intent, where detail in a wide shadow area is lost to pure black
- visualSignature: Visible detail in shadows, tone separation
- promptFragment: avoid crushed blacks, detail in shadows
- verification: Probable, scene-independent fixed area threshold claim removed
- status: probable

#### extreme-highlight-clipping (극도 하이라이트 클리핑)
- definition: Phenomenon, regardless of intent, where texture and color information in a wide highlight area is lost to pure white
- visualSignature: Highlight detail preserved, minimal clipping
- promptFragment: preserve highlight detail, avoid blown-out
- verification: Probable, scene-independent fixed area threshold claim removed
- status: probable

## AI Forensics

#### histogram-entropy-distribution (히스토그램 엔트로피 분포)
- definition: Unverified hypothesis that real photos and generated images can be distinguished by histogram shape alone
- visualSignature: Natural tone distribution, avoid extreme contrast
- promptFragment: natural tonal distribution with retained midtone detail
- verification: pending (gap), no basis for histogram shape alone as a discriminator
- status: pending-gap
