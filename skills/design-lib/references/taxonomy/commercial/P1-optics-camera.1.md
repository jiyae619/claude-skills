<!-- source: vibedesignlab.net/dictionary/commercial-photographic-taxonomy v1.0, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Commercial Photographic Taxonomy, Part 1: Optics / Camera

Lens types, depth of field, sensor/format, optical artifacts (flare, Bokeh, Chromatic Aberration, motion blur)


## A. focal length / perspective (focal length / perspective) (continued)

#### ultra-wide 14mm (초광각 14mm)
- definition: Extremely wide angle of view from a very short focal length
- spec: FF diagonal 114.2° (horizontal 104.3 / vertical 81.2) [C6]
- visualSignature: From a fixed viewpoint: a very wide environment and low magnification. Perspective is strongly exaggerated when combined with close shooting for the same framing
- promptFragment: 14mm full-frame rectilinear ultra-wide lens
- mechanismPromptFragment: move the camera proportionally closer while preserving matched subject framing
- observablePromptFragment: strong foreground-to-background scale separation and expanded depth
- controlType: intrinsic-camera
- physicsStatus: confirmed
- codexControlStatus: untested
- verification: Confirmed [C4][C6]
- status: confirmed

#### wide-angle 24mm (광각 24mm)
- definition: Focal length shorter than normal, wide field of view
- spec: FF diagonal of roughly 84° [C6]
- visualSignature: From a fixed viewpoint: wide environment and low magnification. Perspective is exaggerated when combined with moving closer for the same framing
- promptFragment: 24mm full-frame rectilinear wide-angle lens
- mechanismPromptFragment: move the camera to 0.48 times the 50mm camera distance while preserving matched subject framing
- observablePromptFragment: larger foreground-to-background scale difference and expanded depth intervals
- controlType: intrinsic-camera
- physicsStatus: confirmed
- codexControlStatus: untested
- verification: Probable [C6]
- status: probable

#### wide-normal 35mm (준광각 35mm)
- definition: Standard semi-wide angle for documentary and reportage
- spec: FF diagonal 63.4° [C6]
- visualSignature: From a fixed viewpoint: angle of view wider than standard. Perspective is mildly exaggerated when combined with moving closer for the same framing
- promptFragment: 35mm full-frame rectilinear wide-normal lens
- mechanismPromptFragment: move the camera to 0.70 times the 50mm camera distance while preserving matched subject framing
- observablePromptFragment: moderately expanded depth with restrained foreground emphasis
- controlType: intrinsic-camera
- physicsStatus: confirmed
- codexControlStatus: untested
- verification: Confirmed [C4][C6]
- status: confirmed

#### normal 50mm (표준 50mm)
- definition: Standard lens close to human vision
- spec: FF diagonal 46.8° (horizontal 39.6 / vertical 27.0) [C6]
- visualSignature: Medium angle of view and magnification on a Full Frame basis. Used as the reference camera distance in same-framing comparisons
- promptFragment: 50mm full-frame rectilinear normal lens
- mechanismPromptFragment: use the reference camera distance while preserving matched subject framing
- observablePromptFragment: middle foreground-to-background scale difference and balanced depth intervals
- controlType: intrinsic-camera
- physicsStatus: confirmed
- codexControlStatus: untested
- verification: Confirmed [C6], Ray standard lens [C1]
- status: confirmed

#### short-tele 85mm (준망원 85mm)
- definition: Medium telephoto for portraits, with a narrower angle of view and higher magnification than standard on Full Frame
- spec: FF diagonal 28.6° [C6]
- visualSignature: From a fixed viewpoint: narrow angle of view and high magnification. Perspective is mildly compressed when combined with stepping back for the same framing
- promptFragment: 85mm full-frame rectilinear short-telephoto lens
- mechanismPromptFragment: move the camera to 1.70 times the 50mm camera distance while preserving matched subject framing
- observablePromptFragment: moderately reduced foreground-to-background scale difference
- controlType: intrinsic-camera
- physicsStatus: confirmed
- codexControlStatus: untested
- verification: Confirmed [C4][C6]
- status: confirmed

