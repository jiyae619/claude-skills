<!-- source: vibedesignlab.net/dictionary/commercial-photographic-taxonomy v1.0, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Commercial Photographic Taxonomy, Part 3: Color

color temperature (Kelvin, CTB/CTO gel system), color management (ASC CDL·ACES), Grading Looks, color reproduction of film stocks

## Slot A: color temperature / white balance axis

#### mired axis (미레드 축)
- definition: Reference axis for color temperature correction. Defined as 1,000,000/Kelvin, it is a constant independent of the light source temperature, so it can be added and subtracted
- spec: 3200K=313 mired, 5700K=175 mired. Example: 3/4 CTB(-112)=1/4 CTB(-35)+1/2 CTB(-78) [C1]
- visualSignature: Linear axis for predicting gel combinations
- promptFragment: (concept axis, not a prompt token)
- verification: Confirmed [C1][C13-box]
- status: confirmed

#### Full CT Blue (CTB 201) (풀 CTB)
- definition: Blue correction gel that raises tungsten to daylight color temperature
- spec: LEE 201: mired **-137**, 3200K→5700K, transmission 34~35%, about 2 stops lost [C2][C3]
- visualSignature: Matches warm indoor light to cool outdoor light, blue cast
- promptFragment: tungsten corrected to daylight, cool blue color balance
- verification: Confirmed [C2][C3]
- status: confirmed

#### CTB fraction ladder (CTB 분수 사다리)
- definition: Full/Half/Quarter/Eighth strength steps
- spec: LEE: Full(201)-137, 3/4(281)-112, 1/2(202)-78, 1/4(203)-35, 1/8(218)-18 mired [C3]
- visualSignature: Progressive cooling by strength
- promptFragment: quarter CTB subtle cool shift
- verification: Probable [C3]
- status: probable

#### Full CT Orange (CTO 204) (풀 CTO)
- definition: Amber correction gel that lowers daylight to tungsten color temperature
- spec: LEE 204: mired **+159**, transmission about 55% (about 0.7~1 stop). Rosco 3407: +167, 6500K→3200K, 47% [C4]
- visualSignature: Turns cool light into warm amber, golden cast
- promptFragment: daylight warmed to tungsten, warm amber color balance
- verification: Probable (mired confirmed, name and exposure corrected: R1)
- status: probable

#### CTO fraction ladder (CTO 분수 사다리)
- definition: Full/3/4/Quarter/Eighth amber strength steps
- spec: Full(204)+159, 3/4(285)+124, 1/2(205)+109, 1/4(206)+64, 1/8 CTStraw(444)+20 mired [C4, R1-verified]
- visualSignature: Progressive warming by strength
- promptFragment: quarter CTO subtle warm shift
- verification: Probable (mired confirmed: R1)
- status: probable

#### CT Straw (CTS) (CT 스트로)
- definition: Warming gel yellower and less red than CTO. Belongs to the blue-amber axis (not green-magenta)
- spec: Rosco 3441: mired +160, 5500K→**2900K** (not 3200K), transmission 50%, -1.0 stop, introduced 1992 [R2-corrected]
- visualSignature: Imitates candles, practical lamps and oil lamps, yellow warm
- promptFragment: warm straw practical lamp, candlelight tone
- verification: Probable (color temperature target corrected: R2)
- status: probable

#### warm cast (웜 캐스트)
- definition: State in which the whole image skews orange/yellow because of low color temperature
- spec: Tungsten/candle range of 3200K and below [C1]
- visualSignature: Impression of coziness, nostalgia, sunset
- promptFragment: warm color cast, golden tungsten glow
- verification: Probable
- status: probable

#### cool cast (쿨 캐스트)
- definition: State in which the image skews blue because of high color temperature
- spec: 6500K and above, skylight 10,000~16,000K [IATSE-pending]
- visualSignature: Cold, clinical, night impression
- promptFragment: cool blue cast, overcast daylight
- verification: Probable
- status: probable

#### mixed lighting (혼합 조명)
- definition: State in which light sources of different color temperatures coexist in one frame and the casts split
- spec: Tungsten 3200K + outdoor Daylight 5600K coexist [C1]
- visualSignature: Color separation: orange by the window, blue in the shade
- promptFragment: mixed lighting, warm interior and cool window light
- verification: Probable
- status: probable

