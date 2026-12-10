<!-- source: vibedesignlab.net/dictionary/generative-image-taxonomy v0.1, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Generative Image Taxonomy, Part 1: Photography & Optics

What lens and format the image looks like it was shot with (principle, structure)

## Focal Length & Perspective

Focal length sets the angle of view and the sense of perspective-compression. The compression itself comes from the camera-to-subject distance, but generative models respond to focal-length tokens, so convey intent through tokens.

#### 24mm Wide (24mm 광각)
- role: Core
- durability: principle
- evidence: standard
- craftBasis: Wide angle of view; moving close gives perspective-exaggeration (distortion)
- visualSignature: Wide sense of space, stretched edges, emphasis on environment
- spec: focalMm=24
- promptFragment: shot on a 24mm wide-angle lens
- goodWith: Environmental, Low angle
- avoidWith: 85mm Short Telephoto

#### 35mm (35mm 준광각)
- role: Support
- durability: principle
- evidence: standard
- craftBasis: Natural angle of view close to the documentary and lifestyle standard
- visualSignature: Balance of context and subject
- spec: focalMm=35
- promptFragment: shot on a 35mm lens

#### 50mm Normal (50mm 표준)
- role: Core
- durability: principle
- evidence: standard
- craftBasis: Perspective close to human vision, neutral
- visualSignature: Natural proportions, little distortion
- spec: focalMm=50
- promptFragment: shot on a 50mm lens, natural perspective

#### 85mm Short Telephoto (85mm 준망원)
- role: Core
- durability: principle
- evidence: standard
- craftBasis: Flattering face proportions, compressed background
- visualSignature: Portrait standard, soft background separation (function)
- spec: focalMm=85
- promptFragment: shot on an 85mm portrait lens
- goodWith: Shallow DoF, Close-Up

#### 135mm Telephoto (135mm 망원)
- role: Support
- durability: principle
- evidence: standard
- craftBasis: Strong perspective-compression, distant separation (function)
- visualSignature: Flat perspective, extremely compressed background
- spec: focalMm=135
- promptFragment: shot on a 135mm telephoto lens, compressed perspective

## Aperture & Depth of Field

Aperture (f-number) sets depth and Bokeh. At a fixed distance, DoF is inversely proportional to the square of focal length and linearly proportional to the f-number.

#### Shallow DoF (얕은 심도)
- role: Core
- durability: principle
- evidence: standard
- craftBasis: Large aperture (small f-number) → shallow focal plane, blurred background
- visualSignature: Sharp subject, creamy background
- spec: fStop=f/1.4-2.0
- promptFragment: shallow depth of field (f/1.8), creamy bokeh background
- goodWith: 85mm Short Telephoto

#### Deep DoF (깊은 심도)
- role: Support
- durability: principle
- evidence: standard
- craftBasis: Small aperture (large f-number) → sharp front to back. Stopping down 2 stops roughly doubles DoF
- visualSignature: Foreground and background both crisp
- spec: fStop=f/11-16
- promptFragment: deep depth of field (f/11), everything in sharp focus
- goodWith: Architecture, Knolling

#### Bokeh (보케)
- role: Support
- durability: principle
- evidence: standard
- craftBasis: Bokeh character is determined not only by blade count but by the state of spherical aberration correction
- visualSignature: Soft or harsh out-of-focus circles; aperture blade shape under strong defocus
- promptFragment: soft round bokeh, out-of-focus highlights
- pitfalls: AI tends to produce plasticky, uniform Bokeh

#### Hyperfocal (하이퍼포컬)
- role: Niche
- durability: principle
- evidence: standard
- craftBasis: The focal distance that gives maximum depth. Focusing at H renders H/2 to infinity sharp
- visualSignature: Acceptable sharpness from near foreground to infinity
- spec: example=50mm f/8 c=0.03 -> H about 10.5m
- promptFragment: focused at hyperfocal distance, front-to-back sharpness

## Format & Special Optics

Sensor/film format and special lenses change depth and visual signature. At the same framing and f-number, a larger format gives shallower DoF.

#### Full Frame (풀프레임)
- role: Core
- durability: principle
- evidence: standard
- craftBasis: 35mm (24x36mm) reference format, circle of confusion about 0.03mm
- visualSignature: Reference point for standard depth and perspective
- spec: coc=0.03mm
- promptFragment: full-frame look

#### Medium Format (미디엄 포맷)
- role: Support
- durability: principle
- evidence: standard
- craftBasis: Shallower DoF at the same framing and f-number, higher detail and tonal gradation
- visualSignature: High resolution, rich tones, shallow separation (function)
- promptFragment: medium format look, shot on a Hasselblad, rich tonality
- goodWith: Editorial, Beauty Dish

#### Crop Equivalence (크롭 등가)
- role: Niche
- durability: principle
- evidence: practice
- craftBasis: Matching both FOV and DoF requires applying the crop factor to both focal length and f-number
- visualSignature: Narrower angle of view (not magnification)
- pitfalls: The claim that a crop sensor adds reach/magnification is a myth

#### Anamorphic (아나모픽)
- role: Support
- durability: principle
- evidence: practice
- craftBasis: Squeezes horizontally only. A 2x 50mm is roughly 50mm vertical, 25mm horizontal
- visualSignature: Oval Bokeh, horizontal flare, wide ratio (2.39:1)
- spec: squeeze=1.3x/1.5x/2x
- promptFragment: anamorphic lens, oval bokeh, horizontal lens flare
- goodWith: Filmic / Vintage, 2.39:1 Anamorphic

#### Macro / Tilt-Shift (매크로·틸트시프트)
- role: Niche
- durability: principle
- evidence: practice
- craftBasis: Macro-lens = high-magnification close focus, Tilt-Shift = focal plane control
- visualSignature: Extreme detail / selective focus, miniature look
- promptFragment: macro close-up, extreme detail
- pending: yes