#### telephoto 135mm (망원 135mm)
- definition: Telephoto with a narrow angle of view and high long-distance magnification on Full Frame
- spec: FF diagonal 18.2° [C6]
- visualSignature: From a fixed viewpoint: narrow angle of view and high magnification. Perspective is clearly compressed when combined with stepping back for the same framing
- promptFragment: 135mm full-frame rectilinear telephoto lens
- mechanismPromptFragment: move the camera to 2.70 times the 50mm camera distance while preserving matched subject framing
- observablePromptFragment: foreground and background approach similar apparent sizes with compressed depth intervals
- controlType: intrinsic-camera
- physicsStatus: confirmed
- codexControlStatus: untested
- verification: Confirmed [C4][C6]
- status: confirmed

#### long-tele 200mm (장망원 200mm)
- definition: Strong magnification, narrow angle of view
- spec: FF diagonal 12.3° (horizontal 10.3 / vertical 6.9) [C6]
- visualSignature: From a fixed viewpoint: very narrow angle of view and strong magnification. Perspective is strongly compressed when combined with a large step back for the same framing
- promptFragment: 200mm full-frame rectilinear long-telephoto lens
- mechanismPromptFragment: move the camera to 4 times the 50mm camera distance while preserving matched subject framing
- observablePromptFragment: strongly reduced foreground-to-background scale difference and flattened depth intervals
- controlType: intrinsic-camera
- physicsStatus: confirmed
- codexControlStatus: untested
- verification: Confirmed [C4][C6]
- status: confirmed

#### fisheye (어안)
- definition: Special ultra-wide lens that renders straight lines as curves
- spec: Angle of view calculated separately from the rectilinear table [C7]
- visualSignature: Circular, strong barrel curvature, center bulge
- promptFragment: fisheye lens, extreme curved distortion, bulging center
- verification: Probable [C7], Ray fisheye category [C1]
- status: probable

#### perspective-compression (원근 압축)
- canonicalId: cp.perspective-compression
- relation: canonical
- definition: Perspective phenomenon in which, when the camera moves away to keep the subject the same size, the size difference between foreground and background shrinks and the layers look closer together
- spec: Determined by the distance between camera and subject. A long focal length creates the compression effect when combined with stepping back for the same framing [C4][C5]
- visualSignature: Background and foreground pressed together, visually flattened
- promptFragment: perspective compression under matched subject framing
- mechanismPromptFragment: move the camera farther from the subject and increase focal length enough to preserve subject size
- observablePromptFragment: foreground and background approach similar apparent sizes with stacked depth layers
- controlType: derived-observation
- physicsStatus: confirmed
- codexControlStatus: untested
- verification: Confirmed [C4][C5]
- status: confirmed

#### perspective-exaggeration (원근 과장)
- canonicalId: cp.perspective-exaggeration
- relation: canonical
- definition: Perspective phenomenon in which, when the camera moves closer to keep the subject the same size, the size difference between foreground and background grows and depth appears to increase
- spec: Determined by the distance between camera and subject. A short focal length creates the exaggeration effect when combined with moving closer for the same framing [C4][C5]
- visualSignature: Foreground juts out, background recedes, spatial distortion
- promptFragment: perspective exaggeration under matched subject framing
- mechanismPromptFragment: move the camera closer to the subject and decrease focal length enough to preserve subject size
- observablePromptFragment: foreground and background separate strongly in apparent size with expanded depth
- controlType: derived-observation
- physicsStatus: confirmed
- codexControlStatus: untested
- verification: Confirmed [C4][C5]
- status: confirmed

#### retrofocus-wide (레트로포커스 광각)
- definition: Retrofocus design that secures a long back distance even at a short focal length
- spec: Design type [C1]
- visualSignature: Wide angle for mirror clearance, tends toward barrel-distortion
- promptFragment: retrofocus wide angle rendering
- verification: Probable [C1]
- status: probable

#### large-aperture-lens (대구경 렌즈)
- definition: High-speed lens family with a large maximum aperture
- spec: Ray independent category [C1]
- visualSignature: Shallow Depth of Field, low-light performance, bright open aperture
- promptFragment: fast large-aperture lens, luminous wide-open
- verification: Probable [C1]
- status: probable

## A. focal length / perspective (focal length / perspective) (continued)

#### macro-lens (매크로)
- definition: Lens that images at close-focus magnification of 1:1 or higher
- spec: (no direct evidence)
- visualSignature: Extreme close range, Shallow Depth of Field, fine detail
- promptFragment: macro lens, extreme close-up, 1:1 magnification
- verification: pending (gap)
- status: pending-gap