#### tungsten/daylight cross (텅스텐·데이라이트 크로스)
- definition: Technique of shooting with a light source opposite to the film/sensor balance to leave an intentional cast
- spec: Portra 400 under Tungsten 3200K with 80A gives ISO 100, Pro 400H with 80A gives ISO 100/21° [C8][C13]
- visualSignature: Overall blue (tungsten film in daylight) or amber
- promptFragment: tungsten film shot in daylight, blue color shift
- verification: Confirmed [C8][C13]
- status: confirmed

#### high-kelvin skylight (하이켈빈 스카이라이트)
- definition: Ultra-high color temperature range of shade and cloud-reflected light
- spec: 10,000~16,000K, matching 12,000K requires a 220+ mired conversion [IATSE-pending]
- visualSignature: Deep blue shade, cold outdoors
- promptFragment: deep blue shade, high color temperature skylight
- verification: Probable
- status: probable

#### golden hour (골든아워)
- canonicalId: cp.golden-hour
- relation: cross-reference
- definition: Warm time of day with low-angle sunlight just after sunrise and sunset
- spec: About 3000~4000K equivalent warm [C20]
- visualSignature: Long stretched shadows, golden rim light
- promptFragment: golden hour lighting, warm low sun
- verification: Probable, model-specific reference [C20]
- status: probable

#### blue hour (블루아워)
- canonicalId: cp.blue-hour
- relation: cross-reference
- definition: Cool blue time of day of the afterglow after sunset
- spec: Upper daylight to skylight range [C20]
- visualSignature: Deep blue sky, contrast with artificial light
- promptFragment: blue hour twilight, deep blue ambient
- verification: Probable, model-specific reference [C20]
- status: probable

## Slot B: green-magenta axis

#### plus green / minus green (플러스/마이너스 그린)
- definition: Color correction axis that departs from the Planckian locus. Adjusts green↔magenta independently of color temperature
- spec: 245 Half Plus Green=CC15 green, 248 Half Minus Green=CC15 magenta. After passing through, color temperature is unchanged at daylight 6774K/tungsten 3200K [C7]
- visualSignature: Shifts only green/magenta while leaving color temperature as is
- promptFragment: green-magenta tint shift, off-axis color correction
- verification: Confirmed [C5][C7]
- status: confirmed

#### Minusgreen gel (마이너스그린 젤)
- definition: Magenta gel that removes the green cast of fluorescents and HMI
- spec: Tough Minusgreen 3308: removes green to turn fluorescent into 5500K daylight, transmission 55%. 30M=full, 15M=half [C5][C6]
- visualSignature: Removes the greenish tint, restores natural skin tone
- promptFragment: minus green correction, removed fluorescent green cast
- verification: Confirmed [C6]
- status: confirmed

#### Plusgreen gel (플러스그린 젤)
- definition: Gel that adds green to daylight/tungsten sources to match fluorescents
- spec: Tough Plusgreen 3304: CC30 Green class, transmission 76% [C6]
- visualSignature: Gives an intentional green cast
- promptFragment: plus green tint, fluorescent-matched green
- verification: Probable [C6]
- status: probable

#### Fluorofilter (플루오로필터)
- definition: Removes green and lowers color temperature at the same time to render fluorescents as tungsten
- spec: Rosco 3310: fluorescent→3200K tungsten, transmission 36% [C6]
- visualSignature: Green removal + warm tungsten tone
- promptFragment: fluorescent converted to tungsten, warm neutral
- verification: Probable [C6]
- status: probable

#### CC magenta / CC green units (CC 마젠타/그린 단위)
- definition: Unit of green-magenta correction strength read by a colorimeter
- spec: 30M=full minus green, 15M=half minus green. Vision3 fluorescent correction includes a CC magenta component [C5]
- visualSignature: Quantitative tint strength scale
- promptFragment: (concept unit, not a prompt token)
- verification: Probable [C5]
- status: probable

#### fluorescent green cast (형광 초록 캐스트)
- definition: Unwanted greenish tint produced by discontinuous-spectrum light sources (fluorescent, mercury, sodium)
- spec: Prompted Rosco's development of Minus/Plusgreen in the early 1970s [C5]
- visualSignature: Sickly green contamination of faces and white walls
- promptFragment: fluorescent green cast, sickly green tint
- verification: Probable [C5]
- status: probable
