#!/usr/bin/env python3
"""Zero-dependency static site generator for SiteToolGuide.
Template evaluation (2026-12-15): AstroWind (arthelokyo/astrowind, ~6,190 stars, MIT,
Astro+Tailwind, sitemap/RSS/OG) and ScrewFast (mearashadowfax/ScrewFast, ~1,455 stars,
MIT) were evaluated first per GitHub-first rule. Both are good but pull a full Node
toolchain for what is, at validation stage, 12 static articles. Output HTML/SEO is
equivalent with zero dependencies, faster to deploy and audit; migrate to AstroWind
if the 90-day test passes and content volume grows.
"""
import html, json, os, datetime, re

BASE = "https://kkvlove.github.io/sitetoolguide"
OUT = os.path.join(os.path.dirname(__file__), "site")
TODAY = "2026-12-25"
SITE = "SiteToolGuide"
TAG = "Construction measuring tools, safety gear & outdoor workwear, chosen by a site engineer"

# slug, title, category, intent keyword, description, intro, criteria(list), picks(list of dict), mistakes, faqs
ARTICLES = [
 dict(slug="best-laser-distance-measurer-construction", cat="Measuring Tools",
  title="Best Laser Distance Measurers for Construction (2026 Buyer's Guide)",
  desc="Bosch GLM165 vs Leica DISTO D2 and budget picks: range, accuracy, IP rating and beam colour compared for real site work.",
  intro="A laser distance measurer is the fastest way to check room sizes, slab dimensions, ceiling heights and material quantities without a second person holding a tape. On a construction site the spec sheet matters less than three things: can you see the dot in daylight, does the body survive dust and drops, and is the accuracy honest at the distance you actually work. This guide compares the models site engineers actually carry, using manufacturer datasheet figures checked in December 2026.",
  criteria=["Range vs your longest shot: 50 m (165 ft) covers most buildings; 100 m+ is for warehouses, facades and earthworks checks.",
   "Accuracy: ±1.5 mm (±1/16 in) is the professional norm. Cheaper units quoting ±2–3 mm are fine for estimates, not setting out.",
   "Beam colour: green beams are up to 4x more visible than red in bright conditions, at higher cost and battery drain.",
   "IP rating: IP54 is splash/dust resistant; IP65 is dust-tight and jet-proof — worth it on concrete and demolition work.",
   "Reference points and endpiece: a folding endpiece that auto-detects position prevents the classic corner-measurement error.",
   "Bluetooth/app export only matters if you actually transfer measurements into sketches or quantity sheets."],
  picks=[
   dict(name="Bosch GLM165-27CG (Blaze Green-Beam)", best="Best overall for mixed indoor/outdoor site work",
    specs="165 ft (50 m) range · ±1/16 in accuracy · green beam · IP65 · Bluetooth to Bosch MeasureOn · inclinometer",
    body="The green beam is the reason to buy this over red-beam rivals: in a sunlit shell-and-core floor you can still find the dot. IP65 sealing shrugs off concrete dust, and the inclinometer covers indirect height checks. Trade-off: 50 m range is the ceiling, so facade and warehouse work will outgrow it."),
   dict(name="Leica DISTO D2", best="Best long-range precision in a pocket body",
    specs="330 ft (100 m, newer D2 up to 150 m) · ±1.5 mm · red beam · IP54 · Bluetooth · folding endpiece",
    body="Leica's endpiece and measurement logic are the benchmark for interior surveying: corners, reveals and diagonals are cleaner than on cheaper units. You give up green-beam visibility and some dust sealing (IP54 vs IP65), so it suits fit-out, surveying and quantity checks more than heavy civil work."),
   dict(name="Bosch GLM165-27C (Red-Beam)", best="Best value professional pick",
    specs="165 ft (50 m) · ±1/16 in · red beam · IP65 · Bluetooth · 2x AA",
    body="Same accuracy and sealing as the green model for less money. If most of your measuring is indoors or in shade, the red dot is enough and AA batteries are easy to swap on site."),
   dict(name="Budget 60 m class (e.g. generic 196 ft models)", best="Best for estimates and backup",
    specs="~60 m claimed range · ±2 mm typical · red beam · basic area/volume/Pythagoras",
    body="Fine as a second unit in the truck or for rough quantity estimates. Check the accuracy claim at full range, not just headline range, and do not use one for setting out or payment measurements.")],
  mistakes=["Measuring to glass, shiny steel or through dust clouds and trusting the reading — use a target plate or matte surface.",
   "Forgetting which reference point (front vs rear of device) is active; this alone causes 10–15 cm errors.",
   "Buying range you never use while skimping on IP rating; dust kills more site lasers than distance does."],
  faqs=[("Is ±1.5 mm accuracy enough for construction?","For room dimensions, quantities and checks, yes. For setting out gridlines or machine control, you need a total station, not a handheld laser."),
        ("Green or red beam?","Green if you measure in daylight or across bright floors; red if you work indoors and want lower price and longer battery life."),
        ("Do I need Bluetooth?","Only if you export measurements into an app or spreadsheet the same day. Otherwise it is a nice-to-have, not a buying criterion.")]),
 dict(slug="bosch-glm165-vs-leica-disto-d2", cat="Measuring Tools",
  title="Bosch GLM165-27CG vs Leica DISTO D2: Which Laser Measure Should You Buy?",
  desc="Head-to-head: 50 m green-beam Bosch vs 100 m Leica DISTO D2 on accuracy, visibility, sealing and workflow.",
  intro="These two are the default shortlist for a professional handheld laser measure, and they win in different places. The Bosch GLM165-27CG is built for visibility and dust; the Leica DISTO D2 is built for range and measurement logic. Here is the honest split, from manufacturer figures checked in December 2026.",
  criteria=["Visibility: green beam (Bosch) vs red beam (Leica) in daylight.",
   "Range: 50 m vs 100 m (newer D2 iterations to 150 m — verify article number before ordering).",
   "Sealing: IP65 vs IP54.",
   "Workflow: Bosch MeasureOn sketches vs Leica endpiece/Smart Room style capture."],
  picks=[
   dict(name="Bosch GLM165-27CG", best="Choose if you work outdoors, in bright shells, or in dust",
    specs="165 ft (50 m) · ±1/16 in · green beam · IP65 · Bluetooth · inclinometer",
    body="You will find the dot faster and worry less about concrete dust. For slab checks, room dimensions and height estimates under 50 m, it is the easier tool to live with."),
   dict(name="Leica DISTO D2", best="Choose if you survey interiors, facades or long bays",
    specs="330 ft (100 m) · ±1.5 mm · red beam · IP54 · Bluetooth · folding endpiece, 0.05 m minimum distance",
    body="Double the range, better corner work, and Leica's measurement functions. In bright sun the red dot is harder to see, and IP54 means you should keep it out of driving dust and rain.")],
  mistakes=["Comparing headline range without checking which D2 generation/article number is being sold; specs differ between versions.",
   "Assuming display resolution (0.1 mm) equals accuracy (±1.5 mm) — it does not."],
  faqs=[("Which is more accurate?","Effectively tied: both are rated around ±1.5 mm (±1/16 in) in favourable conditions; conditions and target surface matter more than brand."),
        ("Which survives site abuse better?","The Bosch, on sealing (IP65 vs IP54). Neither is drop-proof; use the pouch and wrist loop.")]),
 dict(slug="best-tape-measure-construction", cat="Measuring Tools",
  title="Best Tape Measures for Construction Sites: 25 ft / 8 m Picks That Survive Drops",
  desc="Standout, blade coating, hook grip and case durability compared for daily site use.",
  intro="Every site engineer still carries a tape: it works in dust, rain and dead-battery situations, and it is the referee when a laser reading looks wrong. The differences that matter are blade standout, coating wear, hook design and whether the case survives a fall from a scaffold.",
  criteria=["Standout: 11–14 ft of unsupported blade is the pro class; under 10 ft folds on long solo measurements.",
   "Blade width 1-1/4 in resists kinking and is easier to read; coatings (nylon/mylar) decide how long markings last in concrete dust.",
   "Hook: oversized, double-sided hooks grip studs and rebar; magnetic tips help on steel but collect filings.",
   "Case: rubber overmould and a belt clip that does not bend; check drop rating claims against real height.",
   "Units: dual metric/imperial blades prevent conversion errors on mixed-spec projects."],
  picks=[
   dict(name="Milwaukee STUD 25 ft class", best="Best durability",
    specs="25 ft · wide blade · reinforced frame · finger-stop control",
    body="Built around drop survival and blade protection. Heavier than basic tapes, which is the trade for a case that keeps working after falls."),
   dict(name="Stanley FATMAX 25 ft class", best="Best standout value",
    specs="25 ft · 1-1/4 in blade · long standout · blade coating",
    body="The long-standing site default: strong standout for solo work and markings that stay readable. Keep the blade clean of concrete slurry to protect the coating."),
   dict(name="Komelon / Tajima dual-scale 8 m class", best="Best metric/imperial dual scale",
    specs="8 m / 26 ft · dual markings · nylon-coated blade",
    body="For engineers working between metric drawings and imperial materials, dual scale removes mental conversion — a real error source on international projects.")],
  mistakes=["Pulling the blade out at an angle until it kinks; a kinked blade never reads true again.",
   "Letting the blade snap back uncontrolled — it destroys the hook rivets and the end of the blade."],
  faqs=[("25 ft or 35 ft?","25 ft (8 m) for daily carry; 35 ft only if you regularly measure long walls solo and accept the weight."),
        ("Magnetic hook worth it?","On steel erection, yes. On rebar and concrete, it mostly collects debris.")]),
 dict(slug="how-to-choose-laser-level", cat="Measuring Tools",
  title="How to Choose a Laser Level for Site Work: Cross-Line, Rotary and Grade Lasers Explained",
  desc="Indoor cross-line vs outdoor rotary vs grade laser: range, accuracy per 30 m, detector and IP rating decoded.",
  intro="Laser levels split into three families that are often confused: cross-line lasers for interior layout, rotary lasers for outdoor levelling over distance, and grade lasers that dial in slopes for drainage and earthworks. Buying the wrong family is the most expensive mistake in this category.",
  criteria=["Working range with detector, not visible range: outdoor work needs a receiver; visible dot range is a fair-weather number.",
   "Accuracy stated as ±mm at 30 m (or per 100 ft): ±1.5 mm/30 m is pro grade; ±3 mm/30 m is DIY grade.",
   "Self-levelling range and out-of-level alarm: the tool must refuse to lie when knocked.",
   "IP rating and drop resistance for outdoor units; battery system shared with your other tools saves chargers.",
   "Grade/slope function only if you set falls for drainage, ramps or paving — otherwise it is paid-for complexity."],
  picks=[
   dict(name="Cross-line green laser (12-line class)", best="Best for fit-out and MEP layout",
    specs="Green 360° lines · ~30 m indoor, more with detector · self-levelling",
    body="Ceiling grids, partitions, tile and services layout. Green lines stay visible in bright interiors where red disappears."),
   dict(name="Rotary laser with detector (300–600 m class)", best="Best for slabs, foundations and earthworks",
    specs="Rotating beam · detector range hundreds of metres · ±1.5 mm/30 m class accuracy",
    body="One person can level formwork, check slab flatness and transfer datums across a site. Budget for tripod, staff and detector — the laser alone is not the system."),
   dict(name="Grade laser (dual-grade class)", best="Best for drainage and paving falls",
    specs="Dial-in slope % · long detector range · remote control",
    body="Worth it when you set pipe falls or pavement grades weekly. For occasional slopes, a rotary laser plus calculation is cheaper.")],
  mistakes=["Using a cross-line laser outdoors without a detector and trusting a faint dot.",
   "Never checking calibration: do a two-peg style check against a known datum monthly and after any drop."],
  faqs=[("Green or red laser level?","Green for indoor brightness; red rotary lasers remain standard outdoors because detectors, not eyes, do the seeing."),
        ("How accurate is accurate enough?","Match the tolerance: finishes need tighter accuracy than bulk earthworks. ±1.5 mm at 30 m covers most building work.")]),
 dict(slug="best-digital-angle-finder", cat="Measuring Tools",
  title="Best Digital Angle Finders and Inclinometers for Steel, Formwork and Roofing",
  desc="Magnetic base, accuracy in degrees, hold function and display readability compared.",
  intro="A digital angle finder checks steel connections, formwork plumb, roof pitch and machine setup faster than a spirit level and protractor. The buying criteria are simple but strict: real accuracy, a magnetic base that holds on painted steel, and a display you can read at arm's length.",
  criteria=["Accuracy ±0.1–0.2° is the useful class; ±0.5° is estimation only.",
   "Magnetic base strength and V-groove for pipe and round bar.",
   "Hold/freeze and relative-zero functions for comparing two faces.",
   "Backlit, auto-rotating display for overhead and inverted work."],
  picks=[
   dict(name="Wixey / Klein digital angle gauge class", best="Best compact magnetic gauge",
    specs="±0.1–0.2° class · magnetic base · backlit display",
    body="Pocket-size cube gauges are ideal for steel, saw setup and formwork checks. Calibrate on a known flat surface before critical work."),
   dict(name="Digital protractor / angle finder with arms", best="Best for inside corners and mitres",
    specs="Folding arms · digital readout · hold function",
    body="Arm-type finders measure inside and outside corners directly — trim, cladding and ductwork — where cube gauges cannot reach.")],
  mistakes=["Trusting a gauge on a dirty or painted surface without cleaning the contact face.",
   "Skipping zero calibration after battery change or a drop."],
  faqs=[("Angle finder or inclinometer app?","Phone apps are fine for rough checks; a dedicated gauge wins on magnets, accuracy and not risking your phone on steel.")]),
 dict(slug="best-safety-glasses-construction", cat="Safety Gear",
  title="Best Safety Glasses for Construction: ANSI Z87.1 Picks for Dust, Grinding and Sun",
  desc="Z87+ high-impact rating, anti-fog, side shields and tint choices explained with site-ready picks.",
  intro="Eye injuries on site are usually flying particles from cutting, grinding and chipping — exactly what ANSI/ISEA Z87.1 rated eyewear is tested for. The Z87+ mark means high-impact tested; plain Z87 is basic impact. Fit and fogging decide whether glasses stay on, which matters more than brand.",
  criteria=["Look for Z87+ (high impact) marking on lens/frame, with side protection for flying debris.",
   "Anti-fog coating is essential with respirators and temperature changes; uncoated lenses get taken off.",
   "Clear for indoor/dust, tinted for outdoor glare, amber for low light — one pair rarely covers all.",
   "Face shield over glasses for grinding and cutting; a shield alone is secondary protection, never a substitute.",
   "Prescription wearers: over-glasses or prescription Z87 frames, not regular glasses."],
  picks=[
   dict(name="3M SecureFit / Virtua class", best="Best all-round site glasses",
    specs="Z87.1 · anti-fog options · lightweight · clear/tinted versions",
    body="Cheap enough to issue to a whole crew and replace when scratched — scratched lenses are why workers stop wearing them."),
   dict(name="Sealed goggle-style eyewear (foam gasket class)", best="Best for concrete dust and overhead work",
    specs="Z87+ · foam seal · anti-fog · strap options",
    body="When dust gets behind normal glasses — cutting, demolition, overhead drilling — a gasket seal keeps eyes clear. Expect more fogging; anti-fog coating is mandatory.")],
  mistakes=["Wearing sunglasses without Z87 marking as PPE.",
   "Using a face shield without glasses underneath."],
  faqs=[("What does Z87+ mean?","The eyewear passed high-impact testing under ANSI/ISEA Z87.1, beyond basic impact. For construction debris, choose Z87+."),
        ("How often replace safety glasses?","When lenses are scratched, coating fails, or frames loosen — visibility loss is a safety issue, not cosmetic.")]),
 dict(slug="best-work-gloves-rebar-concrete", cat="Safety Gear",
  title="Best Work Gloves for Rebar, Concrete and Steel Fixing: Cut Levels Explained",
  desc="ANSI/ISEA 105 cut levels A2–A6, grip coatings and dexterity trade-offs for steel fixing and concreting.",
  intro="Rebar tying, formwork and concrete work destroy cheap gloves and hands in different ways: cuts from tie wire and bar ends, abrasion from concrete, and grip loss when wet. ANSI/ISEA 105 cut levels (A1–A9) let you match glove to hazard instead of guessing.",
  criteria=["Cut level: A2–A3 for general handling, A4+ for sheet metal, tie wire ends and sharp rebar cuts.",
   "Coating: nitrile for wet concrete and grip; latex for dry grip; uncoated knit for dexterity only.",
   "Dexterity vs protection: tying wire needs fingertip feel — over-gloving causes workers to remove gloves.",
   "Cuff length and fit: loose gloves snag; snug knit with elastic cuff stays on."],
  picks=[
   dict(name="Nitrile-coated cut-resistant knit (A4 class)", best="Best for rebar and steel fixing",
    specs="ANSI A4 cut class · nitrile palm · knit back for breathability",
    body="The current site standard: cut protection for wire and bar ends, wet grip for concrete, enough dexterity to tie."),
   dict(name="Leather palm work gloves", best="Best for formwork, timber and demolition",
    specs="Split leather palm · abrasion resistance · gauntlet options",
    body="Leather still wins on abrasion and heat. Slower to dry and less dexterous than coated knits, so match to task.")],
  mistakes=["Using one glove type for every task, including rotating machinery where gloves can snag — follow your site risk assessment.",
   "Wearing wet concrete-soaked gloves all day; cement burns are chemical, wash and change."],
  faqs=[("What cut level for rebar tying?","A3–A4 balances wire-end protection with dexterity for most steel fixing."),
        ("Nitrile or latex coating?","Nitrile for wet/concrete work and chemical resistance; latex grips dry materials well but degrades with oils.")]),
 dict(slug="best-hearing-protection-construction", cat="Safety Gear",
  title="Best Hearing Protection for Construction: NRR Ratings, Plugs vs Muffs",
  desc="OSHA 90 dBA limit, NRR derating, and when to choose foam plugs, banded plugs or earmuffs.",
  intro="Construction noise — breakers, saws, compactors — regularly exceeds the OSHA permissible limit of 90 dBA averaged over 8 hours. Hearing protection only works if worn for the whole exposure: removing it for a few loud minutes each hour destroys most of the protection.",
  criteria=["NRR rating: foam plugs reach NRR 32–33, earmuffs typically 25–31. Real-world protection is lower; fit is everything.",
   "Compatibility with hard hats: cap-mounted muffs or plugs; standard muffs fight helmet straps.",
   "Communication: level-dependent (electronic) muffs let speech through while capping loud noise — worth it for supervisors.",
   "Hygiene and reuse: disposable plugs for dusty work, washable banded plugs for intermittent noise."],
  picks=[
   dict(name="Foam earplugs (NRR 32–33 class)", best="Best maximum protection per dollar",
    specs="NRR 32–33 · disposable · roll-down fit",
    body="Highest rated protection if inserted correctly: roll thin, pull ear up and back, hold while expanding. Poor insertion is the number one failure."),
   dict(name="Cap-mounted earmuffs (NRR 25–28 class)", best="Best with hard hats, intermittent noise",
    specs="Helmet mount · flip-up parking position",
    body="On/off in seconds for intermittent plant noise, and they stay with the helmet so they are not forgotten."),
   dict(name="Electronic level-dependent muffs", best="Best for supervisors and spotters",
    specs="Amplifies speech · caps impulse noise · battery powered",
    body="Hear instructions and reversing alarms without removing protection. Check battery discipline on site.")],
  mistakes=["Wearing plugs half-inserted — protection drops to near zero.",
   "Removing protection to talk during loud work instead of moving away or using electronic muffs."],
  faqs=[("Plugs or muffs, which protect more?","Correctly fitted foam plugs rate higher (NRR 32–33) than most muffs, but muffs are more consistent for untrained users."),
        ("What is NRR derating?","Regulators assume real-world protection below lab NRR; use rated values for comparison, fit for actual safety.")]),
 dict(slug="best-respirator-concrete-dust-silica", cat="Safety Gear",
  title="Best Respirators for Concrete Dust and Silica: N95, P100 and Half-Mask Guide",
  desc="OSHA silica limit 50 µg/m³, fit testing, and when disposable N95 is not enough.",
  intro="Cutting, grinding and drilling concrete releases respirable crystalline silica; OSHA's construction limit is 50 micrograms per cubic metre averaged over 8 hours. Wet cutting and vacuum extraction come first — respirators are the last line, and only work with fit testing and a clean seal.",
  criteria=["NIOSH rating: N95 minimum for many silica tasks, P100 (99.97% filtration) for high-dust work; check OSHA Table 1 for your task.",
   "Fit: tight-fitting respirators require fit testing, medical evaluation and no facial hair breaking the seal.",
   "Valved vs unvalved: exhalation valves reduce heat and fogging; some sites restrict valves for source control.",
   "Half-mask elastomeric with P100 filters beats disposables on seal, cost per day and waste for daily use."],
  picks=[
   dict(name="Disposable N95 (NIOSH-approved, valved class)", best="Best for intermittent light dust tasks",
    specs="N95 · fit-tested · single-shift use",
    body="Acceptable only where your exposure assessment/Table 1 entry allows it. Replace when damaged, dirty or breathing resistance rises."),
   dict(name="Half-mask respirator with P100 filters", best="Best for daily concrete cutting/grinding",
    specs="P100 filtration · elastomeric seal · replaceable filters",
    body="The professional default for silica work: better seal, lower running cost, filters last weeks in normal use. Requires fit test and cleaning routine.")],
  mistakes=["Wearing a dust mask (no NIOSH rating) against silica — it is not respiratory protection.",
   "Beards under a tight-fitting mask: the seal leaks and protection collapses."],
  faqs=[("N95 or P100 for concrete cutting?","Follow OSHA Table 1/exposure assessment for the task; high-dust cutting commonly requires P100-class protection plus wet methods/extraction."),
        ("Do respirators need fit testing?","Yes for tight-fitting types under OSHA 1910.134, plus medical evaluation and training.")]),
 dict(slug="best-knee-pads-concrete-work", cat="Safety Gear",
  title="Best Knee Pads for Concrete Work: Gel, Hard-Cap and Trouser-Insert Compared",
  desc="Strap design, cap material and all-day comfort for flooring, rebar and finishing work.",
  intro="Knee pads fail in predictable ways: straps dig in, pads slide to the shin, hard caps crack or skate on smooth concrete. The right choice depends on whether you kneel on rough slabs, finished floors, or move between kneeling and walking all day.",
  criteria=["Cap: hard plastic slides and protects on rough concrete; soft/gel caps grip finished floors without marking.",
   "Straps: single wide strap below the knee slides less; double straps dig in behind the knee.",
   "Padding thickness vs stability: very thick gel feels soft but wobbles on uneven surfaces.",
   "Trouser-insert pads suit intermittent kneeling; strap-on pads suit all-day floor work."],
  picks=[
   dict(name="Hard-cap gel knee pads (single-strap class)", best="Best for slabs, rebar and rough concrete",
    specs="Hard cap · gel core · wide single strap",
    body="Slides across rough concrete instead of grabbing, and the cap takes rebar and aggregate punishment."),
   dict(name="Soft-cap / non-marking knee pads", best="Best for finished floors and tiling",
    specs="Soft cap · non-marking · gel padding",
    body="Protects both knees and finished surfaces. Less durable on rough slabs — match cap to surface.")],
  mistakes=["Wearing pads loose so they migrate; repositioning all day means they end up not worn.",
   "Using hard caps on polished floors and scratching the finish."],
  faqs=[("Gel or foam padding?","Gel distributes pressure better for long kneeling; foam is lighter and cheaper for intermittent use.")]),
 dict(slug="best-tool-belt-site-engineer", cat="Site Tools",
  title="Best Tool Belts and Pouches for Site Engineers and Supervisors",
  desc="What a site engineer actually carries vs a carpenter rig: tape, laser, notebook, marking and PPE storage.",
  intro="A site engineer's belt is not a carpenter's rig. You carry measuring and marking tools — tape, laser measure, marker, notebook, phone — and climb, drive and sit in meetings with it. Weight and snag profile matter more than maximum pouch count.",
  criteria=["Load: keep daily carry under ~2 kg; heavy rigs cause back pain and get left in the cabin.",
   "Pouches sized for tape + laser measure + marker, with a phone pocket that closes.",
   "Belt vs vest: vests distribute weight and add hi-vis pockets; belts are faster on/off.",
   "Material: ballistic nylon survives rebar snags better than thin polyester; leather lasts but is heavy."],
  picks=[
   dict(name="Compact 2-pouch tool belt", best="Best daily engineer carry",
    specs="Tape clip · laser pouch · marker slots · padded belt",
    body="Covers measuring/marking kit without the carpenter-rig bulk. Add a hammer loop only if you actually carry one."),
   dict(name="Hi-vis tool vest with pockets", best="Best for supervisors on large sites",
    specs="Hi-vis · multiple pockets · radio loop · ID window",
    body="Combines PPE visibility with storage for drawings, phone and radio. Check site rules on vest class/colour.")],
  mistakes=["Copying a framing carpenter's rig and carrying tools you never use.",
   "Open phone pockets on scaffolds — one bend and the phone is gone."],
  faqs=[("Belt or vest?","Belt for hands-on measuring days; vest for supervision, inspections and radio carry.")]),
 dict(slug="site-engineer-measuring-kit-checklist", cat="Site Tools",
  title="Site Engineer's Measuring Kit Checklist: The 9 Tools to Carry Every Day",
  desc="Laser measure, tape, laser level, angle finder and marking kit: a practical daily-carry checklist with buying priorities.",
  intro="After six years on highway, bridge and building sites, this is the measuring kit that earns its place in the truck: tools that answer a question in under a minute, survive dust, and cross-check each other. Buy in this order and you will rarely be caught without a measurement.",
  criteria=["Redundancy: laser + tape cross-check each other; never trust a single reading for payment or setting out.",
   "Datum discipline: laser level + staff for levels; handheld laser for distances; angle finder for steel/formwork.",
   "Marking: lumber crayon, paint marker and string line turn measurements into instructions crews can follow.",
   "Records: notebook or phone sketch with date, location and reference point for every critical measurement."],
  picks=[
   dict(name="1. Laser distance measurer (50 m class)", best="First buy",
    specs="±1.5 mm · IP54+ · green beam if outdoors",
    body="Room/slab dimensions, heights and quantities in seconds. See our laser measurer guide for model picks."),
   dict(name="2. Tape measure 8 m / 25 ft", best="First buy",
    specs="Wide blade · dual scale if mixed units",
    body="The referee tool: short distances, offsets and checking laser readings."),
   dict(name="3. Cross-line or rotary laser level", best="Second buy, by work type",
    specs="Detector for outdoor work · ±1.5 mm/30 m class",
    body="Fit-out crews: cross-line. Civil/foundation crews: rotary with detector and staff."),
   dict(name="4. Digital angle finder + marking kit", best="Complete the kit",
    specs="Magnetic gauge · crayon/marker · string line · notebook",
    body="Steel, formwork and roof checks plus the means to mark what you measured.")],
  mistakes=["Carrying measuring tools without marking tools — measurements that are not marked get re-measured.",
   "No calibration/check routine: verify laser and level against a known dimension monthly."],
  faqs=[("What should a new site engineer buy first?","Laser measure and a quality tape. Add a laser level matched to your work type next.")]),
 dict(slug="best-waterproof-work-boots", cat="Outdoor & Workwear",
  title="Best Waterproof Work Boots for Wet Sites and Outdoor Work (2026 Buyer's Guide)",
  desc="Waterproof membranes, safety-toe standards, insulation and outsole grip compared for muddy sites, concrete pours and winter outdoor work.",
  intro="Wet feet end a shift early: blisters, cold stress and lost grip all start with a boot that leaks. Site engineers, surveyors and outdoor crews need the same things hikers do — a real waterproof membrane, a sole that grips wet concrete and mud, and enough insulation for standing still in winter — plus, on most sites, a certified safety toe. This guide compares the boot classes that meet those requirements, using manufacturer specifications and safety standards checked in December 2026. We do not claim lab waterproof testing; we explain how to read the ratings so you can verify before you buy.",
  criteria=["Waterproof construction: a named membrane (e.g. KEEN.DRY, Timberland PRO waterproof membrane, Gore-Tex) with sealed seams beats 'water-resistant' treated leather, which wets out in standing water.",
   "Safety toe standard: ASTM F2413 (US) or EN ISO 20345 S3 (EU) for impact/compression; composite toes are lighter and do not conduct cold, steel toes are slimmer. Check your site rules — some sites ban soft-toe hikers outright.",
   "Insulation: 200 g is a three-season boot; 400 g suits winter standing work; 600 g+ is for sub-zero stationary work and will overheat on active summer shifts.",
   "Outsole: deep lugs for mud, siping/flat contact patches for wet concrete and steel. Oil- and slip-resistant ratings (ASTM F3445 / SRC) matter on decks and formwork.",
   "Height and ankle support: 6-inch boots for general site work, 8-inch for uneven ground, brush and deep mud; a defined heel helps on ladders and rebar.",
   "Fit with thick socks: try boots with the socks you will actually wear; waterproof membranes do not stretch like plain leather."],
  picks=[
   dict(name="KEEN Utility waterproof composite-toe class (e.g. Detroit XT / Cincinnati lines)", best="Best all-round site boot",
    specs="ASTM F2413 composite toe · KEEN.DRY waterproof membrane · oil/slip-resistant outsole · 6 in height",
    body="KEEN's wide toe box suits long shifts and thick socks, and the composite toe avoids the cold-bridge effect of steel in winter. Verify the exact model carries the waterproof membrane — KEEN sells near-identical non-waterproof versions."),
   dict(name="Timberland PRO waterproof insulated class (e.g. Boondock / Pit Boss waterproof lines)", best="Best for cold, wet winter work",
    specs="ASTM F2413 safety toe · waterproof membrane · 200–400 g insulation options · aggressive lug outsole",
    body="Built for standing in mud and snow: insulation plus a deep-lug sole. Heavier than hiker-style boots, which is the trade for warmth and puncture resistance. Check insulation weight on the exact SKU before ordering."),
   dict(name="Danner waterproof work-boot class (e.g. Quarry / Bull Run waterproof lines)", best="Best durability and rebuildable construction",
    specs="Full-grain leather · Gore-Tex or Danner Dry membrane options · Vibram-class outsoles · safety-toe options",
    body="Leather-and-welt construction that can be resoled, popular with crews who keep boots for years. Break-in is longer than synthetic boots; not every Danner work model is waterproof, so confirm the membrane on the product page."),
   dict(name="Waterproof hiking-boot class (soft toe, e.g. KEEN Targhee / Merrell Moab waterproof lines)", best="Best for surveyors and inspectors where soft toe is allowed",
    specs="Waterproof membrane · lighter trail outsole · no safety toe · better ankle mobility",
    body="If your role allows soft-toe footwear — surveying, inspection, outdoor supervision — a waterproof hiker is lighter and more comfortable for walking distance. It is not a substitute for a safety toe where site rules require one.")],
  mistakes=["Buying 'water-resistant' treated leather for standing-water work; it wets out within a shift.",
   "Wearing summer-weight socks in insulated boots, then blaming the boot for cold feet; moisture management matters as much as insulation grams.",
   "Drying waterproof boots on direct heat, which damages membranes and leather; air-dry with insoles removed."],
  faqs=[("Composite toe or steel toe?","Composite is lighter and warmer in winter; steel is slimmer and often cheaper. Both must meet ASTM F2413 / EN ISO 20345 to count as safety footwear."),
        ("How much insulation do I need?","200 g for wet three-season work, 400 g for winter standing work, 600 g+ only for stationary sub-zero work."),
        ("Are waterproof hikers acceptable on site?","Only where site rules allow soft-toe footwear. Most construction sites require a certified safety toe.")]),
 dict(slug="best-headlamps-night-work-camping", cat="Outdoor & Workwear",
  title="Best Headlamps for Night Work, Site Inspections and Camping (2026 Buyer's Guide)",
  desc="Lumens, beam distance, red-light modes, battery type and IP rating compared for night shifts, tunnels and campsites.",
  intro="A headlamp is safety equipment on night pours, tunnel inspections and winter sites where daylight ends before the shift does — and the same lamp serves for camping and travel. The spec sheet traps are headline lumens that only hold for seconds, and battery claims measured on the dimmest mode. This guide compares the established headlamp classes using manufacturer-rated figures checked in December 2026, and explains which numbers to trust.",
  criteria=["Usable lumens: 300–600 manufacturer-rated lumens covers site work and trails; check whether the top mode is a short 'burst' or sustained output.",
   "Beam pattern: a flood beam for close work and reading drawings, a spot beam for distance; hybrid or adjustable-focus lamps cover both.",
   "Red-light mode: preserves night vision and avoids blinding coworkers; essential for inspections and campsites, useless as a work light.",
   "Battery: rechargeable (USB) for daily use, AAA backup compatibility for multi-day trips; check runtime at the medium mode you will actually use, not the lowest.",
   "IP rating: IPX4 splash-proof is the minimum outdoors; IP67/IP68 survives immersion and heavy rain on site.",
   "Hard-hat compatibility: strap clips or a helmet mount, and a tilt mechanism that holds angle when looking down at work."],
  picks=[
   dict(name="Petzl ACTIK CORE class", best="Best all-round rechargeable",
    specs="~600 lm manufacturer-rated · rechargeable CORE battery, AAA-compatible · red mode · IPX4",
    body="The hybrid battery is the selling point: recharge daily, drop in AAAs when travelling. Beam mixes flood and spot well for both site tasks and trails."),
   dict(name="Black Diamond Spot class", best="Best value with strong feature set",
    specs="~400 lm class · AAA or rechargeable options by version · red mode · IPX8 on current Spot models",
    body="Waterproofing above its price class and a proper red mode. Confirm the exact version's battery type and IP rating, as Spot generations differ."),
   dict(name="Coast / Fenix high-output class (e.g. Fenix HM65R)", best="Best for tunnels, inspections and distance",
    specs="Dual-beam (spot + flood) · 1000+ lm burst class · metal body options · USB rechargeable",
    body="When you need to light a tunnel heading, a facade or a long trail section, dual-beam high-output lamps earn their weight. Sustained output is lower than burst figures — read the runtime table, not the headline."),
   dict(name="Budget AAA class (hardware-store headlamps)", best="Best backup / glovebox lamp",
    specs="150–300 lm · AAA · basic tilt · splash resistant",
    body="Fine as a spare in the truck or site cabin. Check for a lockout or recessed switch so it does not turn on inside a bag and arrive dead.")],
  mistakes=["Trusting headline lumens without checking burst vs sustained output and the runtime at medium mode.",
   "Buying a spot-only beam for close work; you will get a bright circle and dark surroundings.",
   "Forgetting hard-hat fit: a strap that slides on a helmet gets left in the cabin."],
  faqs=[("How many lumens do I need?","300–600 rated lumens for site work and camping; more only for distance inspection work."),
        ("Rechargeable or AAA?","Rechargeable for daily use; hybrid lamps that also take AAA are best for travel and multi-day trips."),
        ("Is red mode worth it?","Yes for night inspections and campsites — it preserves night vision and does not blind coworkers.")]),
 dict(slug="best-rain-gear-outdoor-work", cat="Outdoor & Workwear",
  title="Best Rain Gear for Outdoor Work: Jackets, Bibs and Hi-Vis Sets Compared (2026)",
  desc="Waterproof ratings, breathability, hi-vis standards and bib vs pants compared for construction, utilities and outdoor crews.",
  intro="Rain gear fails in two ways: it leaks, or it traps so much sweat that you are wet anyway. Outdoor crews also have a compliance layer hikers do not — hi-vis standards, and in some roles flame-resistance requirements that rule out standard synthetics. This guide compares rain-gear classes for site and outdoor work using manufacturer specifications and standards checked in December 2026.",
  criteria=["Waterproof rating: 10,000 mm water column is the practical floor for all-day rain; taped/sealed seams matter more than the headline number. EN 343 rates rain protection classes in the EU.",
   "Breathability: pit zips and venting beat membrane claims for physical work; a fully sealed PVC suit keeps rain out and sweat in.",
   "Hi-vis compliance: ANSI/ISEA 107 (US) or EN ISO 20471 (EU) class ratings if you work near traffic or plant; check whether the rating survives with the jacket open or hood down.",
   "Bibs vs pants: bib overalls keep the waist sealed when bending and kneeling; pants are cooler and easier to remove. For concrete and groundworks, bibs win.",
   "Hood and cuffs: a hood that fits over a hard hat (or a helmet-compatible cut), storm flaps over zips, and adjustable cuffs that seal over gloves.",
   "Flame resistance: standard polyester/PVC rain gear melts; if your site requires FR, buy FR-rated rainwear specifically — do not improvise."],
  picks=[
   dict(name="Helly Hansen Workwear rain-set class", best="Best professional site rain gear",
    specs="EN 343 rain classes · EN ISO 20471 hi-vis options · taped seams · bib and jacket sets",
    body="Workwear-specific cuts: hard-hat hoods, reinforced knees and hi-vis options that keep their class rating. The reference point for professional rain sets in northern Europe and offshore work."),
   dict(name="Grundéns Neptune / commercial fishing class", best="Best for standing water and washdown work",
    specs="PVC-coated, fully waterproof · bib overalls · heavy-duty construction",
    body="Borrowed from commercial fishing: essentially impermeable and hose-cleanable, at the cost of breathability. Right for concrete washout, pressure washing and standing in water; wrong for high-exertion work."),
   dict(name="Carhartt Storm Defender / workwear shell class", best="Best breathable work jacket",
    specs="Waterproof-breathable membrane · taped seams · workwear pockets and durability",
    body="For crews who move all day and need breathability with workwear durability. Confirm hi-vis class separately if your site requires it — not every colourway is rated."),
   dict(name="Frogg Toggs / lightweight packable class", best="Best emergency and travel set",
    specs="Lightweight nonwoven/polypropylene · packs small · low cost",
    body="Keep a set in the truck for unexpected rain and site visits. Durability is limited around rebar, formwork and abrasion — it is a backup, not daily-issue gear.")],
  mistakes=["Buying a hiking shell for site work and discovering it has no hi-vis rating and tears on formwork.",
   "Ignoring seam taping: an untaped 'waterproof' jacket leaks at every stitch line in sustained rain.",
   "Wearing standard synthetic rain gear where flame-resistant clothing is required."],
  faqs=[("Bibs or rain pants?","Bibs for groundworks, concrete and kneeling work; pants for mobility and warm weather."),
        ("What waterproof rating is enough?","Around 10,000 mm with taped seams for all-day rain; seam construction matters as much as the number."),
        ("Do I need hi-vis rain gear?","If you work near traffic or moving plant, yes — look for ANSI/ISEA 107 or EN ISO 20471 class ratings.")]),
 dict(slug="best-insulated-work-gloves-winter", cat="Outdoor & Workwear",
  title="Best Insulated Work Gloves for Winter Sites and Outdoor Work (2026 Buyer's Guide)",
  desc="Insulation, waterproofing, dexterity and grip compared for rebar, formwork, utilities and cold-weather outdoor work.",
  intro="Winter gloves are a trade-off triangle: warmth, waterproofing and dexterity — push one corner and the others suffer. The right choice depends on whether you handle wet rebar, dry materials, or tools that need fingertip feel, and on how cold 'winter' actually is on your site. This guide compares insulated glove classes using manufacturer specifications and cold-protection standards checked in December 2026.",
  criteria=["Insulation type: Thinsulate-style synthetic fill (40 g light, 100 g+ serious cold) vs fleece lining; check whether insulation covers the palm or only the back of the hand — palm insulation kills grip feel.",
   "Waterproofing: a membrane liner keeps meltwater and wet concrete out; treated leather alone wets through. EN 511 rates cold protection; EN 388 rates mechanical risks (abrasion, cut, tear, puncture).",
   "Dexterity: pre-curved fingers and thinner palm materials for handling fixings, ties and instruments; bulky ski-style gloves fail at every small task.",
   "Grip: textured palm coatings (latex, nitrile, silicone print) for wet steel and timber; smooth leather grips poorly when wet.",
   "Cuff: gauntlet cuffs seal over jacket sleeves against snow and debris; knit wrist cuffs are warmer at the wrist but let debris in.",
   "Cut resistance where needed: ANSI/ISEA 105 cut levels if you handle sheet metal, tie wire or sharp aggregate in winter."],
  picks=[
   dict(name="Kinco Hydroflector / insulated leather class", best="Best value for wet, cold manual work",
    specs="Leather palm · waterproof treatment/membrane options · thermal lining · gauntlet options",
    body="A long-standing crew favourite for wet cold work: leather durability with insulation at a working price. Verify the exact model is the waterproof version — Kinco sells similar non-waterproof gloves."),
   dict(name="Mechanix Wear ColdWork class", best="Best dexterity in the cold",
    specs="Synthetic palm · insulated back · touchscreen-capable fingertips on some models · close fit",
    body="For instrument work, fixings and tool handling where feel matters. Less insulation than gauntlet gloves, so pair with liner gloves in deep cold."),
   dict(name="Carhartt insulated work-glove class", best="Best general winter site glove",
    specs="Thinsulate-style insulation options · waterproof membrane options · reinforced palm",
    body="Balanced warmth, durability and availability in workwear sizes. Check insulation weight and membrane on the exact model; the range spans light to heavy winter."),
   dict(name="Wells Lamont HydraHyde / insulated leather class", best="Best for dry cold and abrasion",
    specs="Water-resistant treated leather · thermal lining · traditional work-glove cut",
    body="Treated leather sheds light moisture and resists abrasion well for timber, block and general handling. For sustained wet work, step up to a membrane glove.")],
  mistakes=["Buying ski gloves for site work: warm, but no abrasion or cut protection and poor grip on steel.",
   "Choosing maximum insulation for active work, then sweating through the lining by mid-morning.",
   "Ignoring cuff design: snow and concrete slurry enter at the wrist, not through the palm."],
  faqs=[("How warm is warm enough?","40 g insulation for cool wet work, 100 g+ for stationary winter work; active crews need less than they expect."),
        ("Waterproof or water-resistant?","Membrane waterproof for wet concrete, snow and rain; treated leather only for dry cold."),
        ("Can I keep dexterity in winter gloves?","Yes with pre-curved, thinner-palm designs and liner gloves for the coldest tasks; bulky gauntlets trade feel for warmth.")]),
 dict(slug="best-work-pants-outdoor-work", cat="Outdoor & Workwear",
  title="Best Work Pants for Outdoor Work and Site Crews (2026 Buyer's Guide)",
  desc="Fabric weight, knee-pad pockets, stretch, water resistance and pocket layout compared for construction, utilities and outdoor work.",
  intro="Work pants take more abrasion than any other garment on site: kneeling on concrete, climbing formwork, brushing rebar and aggregate. The right pair balances fabric toughness against mobility and heat, and the details that matter — knee-pad pockets, gusseted crotch, pocket layout — are exactly what separates workwear brands from hiking trousers. This guide compares the established work-pant classes using manufacturer specifications checked in December 2026.",
  criteria=["Fabric: canvas duck (10–12 oz) resists abrasion best; ripstop blends are lighter and cooler; stretch panels at knee and crotch prevent seam blowouts when kneeling and climbing.",
   "Knee-pad pockets: top-loading or bottom-loading pockets that accept foam inserts beat strap-on pads for all-day kneeling; check insert size compatibility.",
   "Water resistance: DWR-treated fabric sheds light rain and concrete splashes; fully waterproof pants are a separate rain-gear layer, not a daily pant.",
   "Pocket layout: cargo and tool pockets sized for tape, marker and phone; a hammer loop if you carry one; avoid back-pocket-only designs for site work.",
   "Fit and articulation: pre-bent knees and a gusseted crotch matter more than brand; slim fashion cuts restrict kneeling and ladder work.",
   "Hi-vis options: EN ISO 20471 / ANSI 107 rated trousers exist for road and rail work; standard colours do not meet hi-vis class on their own."],
  picks=[
   dict(name="Carhartt Rugged Flex / canvas work-pant class", best="Best all-round site pant",
    specs="Canvas duck with stretch · knee-pad pocket options · reinforced pockets · multiple fits",
    body="The reference work pant in North America: tough canvas, sensible pockets and wide size range. Check the exact model for knee-pad pockets and stretch content, as the range spans basic to premium."),
   dict(name="Dickies / Red Kap work-pant class", best="Best value and uniform programs",
    specs="Poly-cotton twill · wrinkle-resistant · cargo and carpenter variants",
    body="Lighter and cheaper than canvas duck, easy to wash, and the standard for uniform issue. Less abrasion resistance for heavy groundworks; good for finishing trades and warehouse work."),
   dict(name="Helly Hansen Workwear / Fristads class (EU workwear)", best="Best technical features",
    specs="Stretch panels · knee-pad pockets to EN 14404 · hi-vis options · articulated knees",
    body="European workwear brands lead on ergonomics: articulated knees, certified knee-pad systems and hi-vis variants. Verify EN 14404 knee protection level if kneeling is your main hazard."),
   dict(name="Softshell hiking-pant class (e.g. outdoor brands)", best="Best for surveyors and inspectors",
    specs="Stretch softshell · DWR finish · light weight · no tool pockets",
    body="Comfortable for walking distance and light duties, and sheds light rain. Not built for kneeling on concrete or carrying tools; choose workwear cuts for trade work.")],
  mistakes=["Buying hiking trousers for kneeling trades; the knees wear through in weeks without reinforcement or pad pockets.",
   "Ignoring knee protection: repeated kneeling on concrete is a documented injury risk; use pad pockets or strap-on pads.",
   "Choosing the heaviest canvas for summer work and overheating; match fabric weight to season."],
  faqs=[("Canvas or ripstop work pants?","Canvas duck for abrasion and kneeling; ripstop blends for hot weather and lighter duties."),
        ("Do I need knee-pad pockets?","If you kneel daily, yes — inserts in pockets stay in place better than strap-on pads."),
        ("Are DWR work pants waterproof?","No. DWR sheds light rain; sustained rain needs proper rain gear over the top.")]),
 dict(slug="best-thermal-base-layers-outdoor-work", cat="Outdoor & Workwear",
  title="Best Thermal Base Layers for Outdoor Work and Winter Sites (2026 Guide)",
  desc="Merino vs synthetic, fabric weights, moisture management and layering compared for cold-weather crews, hikers and skiers.",
  intro="A base layer's job is moisture management, not just warmth: sweat that stays on skin chills you at every break. Outdoor crews, winter site workers and skiers all solve the same problem with the same two material families — merino wool and synthetics — in different fabric weights. This guide compares the classes using manufacturer specifications checked in December 2026.",
  criteria=["Material: merino wool regulates temperature and resists odour over multi-day wear; synthetics (polyester/polypropylene) dry faster and cost less but hold odour sooner.",
   "Fabric weight: lightweight (~150 g/m²) for active work and mild cold; midweight (~200–250 g/m²) for winter site work; heavyweight (250 g/m²+) for stationary sub-zero work.",
   "Fit: base layers work skin-tight; a loose fit traps cold air and wicks poorly. Size for contact, not comfort-loose.",
   "Seams and zones: flatlock seams prevent chafing under harnesses and tool belts; mesh zones under arms dump heat during exertion.",
   "Zip neck vs crew: a quarter-zip lets you vent on climbs and seal up at breaks — the single most useful feature for variable work rates.",
   "Care: merino needs gentle washing; synthetics tolerate site laundry. Check shrinkage and pilling guidance before buying multiples."],
  picks=[
   dict(name="Merino midweight class (e.g. Smartwool / Icebreaker 200–250 lines)", best="Best all-round winter base layer",
    specs="100% or blended merino · 200–250 g/m² · natural odour resistance · flatlock seams",
    body="The default recommendation for winter outdoor work: warm when damp, comfortable across temperature swings, and wearable for several days. Higher price and gentler care are the trades."),
   dict(name="Synthetic grid-fleece class (e.g. Polartec Power Grid styles)", best="Best for high-exertion work",
    specs="Polyester grid fleece · fast drying · high warmth-to-weight · zip-neck options",
    body="Grid construction traps air while venting moisture, ideal for crews who alternate hard exertion with standing. Odour builds faster than merino; wash more often."),
   dict(name="Budget synthetic thermal class", best="Best value / crew issue",
    specs="Polyester or polypropylene · lightweight to midweight · low cost per set",
    body="Perfectly functional moisture management at low cost; buy several sets and rotate. Check seam quality and sizing consistency between batches."),
   dict(name="Heavyweight expedition class (250 g/m²+ merino or synthetic)", best="Best for stationary sub-zero work",
    specs="Heavy fabric weight · maximum insulation · often brushed interior",
    body="For crane spotting, inspection and other low-output roles in deep cold. Too warm for active work — you will sweat through it and chill at breaks.")],
  mistakes=["Wearing cotton thermals: cotton holds moisture and chills; it has no place in a winter layering system.",
   "Buying one heavyweight set for active work instead of a midweight you can vent and layer over.",
   "Loose fit: air gaps kill wicking; base layers should fit like a second skin."],
  faqs=[("Merino or synthetic base layers?","Merino for multi-day wear and temperature regulation; synthetics for fast drying and budget."),
        ("What fabric weight for winter site work?","Midweight 200–250 g/m² for most winter work; heavyweight only for stationary sub-zero roles."),
        ("Can I wear base layers under hi-vis?","Yes — base layers sit under your rated hi-vis outer layer, which must remain the visible garment.")]),
 dict(slug="best-work-backpacks-site-outdoor", cat="Outdoor & Workwear",
  title="Best Work Backpacks for Site Engineers, Commuters and Outdoor Use (2026)",
  desc="Capacity, laptop protection, tool organisation, water resistance and harness comfort compared for site and outdoor carry.",
  intro="A site engineer's backpack carries a laptop, drawings, measuring kit, PPE and lunch — and gets dropped on concrete, rained on, and stuffed into site cabins. Outdoor packs solve the weather and comfort side; tool packs solve organisation and durability. This guide compares the classes that bridge both, using manufacturer specifications checked in December 2026.",
  criteria=["Capacity: 20–25 L for daily laptop-plus-essentials; 28–35 L if you carry PPE, boots or a change of clothes; bigger invites overload.",
   "Laptop protection: a suspended, padded sleeve that keeps the laptop off the pack floor when dropped; check the stated laptop size against your machine.",
   "Water resistance: DWR plus covered zips handles rain showers; a built-in or separate rain cover is needed for sustained rain. Fully waterproof packs exist for washdown environments.",
   "Organisation: separate compartments for tools, documents and wet gear; a hard case or pocket for laser measure and instruments.",
   "Harness: padded shoulder straps, sternum strap and a ventilated back panel for walking distance; hip belts help above ~8 kg loads.",
   "Durability: ballistic nylon or heavy polyester (600D+) with reinforced base; zips are the usual failure point — look for quality zip brands and storm flaps."],
  picks=[
   dict(name="Tool-backpack class (e.g. Klein / Veto Pro Pac style)", best="Best for tools-first carry",
    specs="Moulded or reinforced base · dense tool pockets · heavy fabric · laptop options on some models",
    body="Built to stand upright on site and swallow hand tools. Heavier and less comfortable over distance than outdoor packs; check laptop provision, as many tool packs assume none."),
   dict(name="Outdoor daypack class (e.g. Osprey / Deuter 25–32 L lines)", best="Best comfort for walking and travel",
    specs="Ventilated back system · hip belt · rain cover options · hydration compatible",
    body="The comfort benchmark for carrying loads on foot, with real weather protection. Tool organisation is generic; use pouches for instruments and small kit."),
   dict(name="Commuter/urban pack class (e.g. Bellroy / Aer style)", best="Best laptop and document protection",
    specs="Suspended laptop sleeve · weatherproof zips · clean profile · 20–25 L",
    body="Excellent for office-to-site days and travel. Less abrasion tolerance than tool or outdoor packs; keep it off rough ground."),
   dict(name="Waterproof roll-top class", best="Best for wet environments",
    specs="Welded seams · roll-top closure · fully waterproof main compartment",
    body="For marine, utilities and washdown work where rain covers are not enough. Organisation is minimal; everything goes in one dry tube.")],
  mistakes=["Carrying instruments loose with tools; a laser measure needs its case or a padded pocket.",
   "Buying capacity for the biggest day and hauling it half-empty daily; match litres to your normal load.",
   "Trusting 'water-resistant' for a laptop in sustained rain without a rain cover or dry bag."],
  faqs=[("What size backpack for site work?","25–32 L covers laptop, PPE and daily kit for most engineers and supervisors."),
        ("Tool pack or outdoor pack?","Tool pack if hand tools dominate; outdoor pack if walking distance and weather dominate."),
        ("How do I keep a laptop dry?","Suspended sleeve plus rain cover, or a dry bag inside the pack for sustained rain.")]),
 dict(slug="safety-toe-vs-soft-toe-boots", cat="Outdoor & Workwear",
  title="Safety Toe vs Soft Toe Boots: Standards, Rules and How to Choose (2026)",
  desc="ASTM F2413 and EN ISO 20345 explained: steel, composite and alloy toes vs soft-toe hikers, and when each is allowed on site.",
  intro="The most consequential boot decision on a construction site is not brand or waterproofing — it is whether the toe is certified. Safety-toe standards exist because dropped loads, rolling equipment and punctures are routine hazards, and site rules increasingly ban soft-toe footwear outright. This guide explains the standards and the trade-offs, checked against published standards in December 2026.",
  criteria=["US standard: ASTM F2413 covers impact and compression resistance (I/75, C/75 ratings), plus optional electrical hazard (EH), puncture resistance (PR) and metatarsal protection (Mt).",
   "EU standard: EN ISO 20345 classes SB to S7; S3 adds waterproof upper, cleated outsole and penetration resistance — the common construction specification.",
   "Toe materials: steel is slimmest and cheapest; composite is lighter, non-conductive and warmer in winter; aluminium alloy sits between. All must pass the same impact tests to be certified.",
   "Soft toe: hiking and trail boots offer comfort and mobility but zero certified impact protection; acceptable only where site rules explicitly allow them (some surveying, inspection and office-adjacent roles).",
   "Beyond the toe: puncture-resistant midsoles for nail-strewn sites, EH rating near electrical work, slip resistance (ASTM F3445 / EN SRC) for wet decks.",
   "Fit consequence: safety toes need toe-box volume; size with work socks and check width options, especially with composite toes."],
  picks=[
   dict(name="Composite-toe safety boot class", best="Best default for most site roles",
    specs="ASTM F2413 / EN ISO 20345 S3 options · non-metallic · lighter than steel · cold-bridge free",
    body="The modern default: certified protection without steel's weight, conductivity or winter cold bridge. Slightly bulkier toe box; try with thick socks."),
   dict(name="Steel-toe safety boot class", best="Best slim fit and value",
    specs="ASTM F2413 / EN ISO 20345 · slimmest profile · widely available · conducts cold",
    body="Still the slimmest and often cheapest certified option, with the widest size range. In winter, pair with insulated socks; the toe cap conducts cold."),
   dict(name="Alloy-toe (aluminium) class", best="Best lightweight certified option",
    specs="ASTM F2413 · lighter than steel · slimmer than composite",
    body="A middle path for athletic-style safety shoes and boots. Verify the exact model certification; alloy toes appear in lighter footwear where other protections may be absent."),
   dict(name="Soft-toe waterproof hiker class", best="Only where rules allow",
    specs="Waterproof membrane · trail outsole · no impact certification",
    body="Comfortable for distance walking, surveying and inspection where permitted. Never a substitute where safety footwear is mandated — check the site induction rules first.")],
  mistakes=["Assuming a sturdy hiker counts as safety footwear; without ASTM/EN certification it does not.",
   "Buying safety boots without checking site-specific requirements (EH, PR, metatarsal, hi-vis) at induction.",
   "Sizing safety boots like trainers; the toe cap needs volume, especially with winter socks."],
  faqs=[("Composite or steel toe?","Composite for weight and winter warmth; steel for slim fit and value. Both meet the same impact standard."),
        ("What does S3 mean?","EN ISO 20345 S3: safety toe, closed heel, antistatic, energy absorption, penetration resistance, waterproof upper and cleated outsole."),
        ("Can I wear hiking boots on site?","Only if site rules allow soft-toe footwear. Most construction sites require certified safety toes.")]),
 dict(slug="best-waterproof-jackets-outdoor-work", cat="Outdoor & Workwear",
  title="Best Waterproof Jackets for Outdoor Work, Hiking and Site Use (2026)",
  desc="Membranes, waterproof ratings, breathability, hi-vis and hard-hat hoods compared for crews who work in the rain.",
  intro="A waterproof jacket for work has harder requirements than a hiking shell: it must survive abrasion, fit over layers and tool belts, often carry a hi-vis rating, and keep working through a full shift of rain. This guide compares the jacket classes that meet those demands, using manufacturer specifications and standards checked in December 2026.",
  criteria=["Waterproof rating: ~10,000 mm water column with taped seams is the practical floor for all-day rain; 20,000 mm+ for storm exposure. Seam taping matters as much as the number.",
   "Breathability and venting: pit zips and mesh linings dump heat during physical work; fully sealed PVC keeps rain out and sweat in.",
   "Hi-vis compliance: ANSI/ISEA 107 (US) or EN ISO 20471 (EU) class-rated jackets for road, rail and plant work; check the class with hood up and jacket open.",
   "Hood: hard-hat-compatible or helmet-fitting hoods for site work; a standard hiking hood often will not fit over a helmet.",
   "Durability: heavier face fabrics (70D+) and reinforced shoulders for carrying materials; ultralight shells tear on formwork and rebar.",
   "Layering room: size to fit over insulation and a tool belt without restricting reach; check hem length when bending."],
  picks=[
   dict(name="Helly Hansen Workwear / Fristads hi-vis shell class", best="Best professional site jacket",
    specs="EN 343 rain protection · EN ISO 20471 hi-vis options · taped seams · hard-hat hood",
    body="Purpose-built for crews: rated hi-vis, helmet hood and workwear durability. The benchmark where compliance matters."),
   dict(name="Carhartt Storm Defender / workwear shell class", best="Best breathable work jacket",
    specs="Waterproof-breathable membrane · taped seams · workwear pockets · durable face fabric",
    body="For active crews who need breathability with durability. Confirm hi-vis rating separately; not every colourway is class-rated."),
   dict(name="Outdoor hardshell class (e.g. Gore-Tex 3-layer jackets)", best="Best storm protection and breathability",
    specs="3-layer membrane · 20,000 mm+ class ratings · pit zips · helmet-compatible hoods on alpine models",
    body="The performance ceiling for rain and wind, proven in mountains. No hi-vis rating and lighter face fabrics; best for inspection, surveying and outdoor supervision roles."),
   dict(name="PVC / PU rain-jacket class", best="Best for standing water and washdown",
    specs="Fully waterproof coating · hose-cleanable · low breathability · low cost",
    body="Impermeable and cheap for concrete washout, pressure washing and fishing-style work. Sweat management is poor; not for high-exertion shifts.")],
  mistakes=["Wearing a hiking shell where hi-vis is required; the rating, not the colour, is what counts.",
   "Buying on waterproof number alone and ignoring seam taping and venting.",
   "Standard synthetics where flame-resistant clothing is required; buy FR-rated rainwear specifically."],
  faqs=[("What waterproof rating do I need?","Around 10,000 mm with taped seams for all-day rain; higher for storm exposure."),
        ("Do work jackets need hi-vis?","Near traffic or moving plant, yes — ANSI 107 or EN ISO 20471 class-rated garments."),
        ("Hardshell or workwear shell?","Workwear shell for durability and compliance; outdoor hardshell for maximum weather performance in non-hi-vis roles.")]),
 dict(slug="winter-workwear-layering-system", cat="Outdoor & Workwear",
  title="Winter Workwear Layering System: Base, Mid and Shell Explained (2026)",
  desc="How to layer base layers, insulation and waterproof shells for winter site work, with cold-stress guidance and a practical kit list.",
  intro="Cold-weather workwear works as a system, not as one thick coat: a moisture-managing base layer, insulation matched to your work rate, and a windproof/waterproof shell, plus head, hand and foot protection. Get the system right and you stay warm through exertion and breaks; get it wrong and you sweat, then freeze. This guide lays out the system using manufacturer guidance and cold-stress standards checked in December 2026.",
  criteria=["Base layer: merino or synthetic, midweight for winter; never cotton. Quarter-zip for venting between exertion and standing.",
   "Mid layer insulation: fleece for active work (breathes, tolerates damp), synthetic insulated jackets for stationary work and breaks; down loses insulation when wet.",
   "Shell: windproof at minimum; waterproof-breathable with taped seams for rain and wet snow; hi-vis rated where required.",
   "Work-rate matching: active crews need less insulation than they expect; stationary roles (spotting, inspection) need the most. Layer so you can shed one level in seconds.",
   "Extremities: insulated waterproof boots with wool socks, liner-plus-shell glove system, and a helmet liner or balaclava — head and hands drive comfort complaints.",
   "Cold-stress awareness: OSHA and NIOSH guidance stresses recognising hypothermia and frostbite signs, scheduled warm-up breaks, and dry spare layers; employers should have a cold-weather plan."],
  picks=[
   dict(name="Active crew system (groundworks, formwork, steel fixing)", best="High work rate",
    specs="Midweight base · fleece mid · breathable shell · 200 g insulated boots · dexterity gloves + liners",
    body="Built to dump heat: vent the shell, shed the fleece at peak exertion, keep dry spares in the cabin. Over-insulating is the main failure mode."),
   dict(name="Stationary system (inspection, spotting, surveying)", best="Low work rate, deep cold",
    specs="Heavyweight base · synthetic insulated jacket · waterproof shell · 400–600 g boots · gauntlet gloves",
    body="Maximum insulation with windproofing; add hand warmers and a thermos routine. Mobility matters less than heat retention."),
   dict(name="Wet-cold system (rain just above freezing)", best="Hardest conditions",
    specs="Synthetic base (dries fast) · synthetic insulation (warm when damp) · fully taped waterproof shell and bibs",
    body="Wet cold defeats down and cotton. Synthetics throughout, sealed seams, and a full dry change in the vehicle or cabin."),
   dict(name="Budget crew-issue system", best="Value",
    specs="Synthetic thermals · fleece · PVC or PU rain set · insulated boots",
    body="Functional at low cost if sizes fit and spares rotate. Spend first on boots and gloves; extremities fail before torsos.")],
  mistakes=["One thick coat over cotton: sweat-soaked cotton chills you at the first break.",
   "No dry spare layer; a single soaking ends the shift or worse.",
   "Ignoring wind: windproofing the shell matters as much as insulation grams."],
  faqs=[("How many layers for winter site work?","Three: base, insulation, shell — adjusted to work rate, plus head/hand/foot protection."),
        ("Fleece or insulated jacket as mid layer?","Fleece for active work; synthetic insulated jacket for stationary work and breaks."),
        ("What is the biggest winter mistake?","Cotton next to skin and over-insulating during exertion, then chilling in damp layers.")]),
]


# --- Skimlinks qualification upgrade 2026-12-20 ---
# Outbound retailer/brand links per guide. Every URL was checked with curl on
# 2026-12-20; brand category/product pages are used where reachable, otherwise
# the brand/retailer homepage (noted as such in the link text). No prices are
# stated on this site; readers verify price/stock on the retailer page.
OUTBOUND = {
 "best-cooling-clothing-hot-weather-work": [
  ("Ergodyne (official site)", "https://www.ergodyne.com/", "cooling vests and heat-stress PPE"),
  ("Techniche International (official site)", "https://techniche-intl.com/", "evaporative and phase-change cooling garments"),
  ("OccuNomix (official site)", "https://www.occunomix.com/", "cooling and hi-vis workwear")],
 "best-jobsite-fans-ventilation": [
  ("Milwaukee Tool (official site)", "https://www.milwaukeetool.com/", "cordless jobsite fans"),
  ("DeWalt (official site)", "https://www.dewalt.com/", "cordless fans and work lights"),
  ("Big Ass Fans (official site)", "https://www.bigassfans.com/", "industrial drum and area fans")],
 "best-thermal-imaging-cameras-construction": [
  ("FLIR (official site)", "https://www.flir.com/", "thermal imaging cameras for building and electrical work"),
  ("Fluke (official site)", "https://www.fluke.com/", "thermal imagers and electrical test tools"),
  ("Seek Thermal (official site)", "https://www.thermal.com/", "pocket and phone-attached thermal cameras")],
 "best-circular-saws-construction": [
  ("Milwaukee Tool (official site)", "https://www.milwaukeetool.com/", "cordless circular saws"),
  ("DeWalt (official site)", "https://www.dewalt.com/", "circular and track saws"),
  ("SKILSAW (official site)", "https://www.skilsaw.com/", "worm-drive circular saws")],
 "best-dust-extractors-vacuums-construction": [
  ("Festool USA (official site)", "https://www.festoolusa.com/", "HEPA dust extractors"),
  ("Bosch Tools (official site)", "https://www.boschtools.com/", "dust extractors and vacuums"),
  ("Makita (official site)", "https://www.makita.com/", "dust extraction and cordless vacuums")],
 "best-reciprocating-saws-demolition": [
  ("Milwaukee Tool (official site)", "https://www.milwaukeetool.com/", "reciprocating saws and demolition blades"),
  ("DeWalt (official site)", "https://www.dewalt.com/", "reciprocating saws"),
  ("Metabo HPT (official site)", "https://www.metabo-hpt.com/", "cordless reciprocating saws")],
 "best-insulated-tools-electrical-work": [
  ("Wiha Tools (official site)", "https://www.wihatools.com/", "insulated screwdrivers and pliers"),
  ("Klein Tools (official site)", "https://www.kleintools.com/", "insulated hand tools"),
  ("Grainger safety catalogue", "https://www.grainger.com/search?searchQuery=insulated+tool", "insulated tool listings")],
 "best-arc-flash-clothing-ppe": [
  ("Bulwark (official site)", "https://www.bulwark.com/", "arc-rated and flame-resistant clothing"),
  ("Tyndale USA (official site)", "https://www.tyndaleusa.com/", "arc-rated clothing programmes"),
  ("DragonWear (official site)", "https://www.dragonwear.com/", "arc-rated base layers and clothing")],
 "best-nail-guns-framing-finishing": [
  ("Paslode (official site)", "https://www.paslode.com/", "framing and finishing nailers"),
  ("Milwaukee Tool (official site)", "https://www.milwaukeetool.com/", "cordless nailers"),
  ("Metabo HPT (official site)", "https://www.metabo-hpt.com/", "pneumatic and cordless nailers")],
 "best-rebar-locators-cover-meters": [
  ("Screening Eagle (official site)", "https://www.screeningeagle.com/", "cover meters and concrete inspection"),
  ("Hilti (official site)", "https://www.hilti.com/", "detection and scanning tools"),
  ("Bosch Tools (official site)", "https://www.boschtools.com/", "wall scanners and detectors")],
 "best-sound-level-meters-noise-surveys": [
  ("Extech Instruments (official site)", "https://www.extech.com/", "sound level meters and calibrators"),
  ("Fluke (official site)", "https://www.fluke.com/", "noise and environmental meters"),
  ("Grainger safety catalogue", "https://www.grainger.com/search?searchQuery=sound+level+meter", "sound level meter listings")],
 "best-laser-distance-measurer-construction": [
  ("Bosch Tools (official site)", "https://www.boschtools.com/", "GLM laser measure range and datasheets"),
  ("Leica Geosystems (official site)", "https://www.leica-geosystems.com/", "DISTO laser distance meters"),
  ("Grainger safety & tools catalogue", "https://www.grainger.com/search?searchQuery=laser+distance+meter", "laser distance meter listings")],
 "bosch-glm165-vs-leica-disto-d2": [
  ("Bosch Tools (official site)", "https://www.boschtools.com/", "GLM165-27CG specifications"),
  ("Leica Geosystems (official site)", "https://www.leica-geosystems.com/", "DISTO D2 specifications")],
 "best-tape-measure-construction": [
  ("Milwaukee tape measures", "https://www.milwaukeetool.com/Products/Measuring-Tools/Tape-Measures", "STUD tape measure range"),
  ("Stanley Tools (official site)", "https://www.stanleytools.com/", "FATMAX tape measures"),
  ("Komelon USA (official site)", "https://www.komelonusa.com/", "dual-scale tape measures")],
 "how-to-choose-laser-level": [
  ("Topcon Positioning lasers", "https://www.topconpositioning.com/lasers", "rotary and grade lasers"),
  ("DeWalt (official site)", "https://www.dewalt.com/", "cross-line and rotary laser levels"),
  ("Bosch Tools (official site)", "https://www.boschtools.com/", "laser level range")],
 "best-digital-angle-finder": [
  ("Wixey (official site)", "https://www.wixey.com/", "digital angle gauges"),
  ("Klein Tools (official site)", "https://www.kleintools.com/", "digital angle finders and levels")],
 "best-safety-glasses-construction": [
  ("Pyramex Safety (official site)", "https://www.pyramexsafety.com/", "Z87+ safety glasses range"),
  ("Uline safety glasses", "https://www.uline.com/Grp_260/Safety-Glasses", "retailer listings for site eyewear"),
  ("uvex safety (official site)", "https://www.uvex-safety.com/", "anti-fog safety eyewear")],
 "best-work-gloves-rebar-concrete": [
  ("Mechanix Wear (official site)", "https://www.mechanix.com/", "cut-resistant work gloves"),
  ("Magid Glove & Safety (official site)", "https://www.magidglove.com/", "ANSI cut-level glove range"),
  ("Ergodyne (official site)", "https://www.ergodyne.com/", "work gloves and PPE")],
 "best-hearing-protection-construction": [
  ("Grainger safety catalogue", "https://www.grainger.com/search?searchQuery=earplugs+and+earmuffs+with+nrr+ratings", "earplugs and earmuffs with NRR ratings"),
  ("Uline (official site)", "https://www.uline.com/", "hearing protection listings"),
  ("Ergodyne (official site)", "https://www.ergodyne.com/", "hearing protection range")],
 "best-respirator-concrete-dust-silica": [
  ("MSA Safety (official site)", "https://www.msasafety.com/", "half-mask respirators and filters"),
  ("Sundstrom Safety (official site)", "https://www.sundstromsafety.com/", "half-mask respirator systems"),
  ("GVS (official site)", "https://www.gvs.com/", "respiratory protection range")],
 "best-knee-pads-concrete-work": [
  ("Ergodyne (official site)", "https://www.ergodyne.com/", "ProFlex knee pad range"),
  ("Grainger safety catalogue", "https://www.grainger.com/search?searchQuery=knee+pad", "knee pad listings"),
  ("Uline (official site)", "https://www.uline.com/", "knee protection listings")],
 "best-tool-belt-site-engineer": [
  ("Klein Tools (official site)", "https://www.kleintools.com/", "tool belts and pouches"),
  ("Occidental Leather (official site)", "https://www.occidentalleather.com/", "leather tool belt systems"),
  ("ToughBuilt (official site)", "https://www.toughbuilt.com/", "clip-on pouch systems")],
 "site-engineer-measuring-kit-checklist": [
  ("Bosch Tools (official site)", "https://www.boschtools.com/", "laser measures and levels"),
  ("Milwaukee tape measures", "https://www.milwaukeetool.com/Products/Measuring-Tools/Tape-Measures", "tape measure range"),
  ("Klein Tools (official site)", "https://www.kleintools.com/", "angle finders and hand tools")],
 "best-waterproof-work-boots": [
  ("KEEN Utility work boots", "https://www.keenfootwear.com/collections/work", "waterproof composite-toe work boots"),
  ("Danner men's work boots", "https://www.danner.com/men/work", "waterproof work boot range"),
  ("Merrell men's work boots", "https://www.merrell.com/US/en/mens-work-boots/", "waterproof work and hiker range")],
 "best-headlamps-night-work-camping": [
  ("Petzl lighting", "https://www.petzl.com/US/en/Sport/Lighting", "ACTIK and headlamp range"),
  ("Fenix headlamps", "https://www.fenixlighting.com/collections/headlamps", "high-output headlamps"),
  ("Black Diamond (official site)", "https://www.blackdiamondequipment.com/", "Spot headlamp range")],
 "best-rain-gear-outdoor-work": [
  ("Grundens rain gear", "https://grundens.com/collections/rain-gear", "commercial rain gear range"),
  ("Frogg Toggs (official site)", "https://www.froggtoggs.com/", "lightweight packable rainwear"),
  ("Fristads workwear (official site)", "https://www.fristads.com/en", "EU workwear rain shells")],
 "best-insulated-work-gloves-winter": [
  ("Kinco (official site)", "https://kinco.com/", "insulated leather work gloves"),
  ("Mechanix Wear (official site)", "https://www.mechanix.com/", "ColdWork insulated gloves"),
  ("Magid Glove & Safety (official site)", "https://www.magidglove.com/", "insulated glove range")],
 "best-work-pants-outdoor-work": [
  ("Dickies (official site)", "https://www.dickies.com/", "work pants range"),
  ("Fristads workwear (official site)", "https://www.fristads.com/en", "EU work trousers"),
  ("Blaklader (official site)", "https://www.blaklader.com/", "workwear trousers")],
 "best-thermal-base-layers-outdoor-work": [
  ("Smartwool men's base layers", "https://www.smartwool.com/men/base-layers.html", "merino base layer range"),
  ("Polartec fabrics", "https://www.polartec.com/fabrics", "grid-fleece and synthetic insulation fabrics"),
  ("Sportsman's Warehouse (official site)", "https://www.sportsmans.com/", "US outdoor retailer base layers")],
 "best-work-backpacks-site-outdoor": [
  ("Klein Tools (official site)", "https://www.kleintools.com/", "tool backpacks"),
  ("Osprey (official site)", "https://www.osprey.com/", "daypack range"),
  ("Deuter (official site)", "https://www.deuter.com/", "daypack range"),
  ("Bellroy (official site)", "https://bellroy.com/", "commuter backpacks")],
 "safety-toe-vs-soft-toe-boots": [
  ("KEEN Utility work boots", "https://www.keenfootwear.com/collections/work", "composite-toe safety boots"),
  ("Danner men's work boots", "https://www.danner.com/men/work", "safety-toe work boots"),
  ("Merrell men's work boots", "https://www.merrell.com/US/en/mens-work-boots/", "soft-toe waterproof hikers")],
 "best-waterproof-jackets-outdoor-work": [
  ("Grundens rain gear", "https://grundens.com/collections/rain-gear", "waterproof work jackets"),
  ("Fristads workwear (official site)", "https://www.fristads.com/en", "hi-vis waterproof shells"),
  ("Blaklader (official site)", "https://www.blaklader.com/", "waterproof workwear jackets")],
 "winter-workwear-layering-system": [
  ("Smartwool men's base layers", "https://www.smartwool.com/men/base-layers.html", "merino base layers"),
  ("Polartec fabrics", "https://www.polartec.com/fabrics", "mid-layer fleece fabrics"),
  ("Fristads workwear (official site)", "https://www.fristads.com/en", "winter workwear systems")],
 "what-does-ip65-mean-laser-measure": [
  ("Bosch Tools (official site)", "https://www.boschtools.com/", "IP65-rated GLM laser measures"),
  ("Leica Geosystems (official site)", "https://www.leica-geosystems.com/", "DISTO sealing ratings")],
 "green-vs-red-laser-measure-outdoors": [
  ("Bosch Tools (official site)", "https://www.boschtools.com/", "green-beam GLM models"),
  ("Leica Geosystems (official site)", "https://www.leica-geosystems.com/", "red-beam DISTO models")],
 "how-long-do-waterproof-work-boots-stay-waterproof": [
  ("KEEN Utility work boots", "https://www.keenfootwear.com/collections/work", "waterproof boot construction and care"),
  ("Danner men's work boots", "https://www.danner.com/men/work", "waterproof lining and boot care"),
  ("Merrell men's work boots", "https://www.merrell.com/US/en/mens-work-boots/", "waterproof membrane boots")],
 "composite-toe-vs-steel-toe-boots": [
  ("KEEN Utility work boots", "https://www.keenfootwear.com/collections/work", "composite-toe models"),
  ("Danner men's work boots", "https://www.danner.com/men/work", "steel and composite toe models")],
 "what-nrr-rating-construction-hearing-protection": [
  ("Grainger safety catalogue", "https://www.grainger.com/search?searchQuery=nrr+rated+earplugs+and+earmuffs", "NRR-rated plugs and muffs"),
  ("Uline (official site)", "https://www.uline.com/", "hearing protection listings"),
  ("Ergodyne (official site)", "https://www.ergodyne.com/", "hearing protection range")],
 "best-cordless-drill-driver-site-diy": [
  ("DeWalt (official site)", "https://www.dewalt.com/", "20V MAX cordless drill/driver range and datasheets"),
  ("Milwaukee Tool (official site)", "https://www.milwaukeetool.com/", "M18 and M12 drill/driver range"),
  ("Bosch Tools (official site)", "https://www.boschtools.com/", "18V drill/driver range and specifications")],
 "best-hi-vis-vests-jackets-construction": [
  ("Ergodyne (official site)", "https://www.ergodyne.com/", "hi-vis vests and ANSI 107 garments"),
  ("Fristads workwear (official site)", "https://www.fristads.com/en", "EN ISO 20471 hi-vis workwear"),
  ("Blaklader (official site)", "https://www.blaklader.com/", "hi-vis jackets and trousers")],
 "best-heated-jackets-construction-winter": [
  ("Milwaukee Tool (official site)", "https://www.milwaukeetool.com/", "heated jackets and 12V battery platform"),
  ("DeWalt (official site)", "https://www.dewalt.com/", "heated workwear range"),
  ("Makita (official site)", "https://www.makita.com/", "heated jackets and battery platform")],
 "best-spirit-levels-construction": [
  ("Empire Level (official site)", "https://www.empirelevel.com/", "box, I-beam and torpedo levels"),
  ("Klein Tools (official site)", "https://www.kleintools.com/", "levels and measuring tools"),
  ("Stanley Tools (official site)", "https://www.stanleytools.com/", "spirit levels")],
 "best-hard-hats-construction-ansi-en397": [
  ("Ergodyne (official site)", "https://www.ergodyne.com/", "hard hats and PPE"),
  ("Grainger safety catalogue", "https://www.grainger.com/search?searchQuery=ansi+hard+hats+and+helmets", "ANSI hard hats and helmets"),
  ("Uline (official site)", "https://www.uline.com/", "hard hat listings")],
 "best-tripod-work-lights-site": [
  ("Milwaukee Tool (official site)", "https://www.milwaukeetool.com/", "tripod and area lights"),
  ("DeWalt (official site)", "https://www.dewalt.com/", "cordless work lights"),
  ("Makita (official site)", "https://www.makita.com/", "work lights and battery platform")],
 "best-ice-cleats-work-boots-winter": [
  ("Kahtoola (official site)", "https://kahtoola.com/", "traction devices for boots"),
  ("Ergodyne (official site)", "https://www.ergodyne.com/", "ice traction PPE"),
  ("Grainger safety catalogue", "https://www.grainger.com/search?searchQuery=ice+cleats+and+traction+aids", "ice cleats and traction aids")],
 "best-wall-scanners-stud-finders-construction": [
  ("Bosch Tools (official site)", "https://www.boschtools.com/", "wall scanners and detectors"),
  ("DeWalt (official site)", "https://www.dewalt.com/", "stud finders and scanners"),
  ("Fluke (official site)", "https://www.fluke.com/", "electrical test and detection tools")],
 "best-rolling-tool-boxes-site": [
  ("Milwaukee Tool (official site)", "https://www.milwaukeetool.com/", "modular rolling storage"),
  ("DeWalt (official site)", "https://www.dewalt.com/", "rolling tool storage systems"),
  ("Klein Tools (official site)", "https://www.kleintools.com/", "tool backpacks and storage")],
 "best-moisture-meters-construction": [
  ("Wagner Meters (official site)", "https://www.wagnermeters.com/", "pinless moisture meters"),
  ("Fluke (official site)", "https://www.fluke.com/", "moisture and environmental meters"),
  ("Grainger safety catalogue", "https://www.grainger.com/search?searchQuery=moisture+meter", "moisture meter listings")],
 "best-first-aid-kits-construction-site": [
  ("Grainger safety catalogue", "https://www.grainger.com/search?searchQuery=ansi+first+aid+kits", "ANSI first aid kits"),
  ("Uline (official site)", "https://www.uline.com/", "first aid kit listings"),
  ("Ergodyne (official site)", "https://www.ergodyne.com/", "first aid and PPE")],
 "best-measuring-wheels-survey": [
  ("Empire Level (official site)", "https://www.empirelevel.com/", "measuring wheels"),
  ("Stanley Tools (official site)", "https://www.stanleytools.com/", "measuring tools"),
  ("Klein Tools (official site)", "https://www.kleintools.com/", "measuring tools")],
 "best-utility-knives-construction": [
  ("Martor (official site)", "https://www.martor.com/", "safety knives and cutters"),
  ("Stanley Tools (official site)", "https://www.stanleytools.com/", "utility knives"),
  ("Klein Tools (official site)", "https://www.kleintools.com/", "utility knives and hand tools")],
 "best-fall-arrest-harness-construction": [
  ("Ergodyne (official site)", "https://www.ergodyne.com/", "fall protection harnesses"),
  ("Grainger safety catalogue", "https://www.grainger.com/search?searchQuery=ansi+fall+protection", "ANSI fall protection"),
  ("Uline (official site)", "https://www.uline.com/", "safety harness listings")],
 "best-upf-sun-protection-clothing-outdoor-work": [
  ("Fristads workwear (official site)", "https://www.fristads.com/en", "UV-protective workwear"),
  ("Blaklader (official site)", "https://www.blaklader.com/", "workwear range"),
  ("Ergodyne (official site)", "https://www.ergodyne.com/", "sun protection PPE")],
 "how-to-choose-cordless-impact-driver": [
  ("Makita Australia TD001GZ", "https://makita.com.au/cordless/xgt-40v-80v-max/drills-fastening/impact-drivers/td001gz-40v-max-brushless-impact-driver", "220 Nm max tightening torque, skin and with-battery weights"),
  ("DEWALT DCF845B", "https://www.dewalt.com/en-us/product/dcf845b/20v-max-xr-3-speed-impact-14-driver-tool-only", "1,825 in-lbs max torque, tool only"),
  ("Milwaukee 2957-20", "https://www.milwaukeetool.com/products/details/m18-fuel-1-4-hex-impact-driver-w-one-key/2957-20", "2,000 in-lbs torque, 4-mode drive control"),
  ("Bosch GDR 18V-210 C", "https://www.bosch-professional.com/gb/en/products/gdr-18v-210-c-06019J0100", "210 Nm tightening torque, 1.1 kg excluding battery")],
 "how-to-choose-cordless-angle-grinder": [
  ("Makita Australia GA044GZ02", "https://makita.com.au/cordless/xgt-40v-80v-max/grinding-sanding-polishing/angle-grinders/ga044gz02-40v-max-brushless-x-lock-125mm-5-paddle-switch-angle-grinder", "125 mm X-Lock, 3,000-8,500 rpm variable speed"),
  ("DEWALT DCG413FB", "https://www.dewalt.com/en-us/product/dcg413fb/20v-max-xr-5-in-flathead-paddle-switch-small-angle-grinder-kickback-brake-tool", "paddle switch, Kickback Brake, tool only"),
  ("Milwaukee 2880-20 manual", "https://documents.milwaukeetool.com/58-14-0243D2.pdf", "RAPIDSTOP brake, Type 27 and Type 1 guard warnings"),
  ("Bosch Canada GWX18V-50PCB14 kit", "https://www.boschtools.com/ca/en/products/gwx18v-50pcb14-06017B0613", "X-LOCK kit with 8 Ah battery and fast charger")],
 "how-to-choose-cordless-sds-plus-rotary-hammer": [
  ("Makita GRH07M1W", "https://makitatools.com/products/details/GRH07M1W", "DX15 HEPA extractor included, 3.7 J no EPTA label"),
  ("DEWALT DCH273B", "https://www.dewalt.com/en-us/product/dch273b/20v-max-xr-sds-plus-brushless-1-l-shape-rotary-hammer-tool-only", "2.1 J, bare tool, extractor sold separately"),
  ("Milwaukee 2912-20", "https://www.milwaukeetool.com/products/details/m18-fuel-1-sds-plus-rotary-hammer/2912-20", "2 ft-lbs, bare tool, HAMMERVAC sold separately"),
  ("Bosch GBH18V-28CN", "https://www.boschtools.com/ca/en/products/gbh18v-28cn-0611920010", "2.6 ft-lbs EPTA, bare tool, 7.3 lb without battery")],
 "how-to-choose-cordless-framing-nailer": [
  ("Makita Australia BN001GZ", "https://makita.com.au/cordless/xgt-40v-80v-max/drills-fastening/nailers-staplers/bn001gz-40v-max-brushless-90mm-framing-nailer", "30-34 degree clipped head, skin version weights"),
  ("DEWALT DCN930B", "https://www.dewalt.com/en-us/product/dcn930b/20v-max-xr-brushless-30deg-paper-collated-framing-nailer-tool-only", "30 degree paper collated, tool only, LED indicator"),
  ("Milwaukee 2745-20", "https://www1.milwaukeetool.com/products/details/m18-fuel-30-degree-framing-nailer/2745-20", "30 degree framing nailer, bare tool"),
  ("Bosch EXNH18V-90MRN", "https://www.boschtools.com/us/en/products/exnh18v-90mrn-06019R1310", "21 degree plastic collated full round head, 37-nail magazine")],
 "how-to-choose-cordless-brad-nailer": [
  ("DEWALT DCN680B", "https://www.dewalt.com/en-us/product/dcn680b/20v-max-xr-18ga-cordless-brad-nailer-tool-only", "18Ga brad nailer, tool only, multi-functional LED"),
  ("Milwaukee 2746-20 manual", "https://documents.milwaukeetool.com/58-14-0142d2.pdf", "110-nail magazine, 0-degree collation, depth selector"),
  ("Bosch GNH18V-18MN", "https://www.boschtools.com/us/en/products/gnh18v-18mn-0601482410", "105-nail magazine, double LED work light, nailer only"),
  ("Makita DBN501 manual", "https://www.icmsmakita.eu/CMS/custom/fi/attachments/user_manuals/User_manuals_EU1/DBN501.pdf", "15-50 mm brads, 110 magazine, 8.0 mm depth range")],
 "how-to-choose-cordless-finish-nailer": [
  ("Makita Australia DBN610Z", "https://makita.com.au/cordless/lxt-18v-36v/drills-fastening/nailers-staplers/dbn610z-18v-16ga-angled-finishing-nailer", "16Ga 20-degree, 110 magazine, skin and with-battery weights"),
  ("DEWALT DCN660B", "https://www.dewalt.com/en-us/product/dcn660b/20v-max-xr-16ga-cordless-angled-finish-nailer-tool-only", "16Ga angled tool only; degree, magazine and weight not stated on page opened"),
  ("Milwaukee 2841-21CT kit", "https://www.milwaukeetool.com/2841-21ct", "16Ga 20-degree kit; 2841-20 is the bare tool"),
  ("Bosch Canada GNH18V-16MAN", "https://www.boschtools.com/ca/en/products/gnh18v-16man-0601482010", "16Ga 20-degree, 105 magazine, nailer only; MAB12 is the kit")],
 "how-to-choose-cordless-mitre-saw": [
  ("Makita Australia LS002GZ", "https://makita.com.au/cordless/xgt-40v-80v-max/saws/mitre-slide-compound-saws/ls002gz-40v-max-brushless-216mm-8-1-2-slide-compound-saw", "216 mm sliding compound, skin version"),
  ("DEWALT DCS361B", "https://www.dewalt.com/en-us/product/dcs361b/20v-max-7-14-sliding-miter-saw-tool-only", "7-1/4 in. sliding mitre saw, tool only, left bevel only"),
  ("Milwaukee 2734-20 manual", "https://documents.milwaukeetool.com/58-14-0004d3.pdf", "10 in. dual bevel capacities and cut-line indicator"),
  ("Bosch GCM 18V-254 D", "https://www.bosch-professional.com/ng/en/products/gcm-18v-254-d-0601B51100", "254 mm BITURBO, dual laser lines, bare tool")],
 "how-to-choose-cordless-table-saw": [
  ("Makita LH001GZ", "https://makita.ae/product/cordless-table-top-miter-saw-xgt-lh001gz/", "mitre/table combination tool, 40 mm table-mode height"),
  ("DEWALT DCS7485B", "https://www.dewalt.com/en-us/product/dcs7485b/60v-max-table-saw-tool-only", "210 mm dedicated table saw, tool only; T1 is the kit"),
  ("Milwaukee 2736-20", "https://www.milwaukeetool.com/2736-20", "8-1/4 in. table saw, 24-1/2 in. rip capacity, tool only")],
 "how-to-choose-cordless-plunge-saw": [
  ("Makita Australia SP001GZ03", "https://makita.com.au/cordless/xgt-40v-80v-max/saws/circular-saws/sp001gz03-40v-max-brushless-aws-165mm-6-1-2-plunge-cut-saw", "165 mm plunge saw, rail optional, no battery/charger/rail listed"),
  ("DEWALT DCS520B", "https://www.dewalt.com/en-us/product/dcs520b/60v-max-6-12-in-brushless-tracksaw-tool-only", "165 mm track saw, on-track depth stated, tool only, no track included")],
 "how-to-choose-cordless-impact-wrench": [
  ("Makita Australia DTW1002Z", "https://makita.com.au/cordless/lxt-18v-36v/drills-fastening/impact-wrenches/dtw1002z-18v-mobile-brushless-12-impact-wrench", "skin tool page, Hard 1,050 Nm tightening, 1,600 Nm nut busting"),
  ("DEWALT DCF891B", "https://www.dewalt.com/en-us/product/dcf891b/20v-max-xr-12-in-mid-range-impact-wrench-hog-ring-anvil-tool-only", "600 ft-lbs fastening, 800 ft-lbs breakaway, tool only"),
  ("Milwaukee 2967-20 manual", "https://documents.milwaukeetool.com/58-14-9835d3.pdf", "battery-dependent torque maxima, XC5.0 versus FORGE"),
  ("Bosch GDS18V-740CN", "https://www.boschtools.com/us/en/products/gds18v-740cn-06019J8017", "740 ft-lbs fastening, 1,180 ft-lbs breakaway, connected-ready bare version")],
 "how-to-choose-cordless-oscillating-multi-tool": [
  ("Makita Australia DTM52ZX3", "https://makita.com.au/cordless/lxt-18v-36v/multi-tools/dtm52zx3-18v-brushless-multi-tool", "StarlockMax, 1.8 degrees left/right, skin and with-battery weights"),
  ("DEWALT DCS359B", "https://www.dewalt.com/en-us/product/dcs359b/20v-max-xr-oscillating-multi-tool-tool-only", "Quick-Change clamp, LED worklight, tool only"),
  ("Milwaukee 2836-21", "https://www.milwaukeetool.com/2836-21", "M18 FUEL kit, Auto-Load, 180-degree LED"),
  ("Bosch Canada GOP18V-40N", "https://www.boschtools.com/ca/en/products/gop18v-40n-06012C0010", "StarlockMax snap-in, one blade included, no battery/charger")],
 "how-to-choose-cordless-jigsaw": [
  ("Makita Australia DJV184Z", "https://makita.com.au/cordless/lxt-18v-36v/saws/jigsaws/djv184z-18v-brushless-jigsaw", "23 mm stroke, bare tool, LED not stated on page opened"),
  ("DEWALT DCS334B", "https://www.dewalt.com/en-us/product/dcs334b/20v-max-xr-cordless-jig-saw-tool-only", "tool only; stroke, spm and capacity figures are manual-sourced"),
  ("Bosch GST18V-50N", "https://www.boschtools.com/us/en/products/gst18v-50n-06015B3011", "bare tool, LED and dust blower, steel capacity differs page versus manual")],
}

ARTICLES += [
 dict(slug="what-does-ip65-mean-laser-measure", cat="Measuring Tools", published="2026-12-20",
  title="What Does IP65 Mean on a Laser Measure? IP Ratings Explained for Site Work",
  desc="IP65, IP54 and IP67 decoded: what the digits promise for dust and water, and which rating a laser distance measurer needs on concrete, demolition and outdoor work.",
  intro="IP65 on a laser measure is not marketing decoration: it is a tested promise about dust and water, defined by IEC 60529. The first digit covers solid particles, the second covers water. Understanding the two digits tells you whether a measure will survive concrete dust, rain on an open deck, or a washdown — and whether you are paying for sealing you do not need. This guide explains the scale from the standard, then applies it to the laser measures in our main comparison.",
  criteria=["First digit 6 = dust-tight: no dust ingress under test conditions. Digit 5 = dust-protected: limited ingress that must not interfere with operation.",
   "Second digit 5 = protected against water jets from any direction. Digit 4 = splashing water. Digit 7 = temporary immersion, a different test from jets.",
   "IP65 therefore means dust-tight plus water-jet proof: the right level for concrete cutting dust, rain and site washdowns.",
   "IP54 means dust-protected plus splash-proof: fine for fit-out and interiors, weaker in driving dust and rain.",
   "An IP rating applies to the sealed housing as tested; a cracked case, open battery door or damaged gasket voids the promise in practice.",
   "Sealing does not equal drop resistance: check drop claims separately, and keep the pouch and wrist loop in use."],
  picks=[
   dict(name="IP65 laser measures (e.g. Bosch GLM165 class)", best="Best for concrete, demolition and outdoor decks",
    specs="IEC 60529 IP65 · dust-tight · water-jet proof · sealed keypad and housing",
    body="On groundworks, concrete frames and demolition, fine dust is the main killer of electronics and optics. A dust-tight housing with jet-proof sealing means you can wipe the unit down, work through rain showers and store it in a dusty cabin without the display fogging or keys failing. If your measuring happens outdoors or around cutting and grinding, IP65 is the rating to insist on, and it is one reason the green-beam Bosch class leads our main laser measure guide for mixed site work."),
   dict(name="IP54 laser measures (e.g. Leica DISTO D2 class)", best="Best for fit-out, surveying and interiors",
    specs="IEC 60529 IP54 · dust-protected · splash-proof · folding endpiece models common",
    body="IP54 is not a defect; it is a different design point. Interior surveying and fit-out work values the folding endpiece, measurement logic and range more than jet-proof sealing, and splash protection covers the realistic water risk indoors. The trade is discipline: keep the unit out of driving rain and heavy dust, dry it before storage, and do not leave it on a wet slab. Many long-range precision models sit at IP54, so the choice is about environment, not quality."),
   dict(name="Unrated budget laser measures", best="Only as a backup or estimating tool",
    specs="No IEC 60529 rating stated · sealing unknown · accuracy claims vary",
    body="If a listing quotes range and accuracy but no IP rating, assume the housing is not sealed to any tested standard. That can still be acceptable as a second unit in the truck for rough quantities, but do not rely on it for payment measurements or setting out, and expect dust to shorten its life. The saving disappears quickly if the unit fails mid-project and a replacement has to be bought at short notice.")],
  mistakes=["Reading IP65 as waterproof for immersion: jet-proof (5) and immersion (7) are different tests; do not drop an IP65 measure in a puddle and expect the rating to save it.",
   "Assuming a higher second digit always includes the lower ones: IP67 does not automatically mean jet-proof unless dual-rated IP65/IP67.",
   "Ignoring the battery door and endpiece seals after a drop; inspect gaskets when you change batteries."],
  faqs=[("Is IP65 enough for rain on site?","Yes. IP65 covers water jets from any direction, which includes heavy rain. It does not cover immersion, so retrieve a dropped unit from standing water quickly and dry it."),
        ("IP54 or IP65 for a laser measure?","IP65 for outdoor, concrete and demolition work; IP54 is acceptable for interiors and fit-out where range and measurement functions matter more. See our laser distance measurer guide for model-level picks."),
        ("Does IP65 make a laser measure drop-proof?","No. Ingress protection and impact resistance are separate; check the manufacturer's drop specification and use the pouch.")]),
 dict(slug="green-vs-red-laser-measure-outdoors", cat="Measuring Tools", published="2026-12-20",
  title="Green vs Red Laser Measure: Which Beam Is Easier to See Outdoors?",
  desc="Green beams are up to four times more visible than red in bright conditions. Here is when that matters on site, what it costs in battery life, and which to buy.",
  intro="The single biggest usability difference between modern laser distance measurers is beam colour. Human eyes are most sensitive to green light around 555 nm, so a green laser dot looks far brighter than a red dot of the same power — manufacturers commonly quote up to four times the visibility. On a sunlit slab or a bright shell-and-core floor, that decides whether you find the dot in two seconds or hunt for it for thirty. This guide explains the trade-offs honestly, including battery life and price class, without inventing test numbers.",
  criteria=["Visibility: green wins in daylight, bright interiors and long shots across sunlit floors; red is fine in shade and normal indoor light.",
   "Battery: green diodes draw more power, so expect shorter runtime per charge or set of cells; check the datasheet figure, not the headline.",
   "Range and accuracy are independent of colour: a red-beam long-range model still out-ranges a green-beam short-range one.",
   "Target surface matters for both colours: dark, rough or angled surfaces weaken the return; a target plate helps either beam.",
   "Laser class and eye safety: site laser measures are typically Class 2; never stare into the beam regardless of colour.",
   "Price class: green models usually sit one price step above the equivalent red model; decide if your environment justifies it."],
  picks=[
   dict(name="Green-beam class (e.g. Bosch GLM165-27CG)", best="Best for outdoor and bright-shell measuring",
    specs="Green beam · 50 m class range · IP65 sealing on leading models · Bluetooth options",
    body="If you measure slab dimensions, facade openings or room sizes on bright floors, green is the practical choice: the dot stays findable at distances where red disappears into glare. The costs are real but manageable — higher purchase price and faster battery drain — and both are outweighed when measuring is a daily task rather than an occasional one. Pair green with IP65 sealing and you have the combination our main guide recommends for mixed indoor and outdoor site work."),
   dict(name="Red-beam long-range class (e.g. Leica DISTO D2)", best="Best for range, interiors and surveying logic",
    specs="Red beam · 100 m class range · IP54 sealing · folding endpiece · Bluetooth",
    body="Red remains the standard where range and measurement functions lead: surveying interiors, long bays and facades from shade, and corner work with a folding endpiece. Indoors the red dot is perfectly visible, battery life is longer, and the money saved versus green can buy range instead. The weakness appears only when you step into direct sun at distance; a target plate, shading the target with your body, or measuring at a quieter hour usually solves it."),
   dict(name="Red-beam value class (e.g. Bosch GLM165-27C)", best="Best value professional pick for indoor work",
    specs="Red beam · 50 m class range · IP65 sealing · AA batteries on many models",
    body="The same accuracy and sealing as green equivalents for less money, with easy-to-swap AA cells. For fit-out, services coordination and quantity checks under a roof, this is often the rational buy. Be honest about your environment, though: if half your measuring is outdoors, the daily frustration of hunting a red dot costs more time than the price difference ever saved.")],
  mistakes=["Comparing beam colour while ignoring range: a 50 m green unit cannot measure a 90 m warehouse bay, however visible the dot.",
   "Trusting visibility claims without checking laser class and output power on the datasheet.",
   "Measuring to glass or polished steel with either colour and trusting the reading; use a matte target."],
  faqs=[("Is a green laser measure worth it?","Yes if you regularly measure in daylight or bright interiors; no if nearly all your work is indoors, where red is visible and cheaper with longer battery life."),
        ("Does beam colour affect accuracy?","No. Accuracy is set by the measurement electronics and conditions; both colours are rated around plus or minus 1.5 mm in the professional class."),
        ("Why do green models cost more?","Green laser diodes are more complex to produce and draw more power, so manufacturers price green models a step above red equivalents.")]),
 dict(slug="how-long-do-waterproof-work-boots-stay-waterproof", cat="Outdoor & Workwear", published="2026-12-20",
  title="How Long Do Waterproof Work Boots Stay Waterproof? Membrane Life and Care",
  desc="Waterproof membranes fail from flexing, contamination and neglected leather, not from a fixed expiry date. How long boots really stay dry, and the care that extends it.",
  intro="There is no honest fixed number of months for waterproof boot life, and any guide that gives one without conditions is guessing. A waterproof membrane boot stays dry until one of three things happens: the membrane or its seams are damaged by flexing and abrasion, the outer leather or fabric wets out and overwhelms the system, or water simply comes over the top. With daily site use and basic care, quality membrane boots commonly stay waterproof for a large part of their service life; neglected boots can leak within a season. This guide explains the failure modes and the care routine that delays them.",
  criteria=["Construction: membrane booties (e.g. KEEN.DRY, Gore-Tex class) versus treated leather; membranes block liquid water while passing vapour, but seams are the weak point.",
   "Flex cycles: the toe flex area creases thousands of times a day; cracking and seam tape failure start there, especially when boots dry stiff between shifts.",
   "Wetting out: when the outer material saturates, breathability collapses and feet feel wet from sweat even if the membrane still holds.",
   "Contamination: concrete slurry, oils and solvents attack membranes and leather; rinse boots after concrete work.",
   "Drying: slow air drying preserves leather and adhesives; radiators and direct heat crack leather and delaminate soles.",
   "Fit and socks: a boot that is too tight compresses insulation and circulation; merino work socks manage the moisture that does get in."],
  picks=[
   dict(name="Membrane safety boots (KEEN Utility / Danner class)", best="Best for wet groundworks and winter sites",
    specs="Waterproof membrane bootie · composite or steel toe options · insulated versions available",
    body="For crews standing in wet excavations, on muddy formation or through winter rain, a membrane safety boot is the right tool, and the membrane will usually outlast the outsole tread if the boots are cleaned and dried properly. Expect the first leaks, when they come, at the toe flex or where the upper meets the sole — inspect those areas monthly. Rotating two pairs so each dries fully between shifts is the single most effective life extender, because constant damp accelerates every failure mode."),
   dict(name="Treated full-grain leather boots", best="Best for abrasion-heavy work with intermittent wet",
    specs="Full-grain leather · water-resistant treatment · resoleable on some models",
    body="Thick leather with regular conditioning sheds water well and survives abrasion that shreds fabric uppers, which is why traditional work boots remain popular for formwork and steel fixing. They are water-resistant rather than truly waterproof: prolonged standing water will eventually soak through. The advantage is maintainability — clean, condition and re-proof the leather and performance comes back, whereas a failed membrane cannot be repaired in the field."),
   dict(name="Soft-toe waterproof hikers (Merrell / KEEN Targhee class)", best="Best where no safety toe is required",
    specs="Waterproof membrane · cushioned midsole · lighter than safety boots",
    body="Where site rules allow soft toes — inspections, surveying, light outdoor work — waterproof hikers give all-day comfort and reliable rain protection. Their lighter uppers flex more and abrade faster than work boots, so membrane life is typically shorter under daily abuse. Keep them for the work they suit and they stay dry for seasons; use them as demolition boots and they will not.")],
  mistakes=["Drying boots on a radiator or with a heat gun, which cracks leather and breaks down adhesives and seam tape.",
   "Never cleaning concrete slurry off uppers; alkaline residue destroys leather and membrane coatings.",
   "Judging waterproofing by the first wet-feeling day without checking whether the outer has simply wetted out and needs re-proofing."],
  faqs=[("Why do my waterproof boots leak at the toes first?","The toe flex area bends with every step, so membrane creasing and seam stress concentrate there. Cleaning, conditioning and rotating pairs slows the damage."),
        ("Can waterproofing be restored?","Outer water repellency can be restored with cleaning and re-proofing treatments. A torn or delaminated internal membrane cannot be repaired; that is end of waterproof life."),
        ("How should work boots be dried?","Remove insoles, stuff loosely with newspaper, and air dry at room temperature away from direct heat. Rotate pairs if you work daily in wet conditions.")]),
 dict(slug="composite-toe-vs-steel-toe-boots", cat="Outdoor & Workwear", published="2026-12-20",
  title="Composite Toe vs Steel Toe Boots: Weight, Cold, Scanners and Standards",
  desc="ASTM F2413 impact and compression ratings are the same for both toe types. The real differences are weight, temperature conduction, metal detectors and bulk.",
  intro="Composite toe and steel toe boots must pass the same impact and compression tests under ASTM F2413 in the US (and EN ISO 20345 S-class requirements in Europe), so the choice is not about which protects more in the standard test. It is about weight on your feet for ten hours, cold conduction on winter steel, metal-detector gates, and how bulky the toe box feels. This guide separates the tested facts from the folklore, then links back to our waterproof work boot picks.",
  criteria=["Standard: ASTM F2413 I/75 C/75 means impact and compression tested to the same levels for steel, composite and alloy toes; look for the label inside the boot.",
   "Weight: composite toe caps are noticeably lighter than steel; over a long shift and many steps, crews feel the difference.",
   "Temperature: steel conducts cold and heat; composite insulates, which matters on winter steel decks and hot asphalt.",
   "Metal detectors and scanners: composite toes do not trigger walk-through detectors, a real advantage on secure sites and in airports.",
   "Bulk: composite caps need more material for the same rating, so toe boxes can feel roomier or clumsier depending on last design.",
   "Electrical hazard (EH) and static-dissipative (SD) ratings are separate labels; check them if your site requires them, whatever the toe material."],
  picks=[
   dict(name="Composite-toe safety boots (KEEN Utility class)", best="Best for long shifts, cold sites and scanner gates",
    specs="ASTM F2413 composite toe · lighter than steel · non-metallic · waterproof options",
    body="Composite is now the default recommendation for most site roles: lighter, warmer in winter, and invisible to metal detectors, with the same standardised impact rating as steel. Modern composite caps have closed the old bulk gap, and waterproof insulated versions suit groundworks and winter work. The honest caveats are price, usually a step above basic steel, and the fact that after a serious impact any safety toe — steel or composite — means the boot should be replaced, because hidden damage cannot be inspected away."),
   dict(name="Steel-toe safety boots (traditional class)", best="Best value and slimmest toe profile",
    specs="ASTM F2413 steel toe · proven design · lowest price class · conducts temperature",
    body="Steel remains the value benchmark and gives the slimmest toe box, which some wearers prefer for ladder work and tight spaces. It also has decades of field history. The downsides are weight, cold conduction in winter — steel toes on frosty rebar are genuinely miserable — and triggering security scanners. For short shifts, warm climates and tight budgets, steel is still a rational buy; just do not claim it protects better under the standard, because the test levels are identical."),
   dict(name="Alloy-toe (aluminium) boots", best="Middle ground on weight and profile",
    specs="ASTM F2413 alloy toe · lighter than steel · slimmer than most composite",
    body="Aluminium alloy toes split the difference: lighter than steel, slimmer than composite, still metallic for scanners and still a temperature conductor, though less punishing than steel. They are common in athletic-style safety shoes for warehouse and light industrial work. On heavy construction sites, check sole puncture protection and ankle support as carefully as toe material; the toe cap is only one part of the safety specification.")],
  mistakes=["Assuming steel toe means higher protection: under ASTM F2413 the I/75 C/75 test levels are the same for all toe materials.",
   "Keeping boots after a heavy impact because they look fine; internal cap damage is not visible and the boot should be replaced.",
   "Forgetting EH/SD labels when the site risk assessment requires them; toe material alone does not provide those ratings."],
  faqs=[("Are composite toes as safe as steel toes?","Under ASTM F2413 both must pass the same impact (I/75) and compression (C/75) tests. Differences are weight, temperature conduction, scanners and bulk, not the rated protection level."),
        ("Which toe is warmer in winter?","Composite, because it does not conduct cold like steel. Pair with insulation and merino socks for stationary winter work."),
        ("Do composite toes set off metal detectors?","No, composite toe caps are non-metallic, which is why they suit secure sites and frequent flyers. Other metal parts of the boot may still trigger sensitive gates.")]),
 dict(slug="what-nrr-rating-construction-hearing-protection", cat="Safety Gear", published="2026-12-20",
  title="What NRR Rating Do You Need for Construction Hearing Protection?",
  desc="OSHA limits, NRR derating and a simple selection method: match plugs or muffs to your actual noise level, then wear them for the whole exposure.",
  intro="NRR, the Noise Reduction Rating printed on earplugs and earmuffs, is a laboratory number, not a guarantee. OSHA's permissible exposure limit for construction is 90 dBA averaged over eight hours, with hearing conservation requirements from 85 dBA, and typical site plant — breakers, cut-off saws, compactors — runs well above that. The right question is not which product has the biggest NRR, but how much reduction your measured noise level needs, after realistic derating, and whether the protection stays on for the full exposure. This guide gives the method.",
  criteria=["Know the level: use a sound level meter or your site noise assessment; guessing from how loud it feels underestimates risk.",
   "Target: bring exposure at the ear below 85 dBA to stay out of hearing-conservation territory, and below 90 dBA at minimum.",
   "Derating: regulators assume real-world protection below lab NRR. A common OSHA method subtracts 7 dB then halves the remainder for A-weighted estimates; NIOSH derates by product type.",
   "Fit dominates: a correctly inserted foam plug (NRR 32-33 class) beats a poorly worn premium muff every time.",
   "Duration: removing protection for even a few loud minutes per hour destroys most of the benefit; intermittent noise needs protection that goes on fast.",
   "Compatibility: hard-hat-mounted muffs or plugs; standard muffs fight helmet straps and get left off."],
  picks=[
   dict(name="Foam earplugs (NRR 32-33 class)", best="Best maximum protection for continuous loud work",
    specs="NRR 32-33 · disposable · roll-down insertion · lowest cost per day",
    body="For breakers, sawing and other continuous high noise, correctly inserted foam plugs give the highest rated protection available and work with any helmet. Technique is everything: roll the plug thin, pull the ear up and back, insert deep and hold while it expands. Half-inserted plugs protect almost nothing, which is why training matters more than brand. Keep pairs everywhere — cabin, pocket, toolbox — because the best hearing protection is the one that is actually worn for the whole exposure."),
   dict(name="Cap-mounted earmuffs (NRR 25-28 class)", best="Best for intermittent plant noise with hard hats",
    specs="Helmet mount · flip-up parking · consistent fit without insertion skill",
    body="When noise comes and goes — deliveries, intermittent plant, short cutting tasks — muffs that live on the helmet get used, and used protection beats theoretical protection. The NRR is lower than foam plugs, so check the derated figure against your noise level for the loudest tasks. Seals must sit flat: safety glasses arms and hood edges breaking the seal quietly remove much of the rating, so test the combination you actually wear."),
   dict(name="Electronic level-dependent muffs", best="Best for supervisors, spotters and banksmen",
    specs="Amplifies speech · caps loud impulse noise · battery powered · communication options",
    body="Supervisors remove ordinary muffs to hear instructions, which is exactly when protection is lost. Level-dependent muffs pass speech and warning sounds while capping loud noise, removing the excuse. They cost more and need battery discipline, so issue them to roles that genuinely need communication rather than the whole crew. Check the passive NRR as well as the electronics: if batteries die, the muff should still protect as a conventional muff.")],
  mistakes=["Choosing by headline NRR without derating or knowing the actual noise level on your task.",
   "Wearing plugs half-inserted, or muffs over hood edges and glasses arms that break the seal.",
   "Removing protection to talk during loud work instead of stepping away or using level-dependent muffs."],
  faqs=[("What NRR do I need for 100 dBA work?","You need at least 15 dB of real reduction to reach 85 dBA at the ear. After derating, that points to high-NRR foam plugs correctly fitted, or dual protection for higher levels; confirm with your site noise assessment."),
        ("Are earmuffs or earplugs better?","Foam plugs rate higher (NRR 32-33) when inserted correctly; muffs are more consistent for intermittent noise and untrained users. Fit and wearing time decide real protection."),
        ("What is NRR derating?","An adjustment regulators apply because laboratory ratings overstate field protection. OSHA and NIOSH publish derating methods; use them when comparing products against a measured noise level.")]),
]

ARTICLES += [
 dict(slug="best-cordless-drill-driver-site-diy", related=['how-to-choose-cordless-impact-driver', 'how-to-choose-cordless-impact-wrench'], cat="Site Tools", published="2026-12-23",
  title="Best Cordless Drill Drivers for Site and DIY Work: 18V Platforms, Torque and Hammer Function Explained",
  desc="Compact 12V vs full-size 18V drill drivers compared: brushless motors, chuck size, torque, hammer drilling into masonry, and why the battery platform matters more than the badge.",
  intro="A cordless drill driver is the first power tool most site engineers, supervisors and serious DIYers buy, and the one they keep longest — because the batteries lock you into a platform. The drill itself is only half the purchase: every later saw, grinder, light and impact driver you add will share those batteries and that charger. This guide explains how to choose the platform and the drill class together, using manufacturer specifications and platform documentation checked in December 2026. We do not state prices; verify current models, kit contents and prices with the retailer before buying.",
  criteria=["Battery platform first: 18V-class systems (sold as 20V MAX in North America, 18V elsewhere — same nominal voltage class) cover drills, saws, grinders and lights. Compact 12V-class systems are lighter and enough for assembly and light fixing, but the tool range is narrower.",
   "Brushless motor: brushless drills run cooler, last longer and squeeze more work from each charge than brushed equivalents. On a tool you will use weekly for years, brushless is worth paying for.",
   "Chuck size: a 13 mm (1/2 in) metal chuck takes the full range of site bits and survives being knocked; 10 mm (3/8 in) chucks suit compact drills and smaller bits only.",
   "Torque and gears: two mechanical gears (low speed for driving large screws, high speed for drilling) matter more than a headline torque number. Compare torque in newton-metres within the same class, and treat inch-pound conversions carefully.",
   "Hammer function: a hammer-drill setting lets one tool drill plug holes in brick and block. It is not a substitute for an SDS rotary hammer in reinforced concrete — if you drill concrete weekly, budget for both.",
   "Kit contents: check whether the box includes batteries, charger and case, or is a bare tool. Two batteries beat one larger battery for site work, because one can charge while you work."],
  picks=[
   dict(name="Full-size 18V brushless hammer drill driver class (DeWalt 20V MAX, Milwaukee M18, Makita 18V LXT, Bosch Professional 18V)",
    best="Best all-round choice for site and serious DIY work",
    specs="18V-class platform · brushless motor · 13 mm metal chuck · two gears · hammer function · LED work light",
    body="This is the class to buy if the drill will earn its keep: driving fixings into timber and steel stud, drilling joists and plates, and putting plug holes into masonry with the hammer setting. All four major platforms offer near-equivalent drills, so choose on the wider system — which brand's saws, grinders, lights and batteries your crew or local merchants already stock — rather than chasing a small torque difference on paper. Weight with a mid-size battery is the honest trade-off: these drills are noticeably heavier overhead than compact models, so handle one in store if ceiling work is common."),
   dict(name="Compact 18V brushless drill driver class",
    best="Best for fit-out, MEP and overhead work",
    specs="18V-class battery · shorter head length · 13 mm or 10 mm chuck · brushless · lower weight",
    body="Compact 18V drills keep the same batteries as the full-size range while shrinking the head and body for work inside cabinets, ceiling voids and stud walls. You give up some torque and hammer performance, which rarely matters for screws, pilot holes and light drilling. For engineers and supervisors who drill fixings and fit hardware rather than framing all day, this is often the drill that actually gets carried — and a carried drill beats a stronger one left in the cabin."),
   dict(name="12V-class compact drill driver and driver kits",
    best="Best for assembly, maintenance and light DIY",
    specs="12V-class platform · very light · 10 mm chuck typical · often sold as drill + impact driver twin kits",
    body="Twelve-volt kits are excellent for furniture, flat-pack, electrical accessories, snagging and maintenance rounds, and the twin-kit format pairs the drill with a small impact driver for screws. Be honest about the ceiling: large spade bits, hole saws in thick timber and masonry hammer drilling are beyond this class. Buy 12V as a second, lighter system or for genuinely light work — not as your only drill if construction tasks are on the list."),
   dict(name="Budget brushed drill driver kits",
    best="Only for occasional household use",
    specs="Brushed motor · plastic chuck common · one battery typical · limited platform range",
    body="The cheapest kits drill holes in plasterboard and assemble furniture perfectly well. The costs show up later: brushes wear, a single battery stops work while it charges, and the platform usually has no path to the saws and grinders you will want next. If the drill will be used monthly or on site, the saving is false economy; if it will be used twice a year at home, it is a rational buy.")],
  mistakes=["Buying the drill and ignoring the platform: batteries and chargers are the long-term cost, and mixing brands means carrying two of everything.",
   "Expecting a hammer-drill setting to replace an SDS rotary hammer in reinforced concrete; it will be slow, hot and hard on bits.",
   "Comparing torque figures across brands without checking units and test methods — newton-metres, inch-pounds and 'unit watts out' are not interchangeable.",
   "Running masonry bits at full speed until they glow: hammer drilling needs steady pressure, correct speed and pauses to clear dust, or the carbide tip is ruined."],
  faqs=[("18V or 12V drill driver?","18V-class if this is your main drill for construction or renovation; 12V-class for assembly, maintenance and light DIY, or as a lighter second tool."),
        ("Do I need the hammer function?","If you ever drill plug holes in brick, block or mortar, yes — it saves carrying a second tool. For reinforced concrete, you still need an SDS rotary hammer."),
        ("Brushless or brushed?","Brushless for weekly use: longer runtime, less heat, no brushes to wear out. Brushed only makes sense at the lowest budget for occasional use."),
        ("One big battery or two smaller ones?","Two smaller batteries for site work: one in the tool, one on charge, and less weight in the hand. One large battery suits continuous heavy drilling.")]),
 dict(slug="best-hi-vis-vests-jackets-construction", cat="Safety Gear", published="2026-12-23",
  title="Best Hi-Vis Vests and Jackets for Construction: ANSI 107 and EN ISO 20471 Classes Explained",
  desc="Class 2 vs Class 3, Type R vs Type O, vest vs jacket: how hi-vis standards work, what your site or road rules require, and how to choose garments that stay compliant.",
  intro="Hi-vis clothing is PPE with a standard behind it, not just bright fabric. In North America the reference is ANSI/ISEA 107; in Europe and much of the world it is EN ISO 20471. Both grade garments by how much fluorescent background material and retroreflective tape they carry, and both are enforced by site rules, road-work regulations and client requirements. Wearing the wrong class can mean being turned away at the gate; wearing a faded, dirty vest can mean the garment no longer does its job even if the label was right. This guide explains the classes and garment choices, checked against the published standards in December 2026.",
  criteria=["Class is about visible area: higher classes require more fluorescent background material and more retroreflective tape. Class 3 is the highest-visibility tier and typically means sleeves or a full torso-plus-arms garment; Class 2 is the common site and road-work vest tier; Class 1 is for low-risk environments away from traffic.",
   "ANSI/ISEA 107 types: Type R is for roadway work, Type P for public-safety roles, Type O for off-road occupational use. Road rules usually specify Type R and a minimum class — check the requirement for your road authority and task, not just the site gate rule.",
   "EN ISO 20471 classes 1 to 3 follow the same area principle. A garment certified to one standard is not automatically certified to the other; the label should state the standard and class explicitly.",
   "Colour: fluorescent yellow-green and orange-red are the standard background colours. Choose the colour that contrasts with your environment and matches site or company rules; some rail and road regimes mandate a specific colour.",
   "Fit over layers: the vest or jacket must close fully over winter clothing without the tape bands being hidden, twisted or covered by harnesses, tool belts and backpacks. If a harness goes over the vest, check the combined visibility still meets the requirement.",
   "Condition and washing: fluorescence fades with UV and washing, and tape loses reflectivity when dirty or cracked. Follow the manufacturer's maximum wash cycles on the label and replace garments that are faded, torn or oil-stained."],
  picks=[
   dict(name="Class 2 hi-vis vest (ANSI 107 Type R / EN ISO 20471 Class 2)",
    best="Best default for general construction sites",
    specs="Fluorescent background + retroreflective tape bands · zip or hook-and-loop front · sizes to fit over layers",
    body="The standard site vest: enough background and tape area for plant, lifting operations and general construction traffic, light enough to wear all shift in summer. Buy the size that closes over your winter jacket, choose a zip front if you open and close it often, and keep a clean spare — a vest caked in concrete dust is visibly less bright and can fail a gate check. Pockets are useful for a phone and permit cards, but check loaded pockets do not pull the tape bands out of shape."),
   dict(name="Class 3 hi-vis jacket or long-sleeve garment",
    best="Best for road work, night work and high-speed traffic exposure",
    specs="Highest background/tape area · sleeves with tape bands · often waterproof and insulated versions available",
    body="Where workers are exposed to fast traffic, poor light or complex backgrounds, Class 3 is commonly required, and the sleeves are what push a garment into that tier. Waterproof Class 3 jackets solve two problems at once in winter, provided the shell is certified as a hi-vis garment and not merely a bright rain jacket. Confirm the label class with the garment fully closed and the hood position you will actually work in."),
   dict(name="Hi-vis trousers and bib overalls (as part of an ensemble)",
    best="Best for adding visibility below the waist",
    specs="Fluorescent panels + tape bands on legs · can combine with a vest to reach a higher ensemble class",
    body="Leg bands move as you walk, which helps drivers and plant operators pick out a person against a cluttered background. Some standards allow a vest-plus-trousers ensemble to reach a higher class than the vest alone, but only when the combination is certified or specified that way — do not assume two Class 2 items automatically equal Class 3. Check the label and your site rules before relying on an ensemble."),
   dict(name="Breakaway and mesh hi-vis vests",
    best="Best for hot climates and work near rotating equipment",
    specs="Mesh background for airflow · breakaway shoulders/sides on some models · class as labelled",
    body="Mesh vests are far more wearable in heat, and breakaway designs release if snagged — relevant around rotating plant and conveyors. The trade-offs are durability and dirt: mesh soils and tears faster, and not every mesh or breakaway vest carries the class your task requires. Read the certification label rather than assuming any bright vest qualifies.")],
  mistakes=["Assuming any bright vest is compliant: without a standards label stating class and type, it is just clothing.",
   "Wearing the vest open, under a harness or backpack, or several sizes too small over winter layers, so tape bands are hidden or broken up.",
   "Keeping a faded, oil-stained vest in service for years: fluorescence and tape performance degrade, and manufacturers state maximum wash cycles for a reason.",
   "Mixing standards carelessly: an EN ISO 20471 garment may not satisfy an ANSI 107 Type R requirement, and vice versa. Match the label to the rule that governs your work."],
  faqs=[("Class 2 or Class 3 hi-vis?","Class 2 covers most construction sites. Class 3 is for higher-risk exposure — fast traffic, night work, poor visibility — and is often mandated for road work. Your site rules and road authority decide; when in doubt, ask before buying."),
        ("Vest or jacket?","A vest over your own layers for flexibility and summer work; a certified hi-vis jacket when you need waterproofing, insulation and Class 3 sleeves in one garment."),
        ("How long does a hi-vis vest last?","Until fluorescence fades, tape cracks or dirt will not wash out — manufacturers print a maximum number of wash cycles on the label. Inspect it like any other PPE and replace it when it looks dull next to a new one."),
        ("Yellow or orange hi-vis?","Both are standard fluorescent colours. Follow site or sector rules first — some rail and road regimes mandate one colour — then choose whichever contrasts better with your background.")]),
]


# --- Batch 13 guides published 2026-12-24 (29 -> 42) ---
ARTICLES += [
 dict(slug="best-heated-jackets-construction-winter", cat="Outdoor & Workwear", published="2026-12-24",
  title="Best Heated Jackets for Construction Work: Battery Zones, Runtime and Layering",
  desc="Heated work jackets compared on heating zones, battery platform, runtime claims and shell durability, so you buy warmth that survives a winter shift on site.",
  intro="A heated jacket is a battery tool you wear. The heating elements only help if the shell survives site work, the battery matches a platform you already own, and the runtime claim is read at the heat setting you will actually use. This guide compares the main classes from manufacturer specifications checked in December 2026, and explains where heated clothing fits in a winter layering system rather than replacing it.",
  criteria=["Battery platform first: a jacket that runs on the same 12V or 18V packs as your drills is cheaper to feed than one with a proprietary battery and charger.",
   "Heating zones: chest and back zones warm the core; collar and pocket zones are comfort extras. More zones drain the battery faster at the same setting.",
   "Runtime is quoted at low heat. Expect a fraction of the headline hours on high, and plan a second battery for a full shift in real cold.",
   "Shell: a tough, water-resistant work shell with reinforced elbows outlasts a soft fashion shell around rebar, formwork and scaffolding.",
   "Fit over layers: heated jackets work best close to the body over a base layer, under a hi-vis vest or shell. Oversizing wastes heat into air gaps.",
   "Controls you can use with gloves, and a battery pocket that does not dig into your hip under a tool belt."],
  picks=[
   dict(name="12V heated work jacket class (tool-battery platform)",
    best="Best for crews already on a 12V tool platform",
    specs="Chest/back heating zones · 3 heat settings · USB charging port on many models · water-resistant shell",
    body="The practical default: compact batteries, decent core warmth and a shell cut for work rather than the street. Runtime on medium typically covers a morning; carry the spare pack in an inside pocket where body heat protects it from the cold. Check that the battery holder does not clash with your tool belt or harness waist strap before committing."),
   dict(name="Heated vest / gilet class",
    best="Best under hi-vis and harnesses",
    specs="Core zones only · no sleeves · layers under shells and vests · lighter than a full jacket",
    body="A heated vest keeps arms free for climbing, tying rebar and overhead work, and it disappears under a hi-vis jacket or fall-arrest harness without bunching at the shoulders. You give up arm warmth, so pair it with insulated sleeves or a fleece when wind is the main problem."),
   dict(name="Heated hoodie class",
    best="Best for milder cold and mixed indoor-outdoor days",
    specs="Fleece or softshell body · chest/back zones · casual fit · usually proprietary or USB battery",
    body="Comfortable for fit-out, deliveries and supervision rounds, but the soft shell abrades quickly on rough work and usually lacks the water resistance of a work jacket. Treat it as a mid-layer with a boost, not as outer PPE."),
   dict(name="USB power-bank heated jacket class",
    best="Best low-cost trial if you own no tool batteries",
    specs="5V USB power bank · multiple zones · runtime depends entirely on bank capacity",
    body="Cheap to try and the power bank is useful elsewhere, but 5V systems heat slower and weaker than 12V tool-battery jackets, and runtime claims often assume a large bank you may not own. Check the required output current; an underpowered bank means lukewarm panels.")],
  mistakes=["Believing headline runtime: it is measured on low. On high in wind, plan on swapping batteries at midday.",
   "Wearing it over a thick insulated jacket: the heat never reaches you. Heated layers go close to the body, insulation goes over them.",
   "Ignoring washing instructions: battery and controller must come out, and some jackets need a laundry bag and gentle cycle to protect the wiring.",
   "Expecting it to replace a layering system in deep cold or rain: it supplements base and mid layers, it is not a waterproof shell."],
  faqs=[("Heated jacket or heated vest for site work?","A vest if you wear a harness or hi-vis over it and need free arms; a jacket if you work exposed and stationary, such as banksman or gate duties."),
        ("How long does the battery really last?","Manufacturer figures are for the low setting in mild conditions. As a planning rule, expect roughly half to two-thirds of the headline time on medium in winter, and carry a spare."),
        ("Can I wash a heated jacket?","Yes, after removing battery and controller, following the care label exactly. Never tumble dry unless the label allows it."),
        ("Is a heated jacket safe with a fall harness?","Generally yes if the battery sits flat and straps are adjusted over it, but follow both manufacturers' instructions and never let the battery pack sit under a loaded strap edge.")]),
 dict(slug="best-spirit-levels-construction", related=["how-to-choose-cordless-plunge-saw"], cat="Measuring Tools", published="2026-12-24",
  title="Best Spirit Levels for Construction: Accuracy, Vial Quality and Lengths Explained",
  desc="Box levels, I-beam levels and torpedo levels compared on stated accuracy in mm/m, vial readability and frame stiffness for setting out and checking work.",
  intro="A spirit level is only as honest as its vials and the stiffness of its frame. Cheap levels read fine on the shelf and lie on a cold morning or after one drop. This guide explains stated accuracy, vial types and which lengths a site engineer actually needs, from manufacturer data checked in December 2026.",
  criteria=["Stated accuracy in mm per metre (or inches per foot): around 0.5 mm/m is professional box-level territory; 1 mm/m and worse is rough carpentry grade.",
   "Vial quality: solid acrylic block vials with fine graduations read faster and survive drops better than thin tube vials. Magnified and illuminated vials help in poor light.",
   "Frame: a stiff box section resists twisting; milled measuring faces sit flat on steel and formwork. Check the level on a known flat surface and flip it end-for-end to verify.",
   "Lengths: 600 mm for general work, 1200 mm for doors, frames and screeds, a torpedo level for tight steel and pipework. One 600 mm level does not cover every task.",
   "Magnets help on steel erection but collect filings; keep the measuring face clean or the reading is fiction.",
   "End caps and shock absorption matter because levels get knocked off scaffolds; replaceable vials extend service life."],
  picks=[
   dict(name="Professional box level class (600-1200 mm)",
    best="Best main level for setting out and checking",
    specs="Stated accuracy around 0.5 mm/m · block vials · milled faces · shock-absorbing end caps",
    body="This is the level to trust for formwork, blockwork, frames and steel. The box frame stays straight, block vials settle quickly, and the stated accuracy is tight enough for most building tolerances. Buy the 1200 mm if you check long screeds and door frames; the 600 mm is the daily carry."),
   dict(name="Magnetic I-beam level class",
    best="Best for steel erection and metalwork",
    specs="I-beam frame · magnetic edge · accuracy typically 0.5-1 mm/m · lighter than box levels",
    body="Magnets free a hand on columns and beams, and the I-beam is light for overhead work. It twists more easily than a box level and the magnetic face must be wiped clean of swarf before every reading, or you are measuring the filings, not the steel."),
   dict(name="Torpedo level class (200-250 mm)",
    best="Best for tight spaces, pipework and conduit",
    specs="Short body · 0/45/90 degree vials · often magnetic · fits in a tool belt",
    body="The level that lives in your pouch for brackets, small steel, pipe falls and checking sockets and boxes. Its short base averages over less surface, so it is a checking tool, not a setting-out reference for long runs."),
   dict(name="Digital level / inclinometer class",
    best="Best when you need angles and slopes in numbers",
    specs="Digital angle readout · hold and relative-zero · accuracy around 0.1-0.2 degrees on good units",
    body="Useful for ramps, drainage falls, roof pitch and recording readings. It still depends on a flat base and calibration, and batteries die in the cold, so keep a bubble level as the referee. Our digital angle finder guide covers this class in detail.")],
  mistakes=["Trusting a level that has been dropped without checking it: flip it end-for-end on a flat surface; the bubble must agree both ways.",
   "Reading the vial from an angle: parallax moves the bubble. Centre your eye over the vial.",
   "Using a short level to judge a long surface: local bumps dominate. Match level length to the element.",
   "Storing it loose in a truck bed: bent frames and cracked vials follow. A padded case is cheaper than rework."],
  faqs=[("What accuracy do I need?","Around 0.5 mm/m for building work and setting out; 1 mm/m is acceptable for rough carpentry and landscaping. For machine bases and precision steel, use a machinist level or optical instruments."),
        ("Box level or I-beam?","Box for stiffness and accuracy as your main level; I-beam magnetic for steel erection where hands-free holding matters."),
        ("How do I check my level is true?","Place it on a flat surface, note the bubble, rotate it 180 degrees in the same spot. If the bubble does not return to the same position, the vial is out."),
        ("Which lengths should I own?","A 600 mm box level, a torpedo level in the pouch, and a 1200 mm level if you check frames, screeds or long walls regularly.")]),
 dict(slug="best-hard-hats-construction-ansi-en397", cat="Safety Gear", published="2026-12-24",
  title="Best Hard Hats for Construction: ANSI Z89.1 Types, Classes and EN 397 Explained",
  desc="Type I vs Type II, Class G/E/C and EN 397 decoded, plus suspension, chin straps and replacement rules for helmets that actually protect you.",
  intro="A hard hat is certified PPE, not a cap with a logo. The standard on the label decides what impacts and electrical hazards it is rated for, and site rules increasingly demand chin straps and Type II side-impact protection. This guide explains ANSI/ISEA Z89.1 and EN 397 in plain language, checked against the published standards in December 2026.",
  criteria=["ANSI/ISEA Z89.1 Type I protects against top impacts; Type II adds lateral (side) impact protection, increasingly required for work at height and around plant.",
   "Electrical classes: Class G is general, tested to 2,200 volts; Class E is electrical, tested to 20,000 volts; Class C is conductive and offers no electrical protection. Ventilated helmets are usually Class C.",
   "EN 397 is the European industrial helmet standard; EN 12492 covers mountaineering-style helmets sometimes used for rope access. Match the label to the rule governing your site.",
   "Suspension: a 4- or 6-point harness with a ratchet adjuster that fits over winter liners without sitting too high. The shell must not touch your head; the suspension does the work.",
   "Chin strap: required on many sites now, and essential at height or in wind. A helmet that falls off protects nobody.",
   "Service life: manufacturers state replacement intervals and immediate replacement after any significant impact, cracking, or UV degradation. Check the date wheel inside the shell."],
  picks=[
   dict(name="Type II safety helmet with chin strap class",
    best="Best for work at height and modern site rules",
    specs="ANSI Z89.1 Type II lateral protection · chin strap · accessory slots · Class E or G versions",
    body="The direction site rules are moving: side-impact protection, a retained fit when you slip or look up, and slots for ear muffs, visors and headlamps. It is heavier and warmer than a basic cap-style hat, which is the trade for protection that stays on your head during the fall it is meant for."),
   dict(name="Type I cap-style hard hat class (Class E/G)",
    best="Best general construction default where Type II is not mandated",
    specs="ANSI Z89.1 Type I · Class E electrical or Class G general · ratchet suspension · brim or cap style",
    body="The standard site helmet for groundworks, frames and fit-out. Choose Class E if there is any electrical exposure in your risk assessment, a full brim for sun and rain, and a suspension you can adjust with gloves on. Add the chin strap if your site requires it rather than arguing at the gate."),
   dict(name="Ventilated helmet class (Class C)",
    best="Best for hot climates with no electrical hazard",
    specs="Vent slots for airflow · Class C conductive, no electrical rating · lighter feel in heat",
    body="Ventilation makes helmets wearable in summer, which is itself a safety feature. The hard limit is electrical: Class C offers no insulation, so it is the wrong choice anywhere near live conductors. Confirm your site accepts ventilated helmets before buying."),
   dict(name="EN 397 industrial helmet class",
    best="Best where European rules govern the site",
    specs="EN 397 certified · optional lateral deformation and molten metal tests on some models · chin strap options",
    body="Outside North America, EN 397 is the label inspectors look for. Options such as very-low-temperature performance matter for winter work. As with ANSI helmets, the certification label, manufacture date and manufacturer instructions decide compliance, not the colour or brand.")],
  mistakes=["Wearing it backwards or with the suspension slack: the helmet must sit level, snug, with the brim forward unless the manufacturer certifies reverse wear.",
   "Stickers, paint and solvents that attack the shell, and drilling holes for accessories: all can void certification. Use manufacturer accessories only.",
   "Keeping a helmet after a dropped tool hit it, or for a decade in a sunny cab: impact and UV damage are not always visible. Follow the replacement interval.",
   "Choosing ventilated Class C where electrical work happens, or a fashion bump cap where a certified helmet is required. Bump caps are not hard hats."],
  faqs=[("Type I or Type II hard hat?","Type II if you work at height, around moving plant, or your site mandates side-impact protection. Type I remains acceptable on many ground-level sites; the site rule decides."),
        ("What do Class G, E and C mean?","Electrical insulation tested to 2,200 V (G), 20,000 V (E), or none (C, conductive, usually ventilated). Match the class to your electrical risk assessment."),
        ("How often should a hard hat be replaced?","After any significant impact immediately, and otherwise at the manufacturer stated interval, commonly around five years from manufacture for the shell, sooner for suspensions. Check the date marking inside."),
        ("Do I need a chin strap?","If you work at height, in wind, or your site rules require one, yes. A helmet that comes off in a fall or gust gives no protection.")]),
 dict(slug="best-tripod-work-lights-site", cat="Site Tools", published="2026-12-24",
  title="Best Tripod Work Lights for Construction Sites: Lumens, Runtime and IP Ratings",
  desc="Cordless tripod lights and site floodlights compared on real output, runtime at full power, tripod stability and sealing for night and winter work.",
  intro="Site lighting fails in predictable ways: headline lumens that last twenty minutes, tripods that blow over, and batteries that die before the pour finishes. This guide compares cordless tripod lights and mains floodlights on the figures that matter, from manufacturer data checked in December 2026.",
  criteria=["Lumens at the setting you will run, with runtime at that setting. Many lights quote maximum lumens and maximum runtime from opposite ends of the dial.",
   "Light quality: a wide, even flood with low glare beats a narrow hotspot. Colour temperature around 4000-5000K keeps markings and wire colours readable.",
   "Tripod: height to get light over the work and out of eyes, legs that spread wide and lock, and a head that tilts and rotates without tools.",
   "Power: hybrid cordless/mains models run all night on a cable and still work where there is no supply. Battery platform compatibility saves buying new packs.",
   "IP rating for rain and dust; IP54 minimum outdoors, IP65 better around concrete and washdowns.",
   "Stability and transport: a light that folds flat and survives being knocked is worth more than extra lumens. Check weight with battery fitted."],
  picks=[
   dict(name="Cordless tripod light class (tool-battery platform)",
    best="Best for most site tasks and winter evenings",
    specs="Telescopic tripod to roughly head height and above · multi-level output · hybrid mains option on many models",
    body="The modern site default: set it up in a minute, aim the head, and work in even light without trailing cables across walkways. Runtime on medium with a large pack covers a winter afternoon; on maximum, plan battery swaps. If your crew already runs one battery platform, buy into that platform."),
   dict(name="Mains LED floodlight on tripod class",
    best="Best for fixed work areas with power available",
    specs="Continuous output · no runtime limit · cable management required · often higher sustained lumens per cost",
    body="For a fixed cutting station, rebar yard or long night pour with a generator or mains supply, a cable-fed floodlight never fades. The costs are trip hazards and setup time: route cables overhead or under ramps, and use RCD/GFCI protection outdoors."),
   dict(name="Compact area light / lantern class",
    best="Best for cabins, shafts and close work",
    specs="Small footprint · magnetic or hook mounting · lower output · long runtime on low",
    body="Not a tripod replacement for open areas, but ideal inside formwork, plant rooms and inspection work where a tripod will not fit. A magnetic base and a hook turn it into hands-free task light."),
   dict(name="Tower light class (generator or high-mast)",
    best="Best for large outdoor areas and road work",
    specs="High mast · very wide coverage · hire equipment on most sites · glare and light-spill control matters",
    body="When the work area is a car park, road section or large slab, tower lights are hired plant, not a purchase. Specify coverage, glare control for drivers and neighbours, and fuel or battery runtime for the full shift including setup.")],
  mistakes=["Quoting maximum lumens with maximum runtime as if they happen together: they never do. Check the runtime table per setting.",
   "Placing the light at eye level facing the crew: raise it, angle it down, and light the work, not the workers.",
   "A tall tripod on soft or sloping ground without spreading and locking the legs: the first gust or cable tug puts it in the pour.",
   "Running mains cables across wet walkways without protection: use RCD/GFCI, cable ramps and overhead routes."],
  faqs=[("How many lumens do I need?","For a single work area such as a bay or cutting station, a few thousand lumens of even flood is the useful class. Judge by coverage and glare, not the biggest number on the box."),
        ("Cordless or mains?","Cordless for mobility and short tasks; mains or hybrid for fixed areas and all-night work. Hybrid models remove the choice."),
        ("What IP rating for outdoor site lights?","IP54 as a minimum for rain and dust; IP65 if the light lives around concrete, cutting slurry or washdowns."),
        ("Why does my light dim before the battery is empty?","Many lights step down output to manage heat and protect the battery. The sustained output, not the first-minute peak, is the honest figure.")]),
 dict(slug="best-ice-cleats-work-boots-winter", cat="Outdoor & Workwear", published="2026-12-24",
  title="Best Ice Cleats and Traction Devices for Work Boots: Chains, Spikes and Site Rules",
  desc="Chain, coil and spike traction devices compared for icy yards, roofs and winter sites, including where cleats must come off indoors and on finished floors.",
  intro="Winter slips happen on the walk from the cabin to the workface: icy yards, frozen scaffold boards, compacted snow on ramps. Traction devices that fit over work boots fix that walk, but the wrong type damages floors, catches on rebar, or is banned by site rules. This guide compares the classes from manufacturer guidance checked in December 2026.",
  criteria=["Traction type: chains grip ice and packed snow and survive gravel; coils suit running and light ice; aggressive spikes bite hard ice but damage floors and can skate on smooth concrete or steel.",
   "Fit over safety boots: the harness must stretch over a wide toe cap and thick sole without rolling off at the heel. Size by boot size, then test with your actual boots.",
   "Steel versus stainless or carbide elements: stainless resists corrosion from salt; carbide spikes last longest on mixed surfaces.",
   "Where you must remove them: finished floors, tiles, vehicle pedals, ladders and some scaffold systems. A device you can pull off with gloves in seconds gets used properly.",
   "Site rules: some employers mandate specific traction for winter or forbid spikes on certain surfaces. The risk assessment decides, not preference.",
   "Carry and storage: a pouch on the belt or in the cabin door, so they are on your feet before the icy yard, not after it."],
  picks=[
   dict(name="Chain traction device class",
    best="Best all-round for icy yards and mixed winter ground",
    specs="Steel chain links underfoot · elastomer harness · grips ice, packed snow and gravel",
    body="Chains are the workhorse choice: they bite on ice, tolerate patches of gravel and concrete between icy stretches, and do not concentrate load on a few spikes. They are heavier and can mark delicate floors, so take them off indoors. Check chain links for wear and cracked harness rubber each week in season."),
   dict(name="Spike / crampon-style device class",
    best="Best for hard ice, frozen slopes and roof work where permitted",
    specs="Multiple steel or carbide spikes · stronger bite on glare ice · floor damage risk",
    body="When the surface is polished ice or a frozen slope, spikes out-grip chains. The trade-offs are real: they damage finished floors and timber, can skate on smooth steel plate, and some sites restrict them. Use them where the risk assessment calls for maximum bite, and remove them at the door."),
   dict(name="Coil traction device class",
    best="Best for light ice and fast walking between buildings",
    specs="Steel coils over elastomer · light and quiet · less bite on hard ice than chains or spikes",
    body="Coils add confidence on frosty pavements and light ice and are comfortable for longer walks. On thick, hard ice or steep frozen ramps they are out of their depth; step up to chains or spikes for site yards in a freeze."),
   dict(name="Studded overshoe / safety overshoe class",
    best="Best where visitors and mixed footwear need one solution",
    specs="Full overshoe with studded sole · fits over many shoe types · bulky to store",
    body="Overshoes suit gatehouses and visitor routes because they fit over whatever footwear arrives. For your own daily boots, a fitted chain or spike device is lighter and stays put better during physical work.")],
  mistakes=["Wearing spikes indoors or on finished floors: damage, and a slip risk on smooth tile. Remove at the threshold, every time.",
   "Driving with cleats on: pedals and floor mats catch. Take them off before getting in the cab.",
   "Climbing ladders without checking the rules: some ladder and scaffold systems forbid or require specific traction. Follow the site instruction.",
   "Leaving them in the truck: traction only works on your feet. Store them where the icy walk starts."],
  faqs=[("Chains or spikes for a construction yard?","Chains for mixed ice, snow and gravel; spikes for hard glare ice and frozen slopes where the site permits them."),
        ("Will they fit over safety boots?","Most brands size by shoe size with stretch harnesses, but wide toe caps need the larger size. Test the fit on your actual boots before the first freeze."),
        ("Can I wear ice cleats on scaffolding?","Only if your site risk assessment and scaffold rules allow that type. Some systems forbid spikes on boards and ladders; ask, do not assume."),
        ("How long do traction devices last?","Chains and harnesses wear with gravel and salt exposure. Inspect weekly in season, rinse salt off, and replace cracked rubber or worn links before they fail on ice.")]),
]

ARTICLES += [
 dict(slug="best-wall-scanners-stud-finders-construction", related=['how-to-choose-cordless-sds-plus-rotary-hammer'], cat="Measuring Tools", published="2026-12-24",
  title="Best Wall Scanners and Stud Finders for Construction: Live Wire, Metal and Depth",
  desc="Wall scanners compared on detection modes, live-wire warning, metal and wood depth, and the concrete limits manufacturers state in the small print.",
  intro="Drilling into a live cable or a water pipe turns a ten-minute job into an incident report. Wall scanners reduce that risk, but their headline depths assume ideal walls, and reinforced concrete defeats most of them. This guide explains detection modes and honest limits from manufacturer data checked in December 2026.",
  criteria=["Detection modes: stud/wood, metal (ferrous and non-ferrous separately on good units), and live AC wire warning. A scanner without live-wire detection is only half a safety tool.",
   "Stated depth by material: wood, steel, copper and live cable depths differ. Read the depth for your wall build-up, not the largest number on the box.",
   "Wall types: plasterboard and masonry are the home ground. Reinforced concrete, foil-backed insulation, metal lath and wet walls degrade or defeat radar and capacitance sensing.",
   "Display and marking: a clear centre indication, depth readout and a marking hole or notch beat a row of blinking lights when you are on a ladder.",
   "Calibration: units that calibrate on the wall you are scanning, and warn when the surface is unsuitable, prevent false confidence.",
   "Always treat a clear scan as risk reduction, not proof: isolate circuits, check drawings, and drill pilot holes with care near services."],
  picks=[
   dict(name="Multi-mode wall scanner class (wood/metal/live wire)",
    best="Best general choice for fit-out and renovation",
    specs="Stud, metal and AC live-wire modes · depth readout on better models · auto-calibration",
    body="The right default for partitions, ceilings and masonry where services hide. Work slowly, scan in both directions, mark edges and centre, and re-scan after moving. Live-wire mode warns near energised cables, but shielded, DC or deeply buried cables may not register, so isolation still comes first."),
   dict(name="Radar wall scanner class",
    best="Best for deeper services in masonry and some concrete",
    specs="Radar sensing · object depth and material indication · higher cost · training needed",
    body="Radar units see deeper and classify objects better than capacitance stud finders, including some rebar and pipe detection in concrete. They still struggle with dense reinforcement and wet concrete, and the display takes practice to interpret. For occasional partition work, a multi-mode scanner is better value."),
   dict(name="Basic stud finder class",
    best="Best for plasterboard studs only",
    specs="Capacitance edge/centre finding · no live-wire mode on basic models · low cost",
    body="Fine for hanging on timber or metal stud partitions when you already know services are elsewhere. It is not a safety device: no live-wire warning, shallow depth, and false readings on foil-backed boards. Do not use it as your only check before drilling masonry."),
   dict(name="Metal-only detector / rebar locator class",
    best="Best for cover checks and locating reinforcement before coring",
    specs="Ferrous/non-ferrous discrimination on pro units · cover depth estimation · concrete-focused",
    body="For coring and fixing into concrete, a rebar locator estimates bar position and cover so you can avoid cutting reinforcement. Dense mats, overlapping bars and small diameters limit accuracy; for structural coring, follow the engineer instruction and consider radar scanning by a specialist.")],
  mistakes=["Scanning once, fast, in one direction: slow passes both ways, and mark what repeats. Single-pass beeps are noise.",
   "Trusting a scanner on reinforced concrete or foil-backed insulation: the manufacturer limits exist because physics wins.",
   "Skipping isolation because the scanner showed nothing: live-wire detection has blind spots. Isolate, prove dead, then drill.",
   "Forgetting pipes: plastic water pipes with no metal tracer are invisible to most scanners. Drawings and common sense still apply."],
  faqs=[("Can a wall scanner find wires in concrete?","Live-wire detection works best in plasterboard and masonry. In reinforced concrete, rebar masks signals and most consumer scanners are unreliable; specialist radar scanning is the honest route."),
        ("Stud finder or wall scanner?","A stud finder locates framing. A wall scanner adds metal and live-wire modes with depth information. For renovation drilling, buy the scanner."),
        ("How deep do scanners really see?","Manufacturer depths assume dry, homogeneous walls. Real depth drops with moisture, foil, metal lath and dense materials. Test on a known service first."),
        ("Do scanners find plastic pipes?","Generally no, unless the pipe carries water detectable by radar units or has a tracer wire. Assume plastic services are invisible and plan fixings accordingly.")]),
 dict(slug="best-rolling-tool-boxes-site", cat="Site Tools", published="2026-12-24",
  title="Best Rolling Tool Boxes and Modular Storage for Site Work: Wheels, Seals and Stacks",
  desc="Rolling modular tool boxes compared on wheel size, weather sealing, stack locking and handle design for moving a full kit across rough site ground.",
  intro="A rolling tool box earns its keep between the truck and the workface: mud, gravel, thresholds and stairs decide whether wheels help or hinder. Modular stacks promise one trip with everything, but only if the latches, seals and handle survive daily abuse. This guide compares the classes from manufacturer specifications checked in December 2026.",
  criteria=["Wheel size and type: large wheels roll over gravel and cable ramps; small castors stop at every threshold. All-terrain wheels matter more than box volume on rough ground.",
   "Weather sealing: an IP65-rated gasket keeps rain and concrete dust out of power tools and instruments. Check whether the rating applies to every box in the stack or only the base.",
   "Stack locking: positive latches that cannot shake open on stairs, and boxes that separate with gloves on. A stack that needs two hands and a prayer at each level slows every task.",
   "Handle: a telescopic handle long enough to pull without heel strikes, that locks solidly and does not flex under a full load.",
   "Load ratings per box and for the rolling base, stated by the manufacturer. Overloaded stacks crack hinges and pull handles out.",
   "Organisation: removable trays, dividers and clear lids for fixings; a deep base box for power tools with batteries stored per transport rules."],
  picks=[
   dict(name="Modular rolling stack class (interlocking boxes on wheeled base)",
    best="Best for a full kit moved daily",
    specs="Wheeled base + stacking boxes · gasket seals on many ranges · one-trip transport",
    body="The system most site engineers end up with: power tools low, hand tools and fixings above, measuring kit protected in a sealed box. It works when wheels are large, latches are positive and you resist filling every box to the brim. Test the stack on stairs and gravel before committing a whole kit to one ecosystem."),
   dict(name="Single large rolling chest class",
    best="Best for bulky tools and fewer, heavier items",
    specs="One deep chest · large wheels · simple lid and latches · fewer small parts",
    body="A single chest swallows circular saws, long levels and PPE without stacking gymnastics, and there is less to break. Small items vanish into the depths, so add trays or pouches. Check the loaded weight you can lift into a vehicle alone; wheels do not help at the tailgate."),
   dict(name="Rolling tool backpack class",
    best="Best for stairs, ladders and long walks with a moderate kit",
    specs="Backpack straps + telescopic handle and wheels · padded laptop/instrument pockets on some models",
    body="For survey, inspection and snagging work across floors, a rolling backpack carries instruments protected and still climbs stairs on your back. Capacity is the limit: it suits measuring and hand-tool kits, not a full power-tool loadout."),
   dict(name="Site storage chest / job box class",
    best="Best for secure storage left on site",
    specs="Steel chest · padlock points · forklift or castor options · weather-resistant lid",
    body="A job box is site furniture, not luggage: it secures tools overnight and organises a work area. Specify lock quality, lid stays that cannot slam, and a location that does not block escape routes. It complements, rather than replaces, your rolling kit.")],
  mistakes=["Buying on volume alone: a huge stack you cannot lift into the vehicle or pull up stairs gets left behind, then tools travel loose.",
   "Small hard wheels on gravel and mud: they plough, not roll. Wheel diameter is a specification, not a detail.",
   "Assuming every box in a stack is sealed: often only some carry the IP rating. Instruments go in the sealed one.",
   "Overloading the top boxes: heavy items low, or the stack becomes top-heavy on ramps and thresholds."],
  faqs=[("Modular stack or single chest?","A stack if you carry many small tools and fixings daily; a single chest for bulky tools and simplicity. Many engineers run a stack plus a pouch for the day task."),
        ("What wheel size for site ground?","Larger is better on gravel, mud and cable ramps. If the route includes rough ground daily, prioritise all-terrain wheels over extra box volume."),
        ("Are rolling boxes waterproof?","Only models with a stated IP rating and gasket seal, and only with latches fully closed. Splash-resistant is not waterproof; check the rating per box."),
        ("How do I stop tools rattling and breaking?","Trays, dividers, foam or pouches per tool class, batteries separated, and measuring instruments in a padded sealed box. Organisation is protection.")]),
 dict(slug="best-moisture-meters-construction", cat="Measuring Tools", published="2026-12-24",
  title="Best Moisture Meters for Construction: Pin vs Pinless, Wood and Concrete Limits",
  desc="Pin, pinless and thermo-hygrometer moisture tools compared for timber, screeds and walls, including why concrete readings need the right method.",
  intro="Moisture readings decide whether floors go down, timber gets enclosed, and damp investigations point the right way. They also mislead when a wood-calibrated pin meter is pressed into concrete and the number is treated as truth. This guide explains pin versus pinless sensing and honest limits, from manufacturer guidance checked in December 2026.",
  criteria=["Pin meters measure electrical resistance between two pins: accurate in wood with species and temperature correction, and they leave holes. Pinless meters scan a volume without damage but average everything in the field, including metal behind the surface.",
   "Wood moisture is quoted as percent moisture content; fibre saturation and decay risk thresholds are well documented. Correct for species and temperature or accept wider error.",
   "Concrete and screed: surface meters give comparative readings, not the internal relative humidity that flooring standards often require. In-situ RH probes or calcium chloride tests are different methods with their own standards.",
   "Depth: pinless scan depth and pin length decide what layer you are measuring. A dry surface over a wet core reads dry.",
   "Reference scales for building materials are relative unless the manufacturer calibrated for that material. Compare wet versus known-dry areas of the same material.",
   "Calibration checks: built-in test blocks or calibration caps, and fresh batteries, before readings that affect programme or payment."],
  picks=[
   dict(name="Pin moisture meter class (wood-focused)",
    best="Best for timber framing, joinery and firewood-style checks",
    specs="Twin pins · species correction on better models · percent moisture content readout",
    body="The reference tool for wood: push the pins with the grain, correct for species and temperature, and the reading is meaningful. It damages finished surfaces and reads only between the pin tips, so it will not map a damp wall. Keep spare pins; bent pins read nonsense."),
   dict(name="Pinless scanner class",
    best="Best for walls, floors and damage-free surveys",
    specs="Electromagnetic scan · no holes · relative or material scales · metal interference warning on some models",
    body="Ideal for scanning plaster, screed surfaces and timber floors to find the wettest area before targeted pin or probe tests. Metal lath, foil, rebar and pipes inflate readings, and the scanned volume averages layers. Use it to map and compare, then confirm critical spots with the method the specification requires."),
   dict(name="Pin + pinless combination meter class",
    best="Best single instrument for general site and survey work",
    specs="Both sensing modes · material scales · hold and max functions on many models",
    body="One body that scans first and pins second covers most site questions: Is this stud dry enough to close up? Where is this wall wettest? The limits of each mode still apply, and concrete numbers remain comparative unless the manufacturer states otherwise."),
   dict(name="In-situ RH probe system class",
    best="Best where flooring or coating specifications demand internal RH",
    specs="Drilled hole + sealed probe · equilibrium relative humidity · standardised methods exist (e.g. ASTM F2170)",
    body="When a floor covering warranty depends on slab moisture, surface meters do not settle it. In-situ probes measure internal relative humidity at depth after equilibration, following the standard the specification cites. This is a method, not a gadget: hole depth, sealing and waiting time decide validity.")],
  mistakes=["Quoting a pin meter number in concrete as percent moisture: the calibration is for wood. In concrete it is at best a comparison.",
   "Scanning over metal and believing the spike: lath, foil insulation, pipes and rebar all read as moisture to pinless sensors.",
   "Measuring only the surface of a drying screed and laying flooring: internal moisture migrates up later. Use the specified test method.",
   "Ignoring species and temperature correction in wood, then arguing about two percent that is really calibration error."],
  faqs=[("Pin or pinless moisture meter?","Pin for accurate wood readings where holes are acceptable; pinless for damage-free scanning and mapping. Combination meters do both jobs adequately."),
        ("Can I test concrete with a moisture meter?","Surface meters compare wetter and drier areas. For flooring decisions, use the specified method, often in-situ RH probes to a standard such as ASTM F2170."),
        ("What wood moisture is safe to enclose?","It depends on the element and specification; framing is commonly required to be below about 19 percent, and joinery lower. Follow the project specification, not a rule of thumb."),
        ("Why do readings jump near corners and metal?","Pinless fields interact with denser material and metal. Move away from edges and fixings, and confirm with pins or a probe where it matters.")]),
 dict(slug="best-first-aid-kits-construction-site", cat="Safety Gear", published="2026-12-24",
  title="Best First Aid Kits for Construction Sites: ANSI Z308.1 Classes and Contents",
  desc="ANSI/ISEA Z308.1 Class A vs Class B kits, vehicle and personal kits compared, plus inspection, restocking and placement rules that keep a kit useful.",
  intro="A first aid kit that is empty, expired or locked in a cabin nobody can find is decoration. Standards define minimum contents by workplace risk, but placement, inspection and trained first aiders decide whether it helps. This guide explains ANSI/ISEA Z308.1 classes and practical kit choices, checked in December 2026.",
  criteria=["ANSI/ISEA Z308.1 Class A kits suit lower-risk workplaces; Class B kits carry broader supplies for higher-risk environments such as construction. Your risk assessment and local rules decide the class and quantity.",
   "Contents must match your hazards: bleeding control, eye wash provision where dust and chemicals are used, burns, and splinting where falls are possible. A generic office kit is not a site kit.",
   "Placement: signed, accessible, known to every worker, and not behind a locked door. Vehicle kits for remote work, and kits at each work area on large sites.",
   "Inspection and restocking: a named owner, a check schedule, expiry dates on sterile items, and immediate replacement after use. Log checks like other safety equipment.",
   "People: kits do not replace trained first aiders, emergency plans, or knowing the site address and access point for an ambulance.",
   "Personal items: medication is personal; workplace kits should not stock loose medicines unless local rules and medical direction allow it."],
  picks=[
   dict(name="ANSI Class B workplace kit class (cabinet or large case)",
    best="Best main kit for construction sites",
    specs="Broader Z308.1 Class B contents · wall cabinet or carry case · refillable",
    body="The site default: enough dressings, bandages, gloves, eye pads and bleeding-control supplies for the injuries construction actually produces. Mount it signed and accessible, assign inspection ownership, and size the number of kits to crew size and site spread rather than buying one token box."),
   dict(name="Vehicle first aid kit class",
    best="Best for crews, inspectors and remote work",
    specs="Compact case · core dressings and gloves · secures in the vehicle · heat-resistant storage matters",
    body="For travelling engineers and small crews, the vehicle kit is the one that is actually there. Keep it in the cab, not buried under tools, check expiry dates after summer heat, and add a hi-vis vest, torch and emergency blanket as part of the vehicle safety set."),
   dict(name="Personal / pouch kit class",
    best="Best supplement carried by first aiders and lone workers",
    specs="Belt pouch · gloves, dressings, shears, CPR mask on many kits · immediate-use items only",
    body="A pouch kit puts gloves and a dressing on the casualty in the first minute while the main kit is fetched. It supplements the workplace kit; it does not replace Class A or B provision. Lone workers should also carry a charged phone and a check-in routine."),
   dict(name="Bleeding-control / trauma kit class",
    best="Best where risk assessment identifies severe bleeding hazards",
    specs="Tourniquet, haemostatic and pressure dressings · training required · placed with main kit or AED point",
    body="Chainsaws, cutting, demolition and steel work justify bleeding-control provision beyond a standard kit, but only with training: an untrained tourniquet is a liability. Place it signed with the main kit, brief the crew, and include it in inspections.")],
  mistakes=["Buying the kit and never inspecting it: expired sterile dressings, missing gloves and empty eye wash are the usual findings.",
   "One kit for a large or multi-level site: distance kills usefulness. Map kits to work areas and muster points.",
   "Locking the kit away against theft until nobody can reach it in an emergency: secure the cabin, not the kit from the crew.",
   "Treating the kit as compliance by itself: first aiders, emergency plan, site address board and ambulance access complete the system."],
  faqs=[("Class A or Class B first aid kit?","Class B for construction and higher-risk work; Class A for lower-risk workplaces. Local regulations and your risk assessment set the minimum, and larger crews need more than one kit."),
        ("Where should site first aid kits be placed?","Signed, accessible points known to all workers: site entrance or cabin, each main work area, and in crew vehicles. Never behind a locked door during working hours."),
        ("How often should kits be checked?","On a scheduled inspection by a named owner, after every use, and before expiry dates pass. Record the check."),
        ("Should a kit contain painkillers?","Workplace kits generally should not stock loose medication unless local rules and medical direction permit it. Workers carry their own personal medication.")]),
 dict(slug="best-measuring-wheels-survey", cat="Measuring Tools", published="2026-12-24",
  title="Best Measuring Wheels for Construction and Survey: Wheel Size, Accuracy and Counters",
  desc="Measuring wheels compared on wheel diameter, counter type and terrain limits for quantities, road lengths and site checks where a tape is too slow.",
  intro="A measuring wheel turns a long walk into a length: road sections, fence lines, slab perimeters and quantity checks that would take an hour with a tape. Accuracy depends on wheel diameter, surface and technique, and manufacturers state it plainly if you read past the headline. This guide compares the classes from manufacturer data checked in December 2026.",
  criteria=["Wheel diameter: large wheels roll over rough ground, grass and gravel with less slip and bounce; small wheels suit smooth floors and tight indoor routes.",
   "Stated accuracy: professional wheels quote around 0.5 percent or better on suitable surfaces. Slip, soft ground and wandering lines eat accuracy faster than the counter does.",
   "Counter: mechanical counters need no battery and survive rain; digital counters add memory, unit switching and backlight, and die in the cold without spares.",
   "Handle: telescopic or folding handles that lock without play; a wobbling handle makes straight lines hard to hold.",
   "Kickstand and brake: small features that stop the wheel rolling while you write numbers down.",
   "Technique matters: walk the line you mean, keep the wheel vertical, start and finish on the mark, and repeat critical lengths in the opposite direction."],
  picks=[
   dict(name="Large-wheel professional measuring wheel class",
    best="Best for roads, earthworks and rough site ground",
    specs="Large diameter wheel · mechanical or digital counter · folding handle · kickstand on many models",
    body="The survey and highways default: the big wheel rides over stones, joints and grass instead of stopping at each one, and the counter stays readable. It is bulky in a vehicle, so check folded length. For payment quantities, verify against a taped baseline and record the check."),
   dict(name="Mid-size measuring wheel class",
    best="Best general site and landscaping use",
    specs="Medium wheel · balanced weight and storage · accuracy around 0.5 percent class",
    body="The compromise most engineers carry: good on pavements, slabs and compacted ground, manageable in a truck cab. On soft mud or long grass it slips and under-reads; choose the large wheel if that is your daily surface."),
   dict(name="Small-wheel indoor measuring wheel class",
    best="Best for warehouses, floors and fit-out routes",
    specs="Small wheel · compact folding body · smooth-surface accuracy · quiet running",
    body="Indoors, a small wheel tracks tight routes around racking and through doorways and stores in a drawer. Outdoors on rough ground it bounces and slips, so do not judge it by a gravel car park."),
   dict(name="Digital measuring wheel class",
    best="Best when you record many lengths and switch units",
    specs="Digital counter with memory · metric/imperial switching · backlight on some models · battery dependent",
    body="Memory and unit switching speed up quantity take-offs and reduce transcription errors. Carry spare batteries in winter, and confirm the wheel still reads correctly after any knock: compare against a known taped distance.")],
  mistakes=["Measuring payment quantities without a baseline check: roll a taped 30 m line first and note any error.",
   "Wandering off the line: every detour adds length. Sight along the route and walk it deliberately.",
   "Using a small indoor wheel on mud and grass, then blaming the counter for slip error.",
   "Starting with the counter not zeroed, or the wheel already past the start mark: small habits, systematic errors."],
  faqs=[("How accurate is a measuring wheel?","Professional models state around 0.5 percent or better on suitable surfaces. Technique, slip and ground conditions usually dominate the error."),
        ("Large or small wheel?","Large for rough outdoor ground and long distances; small for smooth indoor floors and tight routes; mid-size for general site work."),
        ("Mechanical or digital counter?","Mechanical for reliability in rain and cold; digital for memory and unit switching on quantity work. Either needs a baseline check."),
        ("Can I measure areas with a wheel?","You measure lengths and calculate area from geometry. For irregular areas, use GNSS, total station or scaled drawings instead.")]),
 dict(slug="best-utility-knives-construction", related=['how-to-choose-cordless-angle-grinder', 'how-to-choose-cordless-oscillating-multi-tool'], cat="Site Tools", published="2026-12-24",
  title="Best Utility Knives for Construction: Fixed, Folding and Safety Retractable Types",
  desc="Utility knives compared on blade change, retraction safety and grip for cutting membrane, insulation, packaging and drywall on site.",
  intro="The utility knife cuts everything on site and injures more hands than most power tools. Blade type, retraction behaviour and grip with gloves decide whether it is a tool or a hazard, and many sites now restrict exposed fixed blades. This guide compares the classes from manufacturer guidance checked in December 2026.",
  criteria=["Blade format: standard trapezoid blades are everywhere; hook blades cut membrane and carpet without piercing what is beneath; snap-off blades suit light, precise cuts but snap under side load.",
   "Retraction: auto-retracting safety knives pull the blade in when the slider is released; self-retracting and concealed-blade cutters suit packaging and film. Fixed blades cut best and injure worst.",
   "Blade change without tools, with spare blades stored in the handle, and a lock that cannot open in a pocket or pouch.",
   "Grip with gloves: a handle you can hold when hands are cold, wet or gloved, with a slider that does not creep.",
   "Site rules: many contractors ban fixed exposed blades or require safety cutters for certain tasks. The rule decides the shortlist.",
   "Cutting direction and backing: cut away from the body, on a stable surface, with a straight edge for long cuts. Technique prevents most injuries."],
  picks=[
   dict(name="Folding utility knife class (trapezoid blade)",
    best="Best daily carry for general site cutting",
    specs="Folding lock · standard trapezoid blades · pocket clip · tool-free blade change on many models",
    body="The engineer and trades default: a real blade for membrane, insulation, packaging and trimming, folding safely into a pouch. Choose a lock you trust, a blade change you can do with gloves, and carry spare blades; a dull blade needs force, and force is when slips happen."),
   dict(name="Auto-retracting safety knife class",
    best="Best where site rules restrict exposed blades",
    specs="Blade retracts on release · trapezoid or safety blades · ambidextrous sliders on many models",
    body="Designed so the blade is exposed only while you actively hold the slider. It cuts packaging, film and light sheet well and satisfies stricter site rules. For heavy membrane and drywall work it is slower, which is the accepted trade for fewer lacerations."),
   dict(name="Fixed-blade utility knife class",
    best="Best cutting performance where permitted",
    specs="Rigid fixed blade · maximum control for heavy sheet goods · sheath required",
    body="Nothing cuts roofing membrane, underlay and thick insulation like a rigid fixed blade with a hook or straight edge. It is also the most restricted and most dangerous to carry. Only where site rules allow, with a proper sheath and a cutting station, never loose in a pocket."),
   dict(name="Snap-off knife class (18 mm / 25 mm)",
    best="Best for precise light cuts, film and marking",
    specs="Segmented snap-off blades · locking slider · 25 mm heavy-duty versions for thicker material",
    body="The fit-out and finishing knife: a fresh point on demand for film, paper, foam and light board. Segments snap under side load and the blade can shatter if over-extended, so extend only one segment and never pry with it. It is not a substitute for a trapezoid utility knife on heavy site materials.")],
  mistakes=["Cutting towards your free hand or body, and catching falling knives: plan the cut path and let dropped knives fall.",
   "Using a dull blade and pushing harder: change the blade. Most utility knife injuries involve excess force.",
   "Carrying an open or unlocked knife in a pocket, or loose blades in a pouch.",
   "Snapping segments with fingers or pliers near the face: use the cap slot or a blade snapper, away from eyes."],
  faqs=[("Folding or fixed utility knife?","Folding for daily carry and general work; fixed only where site rules allow and heavy sheet cutting justifies it, always with a sheath."),
        ("What is a safety knife?","A cutter designed to limit blade exposure, such as auto-retracting or concealed-blade types. Many sites require them for packaging and general cutting."),
        ("Trapezoid or snap-off blades?","Trapezoid for strength on site materials; snap-off for light, precise cuts. They are different tools, not substitutes."),
        ("How often should I change blades?","As soon as cutting needs noticeably more force. Blades are cheap; stitches and downtime are not.")]),
 dict(slug="best-fall-arrest-harness-construction", cat="Safety Gear", published="2026-12-24",
  title="Best Fall Arrest Harnesses for Construction: ANSI Z359, EN 361 and Fit Checks",
  desc="Full-body harnesses compared on dorsal and sternal attachment, leg strap types, sizing and inspection, with the rescue plan duties that come with them.",
  intro="A fall arrest harness is one component in a system: anchorage, connector, clearance, inspection and rescue decide whether a fall is survivable. The harness itself must fit, attach at the right points, and be inspected before every use. This guide explains ANSI/ASSP Z359 and EN 361 classes from the published standards, checked in December 2026.",
  criteria=["Standard: ANSI/ASSP Z359.11 for full-body harnesses in North America; EN 361 in Europe. The label must match the system and rules on your site.",
   "Attachment points: dorsal D-ring for fall arrest as the default; sternal attachment where the system design requires it, such as some climbing and confined-space setups. Side D-rings are for positioning, not fall arrest.",
   "Fit: size by height and weight range, straps snug without slack, dorsal D-ring between the shoulder blades, leg straps that allow a flat hand but no more. A loose harness injures in a fall.",
   "Leg strap buckles: pass-through, mating or quick-connect. Quick-connect helps with gloves and frequent donning; all types must be checked closed before climbing.",
   "Capacity including tools and clothing: check the manufacturer rated capacity for the user plus equipment, not body weight alone.",
   "Inspection: before each use by the wearer, periodic documented inspection by a competent person, and immediate removal after a fall arrest event or damage. Webbing cuts, broken stitching, deformed hardware and missing labels all fail it."],
  picks=[
   dict(name="General construction full-body harness class",
    best="Best default for steel, formwork and roofing crews",
    specs="Dorsal D-ring · adjustable torso and leg straps · tool loops on many models · ANSI Z359.11 or EN 361",
    body="The standard crew harness: dorsal attachment, enough adjustment for winter layers, and hardware that survives daily use. Buy by size range, not one-size hope, and train every wearer to don, adjust and buddy-check it. Comfort features such as padded leg straps matter because a harness left in the cabin protects nobody."),
   dict(name="Positioning / multi-point harness class",
    best="Best for steel erection and work positioning tasks",
    specs="Dorsal + side positioning D-rings · waist belt padding · sternal point on some models",
    body="Side D-rings and a padded belt support positioning lanyards for hands-free work on steel and poles, while the dorsal point remains the fall arrest connection. It is heavier; specify it where positioning is a real task, not as a default upgrade."),
   dict(name="Climbing / rope-access harness class",
    best="Best for rope access and tower work with trained users",
    specs="Sternal ventral attachment · EN 361 with EN 813 sit harness elements on some models · gear loops",
    body="Rope-access harnesses integrate fall arrest and work positioning for suspension work, and demand specific training and rescue planning. They are not general construction harnesses; issue them only within a rope-access system run by competent supervisors."),
   dict(name="Arc-flash / hot-work harness class",
    best="Best for electrical and welding exposure where specified",
    specs="Arc-rated webbing on certified models · dielectric hardware options · standard as labelled",
    body="Where arc flash or welding spatter is in the risk assessment, ordinary webbing and hardware may not be acceptable. Certified arc-rated harnesses address that exposure, but only as part of an electrical safe-work system. Verify the rating on the label, not the colour.")],
  mistakes=["Wearing it loose over bulky clothing without re-adjusting: slack increases fall distance and injury. Fit it every time, over what you will wear at height.",
   "Clipping fall arrest to side positioning rings or tool loops: only rated attachment points, as the manufacturer instructs.",
   "No rescue plan: a suspended worker needs prompt rescue. Suspension intolerance is a medical emergency, not a waiting game.",
   "Sharing an uninspected harness from a communal bin: personal issue, pre-use checks and documented periodic inspection are the system."],
  faqs=[("Dorsal or sternal attachment for fall arrest?","Dorsal is the default for general construction fall arrest. Sternal attachment is used where the system design specifies it, such as some climbing and confined-space work. Follow the system design and manufacturer instructions."),
        ("How tight should harness straps be?","Snug with no slack: a flat hand under leg straps, chest strap centred, dorsal D-ring between the shoulder blades. Re-check after adding or removing layers."),
        ("When must a harness be taken out of service?","After arresting a fall, or if inspection finds cuts, broken stitching, deformed or corroded hardware, illegible labels, or chemical/heat damage. Tag it out so nobody else picks it up."),
        ("Does a harness alone make work at height safe?","No. Anchorage, connector type, fall clearance, swing fall, inspection, training and rescue planning complete the system. A harness without those is only part of the answer.")]),
 dict(slug="best-upf-sun-protection-clothing-outdoor-work", cat="Outdoor & Workwear", published="2026-12-24",
  title="Best UPF Sun Protection Clothing for Outdoor Work: UPF 50+, Coverage and Heat",
  desc="UPF-rated hoodies, shirts and sleeves compared on rating standards, coverage, breathability and how sun clothing works with hi-vis and sunscreen.",
  intro="Outdoor crews get more ultraviolet exposure than almost any other workers, and sunscreen alone fails when it is sweated off by mid-morning. UPF-rated clothing keeps protecting without reapplication, provided coverage and heat management are honest. This guide explains UPF ratings and garment classes from manufacturer and standards guidance checked in December 2026.",
  criteria=["UPF rating: UPF 50+ is the highest common label and blocks at least 98 percent of UV under test conditions. Ratings follow standards such as AS/NZS 4399 or ASTM D6603; look for the standard on the label.",
   "Coverage beats fabric alone: long sleeves, a collar or hood for the neck, and a fit that still covers wrists and waist when reaching overhead.",
   "Heat management: breathable, moisture-wicking fabrics and venting decide whether crews keep it on in summer. The best UPF garment is the one still worn at midday.",
   "Wet and stretched fabric protects less: ratings are tested dry and relaxed on many labels. Darker colours and tighter weaves generally protect more.",
   "Compatibility with hi-vis: sun clothing under a hi-vis vest leaves arms exposed if sleeves are short; hi-vis garments with UPF ratings solve both duties in one layer where certified.",
   "Sunscreen still covers what clothing does not: face, ears, neck and hands, reapplied through the day. Clothing and sunscreen are partners, not alternatives."],
  picks=[
   dict(name="UPF 50+ sun hoodie class",
    best="Best all-day coverage for outdoor crews",
    specs="Hood for neck and ears · long sleeves with thumbholes on many models · breathable knit",
    body="The hood covers the neck and ears that burn first, sleeves stay down over wrists, and modern knits breathe well enough for physical work. Check the hood fits under or over your hard hat as your site rules require, and that the fabric keeps its rating after washing per the care label."),
   dict(name="UPF long-sleeve work shirt class",
    best="Best for supervisors, survey and mixed site-office days",
    specs="Collared shirt · UPF 40-50+ labelled · vented back on many models · professional appearance",
    body="A collared UPF shirt protects arms and neck while looking right for client walks and inspections. Vented backs and roll-up sleeve tabs help temperature control. Confirm the rating covers the whole garment, not just one panel."),
   dict(name="UPF arm sleeves class",
    best="Best add-on with short-sleeve hi-vis or polo shirts",
    specs="Pull-on sleeves · UPF 50+ labelled options · grip bands to prevent slipping",
    body="Sleeves turn an existing short-sleeve uniform into arm coverage without new shirts, and come off for indoor work. They slip if sized wrong and leave shoulders and neck to sunscreen and hats, so treat them as a supplement, not full coverage."),
   dict(name="Hi-vis garment with UPF rating class",
    best="Best where hi-vis and sun protection are both mandated",
    specs="Certified hi-vis class plus labelled UPF rating · long sleeves · breathable mesh options",
    body="One garment meeting both duties avoids the vest-over-sun-shirt heat trap. Verify both certifications on the label: hi-vis class to ANSI 107 or EN ISO 20471, and the UPF rating with its standard. A bright shirt alone is neither certified hi-vis nor rated sun protection.")],
  mistakes=["Assuming any long sleeve is sun protection: thin, light, stretched or wet cotton can let through far more UV than a rated UPF 50+ fabric.",
   "Forgetting ears, neck and hands: hood or hat with neck shade, plus sunscreen reapplied, covers the gaps clothing misses.",
   "Wearing sun clothing under a short-sleeve hi-vis vest and calling arms covered: check the actual exposed skin in working postures.",
   "Choosing the heaviest fabric for maximum rating, then removing it by mid-morning: breathability is a compliance feature in heat."],
  faqs=[("What UPF rating should outdoor workers wear?","UPF 50+ labelled garments give the highest common protection. UPF 30-40 is good; below that, coverage and sunscreen discipline matter even more."),
        ("Does UPF clothing replace sunscreen?","No. It protects covered skin reliably; face, ears, neck and hands still need sunscreen, reapplied through the day, plus a hat where rules allow."),
        ("Do UPF ratings survive washing?","Rated garments should retain protection through their labelled wash life if care instructions are followed. Fabric softener and harsh washing can degrade some finishes; check the label."),
        ("Is dark clothing better for sun protection?","Generally yes for the same fabric, because dye absorbs UV. A labelled UPF rating is still the reliable evidence, whatever the colour.")]),
]

# --- Batch 11 guides published 2026-12-24 (42 -> 53) ---
ARTICLES += [
 dict(slug="best-cooling-clothing-hot-weather-work", cat="Outdoor & Workwear", published="2026-12-24",
  title="Best Cooling Clothing for Hot Weather Site Work: Evaporative, Phase-Change and Fan Jackets",
  desc="Cooling vests and clothing compared honestly: evaporative, phase-change, ice-pack and fan jackets, what each can and cannot do under a heat-stress plan.",
  intro="Cooling clothing does not make a hot site safe by itself. Shade, water, rest cycles and acclimatisation do the heavy lifting in every OSHA and NIOSH heat-stress plan; a cooling vest is a supplement that can make the work-rest cycle more tolerable. The four technologies behave very differently, and the wrong one is dead weight by mid-morning. This guide compares them from manufacturer specifications and published heat-stress guidance checked in December 2026.",
  criteria=["Technology first: evaporative garments need dry air and airflow to work and fail in humidity; phase-change and ice vests cool regardless of humidity but only until the packs melt; fan jackets move air but cannot cool below ambient temperature.",
   "Duration vs your shift: ask how long cooling lasts at working temperature, not in a lab, and whether spare packs can refreeze or recharge during breaks.",
   "Weight and bulk: ice and phase-change packs add kilograms on the torso. Under a fall harness or tool belt that weight and thickness change fit, so check compatibility before buying.",
   "Hi-vis and PPE compatibility: if your site mandates ANSI/ISEA 107 or EN ISO 20471 hi-vis, the cooling garment must either be certified hi-vis itself or fit under or over the vest without hiding the reflective bands.",
   "Hygiene and washing: evaporative fabrics need rinsing to stop odour and mineral build-up; phase-change packs need freezer space and a rotation system for a whole crew.",
   "No recognised cooling rating exists like UPF for sun clothing. Treat temperature-drop claims as marketing unless the test method, humidity and duration are stated."],
  picks=[
   dict(name="Evaporative cooling vest / towel class",
    best="Best low-cost option in dry heat with airflow",
    specs="Soak-and-wring fabric or PVA panels · no power or freezer needed · lightest option · re-wet every few hours",
    body="The cheapest way to trial cooling clothing. In dry, breezy conditions evaporative vests genuinely take the edge off; in humid, still air they become a warm wet layer and can feel worse than a breathable shirt. They suit outdoor crews who can re-wet at water points. Wash them as directed, because sweat salts and site dust clog the fabric and kill the effect within weeks if neglected."),
   dict(name="Phase-change cooling vest class",
    best="Best predictable cooling in humidity and under PPE",
    specs="Removable phase-change packs · cooling for a stated number of hours · packs recharge in freezer or ice water · flat packs sit under vests and harnesses",
    body="Phase-change packs hold a steady temperature while they melt, which makes the cooling predictable in humid heat where evaporation fails. The limits are duration and logistics: once melted the vest is insulation, so a crew needs spare packs and freezer capacity, and someone must own the rotation. Flat packs are the easiest to wear under hi-vis and harness straps; check total weight against a full shift of climbing and lifting."),
   dict(name="Ice-pack cooling vest class",
    best="Best maximum cooling for short, intense tasks",
    specs="Frozen water or gel packs · strongest initial cooling · heaviest option · condensation on clothing",
    body="Ice gives the strongest cooling per pack and suits short high-exertion jobs, confined-space entries with strict time limits, or workers returning after heat illness under medical guidance. The trade-offs are weight, bulk, condensation soaking your shirt, and a hard stop when the ice is gone. For all-day general work most crews find phase-change or evaporative gear easier to live with."),
   dict(name="Fan jacket (air-conditioned workwear) class",
    best="Best for long shifts where batteries are already on site",
    specs="Battery fans blowing air inside a loose jacket · runtime tied to battery size · no cooling below ambient · filters and fan guards need cleaning",
    body="Fan jackets are popular where tool batteries and chargers are already in the cabin. Moving air over sweat helps evaporation across the whole torso, and runtime is a battery swap rather than a freezer trip. They do not refrigerate: in still air hotter than skin, the benefit shrinks, and the loose jacket must not snag on rebar, scaffolding or rotating plant. Check fan placement against harness straps and whether the jacket itself meets your hi-vis requirement.")],
  mistakes=["Treating a cooling vest as a substitute for water, shade, rest and acclimatisation. It supplements a heat-stress plan; it never replaces one.",
   "Buying evaporative gear for humid, still conditions, then concluding cooling clothing does not work. Match the technology to the climate.",
   "Hiding hi-vis bands under a non-certified vest, or wearing a bulky ice vest that stops a fall harness fitting correctly.",
   "No pack rotation plan: phase-change and ice vests without charged spares at the workface are only cool for the first part of the shift."],
  faqs=[("Which cooling vest works best in humidity?","Phase-change or ice packs, because they do not depend on evaporation. Evaporative garments need dry air and airflow; fan jackets help sweat evaporate but cannot cool below ambient temperature."),
        ("How long does a cooling vest last?","It depends on technology and conditions. Evaporative gear lasts until it dries, phase-change and ice until the packs melt. Plan on re-wetting, swapping or recharging during breaks rather than expecting one charge to cover a full hot shift."),
        ("Can I wear a cooling vest with a fall harness?","Often yes with flat phase-change packs, but the harness must still fit and adjust correctly over or under the vest exactly as both manufacturers instruct. Bulky ice vests are the most likely to cause problems."),
        ("Does cooling clothing prevent heat stroke?","No garment prevents heat illness on its own. Hydration, rest, shade, acclimatisation, buddy checks and stopping work when symptoms appear remain the controls that matter.")]),
 dict(slug="best-jobsite-fans-ventilation", cat="Site Tools", published="2026-12-24",
  title="Best Jobsite Fans: Battery, Drum and Misting Fans for Ventilation and Cooling",
  desc="Jobsite fans compared on airflow, battery platform, IP rating and noise, plus when a fan is ventilation equipment and when it is only comfort cooling.",
  intro="A jobsite fan does two different jobs that are often confused: comfort cooling for a crew, and ventilation that dilutes dust, fumes or heat in a work area. The first needs airflow where people stand; the second needs air changes and a planned path from clean intake to exhaust. This guide compares battery, drum and misting fan classes from manufacturer specifications checked in December 2026, and flags where a fan is not a substitute for extraction or respiratory protection.",
  criteria=["Airflow in CFM or m3/h at the speed you will use, not only maximum. A large drum fan moves far more air than a battery fan; compare like with like.",
   "Power: battery fans win where cables are a trip hazard or power is not yet live, but runtime on high is measured in hours, so platform and spare packs matter. Mains drum fans run all shift.",
   "IP rating and build: dust and water resistance, a steel cage that survives knocks, and a base or tripod that cannot tip into a walkway. IP54 or better suits open decks.",
   "Noise: a fan that forces shouting adds to the noise dose. Check dB figures and place the fan so it does not mask alarms, banksman calls or reversing beepers.",
   "Air path: for dust or fume dilution, position intake in clean air and exhaust away from other crews. Blowing contaminated air across the site is worse than no fan.",
   "Misting fans need clean water, drainage and slip control; never use stored stagnant water, and keep mist away from electrical equipment and fresh concrete finishes."],
  picks=[
   dict(name="Cordless jobsite fan class (tool-battery platform)",
    best="Best portable cooling and spot ventilation",
    specs="Battery or AC hybrid on many models · multiple speeds · hanging hook and carry handle · airflow far below drum fans",
    body="The fan that actually gets carried to the workface. It cools a small crew, dries paint and screed edges, and keeps air moving in a cabin or stair core. Buy into the battery platform you already own and check runtime on the speed you need; headline hours are for low. It will not ventilate a whole floor or control silica dust, and should never be sold to the crew as dust extraction."),
   dict(name="Mains drum fan class (600-900 mm)",
    best="Best whole-area air movement on a live-power site",
    specs="High CFM output · steel drum and cage · tilt stand · continuous mains running",
    body="When power is available and the area is large, a drum fan moves several times the air of a battery unit and runs all shift without swaps. It suits warehouses, basements with a planned air path, and drying after wet trades. Manage the cable, guard the intake, and think about where the exhaust goes: pushing dust-laden air into another trade's area just moves the problem."),
   dict(name="Misting fan class",
    best="Best outdoor comfort cooling in dry heat",
    specs="Fan plus fine water mist · needs clean water supply · outdoor use · slip and electrical separation required",
    body="Misting fans cool people, not rooms, and work best outdoors in dry heat where droplets evaporate before landing. They need a clean, regularly flushed water supply, drainage so walkways do not become slip hazards, and separation from electrics and fresh finishes. In humid air the cooling effect fades and everything just gets damp."),
   dict(name="Ventilation blower / duct fan class",
    best="Best for confined spaces and ducted exhaust",
    specs="Centrifugal blower with flexible duct · rated airflow against duct length · often 110V or battery",
    body="For manholes, tanks, pits and deep excavations, a ducted blower that delivers clean air to the worker or extracts contaminated air is the correct tool, used under your confined-space procedure with gas testing. This is safety equipment, not comfort cooling: follow the entry plan, keep the intake in clean air, and never improvise with a drum fan at the opening.")],
  mistakes=["Using a comfort fan as silica or fume control. Dust needs extraction at source, water suppression and respirators; a fan can spread the cloud.",
   "Placing the intake in contaminated air or blowing exhaust across other workers, walkways or the public.",
   "Running misting fans on stagnant stored water, over electrical gear, or where overspray creates slip hazards.",
   "Ignoring noise: a loud fan beside a crew all shift adds hearing dose and masks alarms. Check dB and reposition before reaching for hearing protection alone."],
  faqs=[("Battery or mains jobsite fan?","Battery for portability, cabins and areas without power; mains drum fans for large areas and all-shift running. Many crews end up with both."),
        ("How much airflow do I need?","For comfort, judge by whether air reaches the crew at working distance. For ventilation, calculate air changes for the volume and follow your risk assessment; headline CFM drops fast through ducting and filters."),
        ("Can a fan control concrete dust?","No. Use on-tool extraction, water suppression and fit-tested respirators for silica. A fan may help general dilution only as part of a planned ventilation setup that does not expose others."),
        ("Are misting fans safe on site?","Yes outdoors with clean water, drainage, slip control and electrical separation. Do not use stagnant water, and keep mist off fresh concrete, paint and switchgear.")]),
 dict(slug="best-thermal-imaging-cameras-construction", cat="Measuring Tools", published="2026-12-24",
  title="Best Thermal Imaging Cameras for Construction: Resolution, NETD and What They Cannot See",
  desc="Thermal cameras for building surveys compared on detector resolution, thermal sensitivity, temperature range and sealing, with honest limits for moisture and insulation checks.",
  intro="A thermal camera shows surface temperature differences, not moisture, not insulation thickness and not what is inside a wall. Used with that understanding it is excellent for finding thermal bridges, missing insulation, air leakage paths, overheating electrics and underfloor heating runs. Used as a magic damp detector it misleads. This guide compares the main classes from manufacturer specifications checked in December 2026.",
  criteria=["Detector resolution is the headline that matters: 160x120 is a sensible minimum for building work, 256x192 and above gives usable detail at distance. Display resolution and upscaled images are not detector resolution.",
   "Thermal sensitivity (NETD) in millikelvin: lower is better. Around 50 mK or below separates subtle building defects; 100 mK class cameras struggle with small temperature differences.",
   "Temperature range: building work needs roughly -20 to 150 C; electrical and plant checks may need 400 C or more. Buy the range your surveys actually cover.",
   "Field of view and focus: a wide lens suits rooms, a narrower lens suits facades and switchboards from a safe distance. Fixed-focus pocket cameras blur close detail.",
   "Emissivity and reflected temperature settings: shiny metal, glass and foil lie to thermal cameras. Adjustable emissivity and knowing when to use tape or paint patches separates survey from guesswork.",
   "IP rating, drop resistance and reporting software: site cameras get dusty, and a survey is only useful if images, notes and temperature data export into a report the client can read."],
  picks=[
   dict(name="Pocket thermal camera class (160x120 detector)",
    best="Best first camera for building walkthroughs",
    specs="160x120 class detector · NETD around 50-70 mK · fixed focus · pocket body, often IP54",
    body="The class most site engineers should start with: small enough to carry, sensitive enough to show missing insulation, cold bridges and heating pipe runs, and simple enough to use daily. Limits are detail at distance and close-focus sharpness. For facade surveys from the ground or detailed electrical work, step up a class rather than zooming a small detector."),
   dict(name="Professional building camera class (256x192 and above)",
    best="Best for formal building surveys and reports",
    specs="256x192 or 320x240 detector · NETD 40 mK class or better · manual focus options · reporting software",
    body="Higher detector resolution and sensitivity turn coloured blobs into evidence: individual studs, fixings, leakage paths and board-level hot spots become readable, and reports carry calibrated temperature data. This is the class for thermography surveys, dispute work and energy audits. Budget for training; interpretation errors, not camera limits, cause most bad surveys."),
   dict(name="Phone-attached thermal camera class",
    best="Best occasional use and sharing images fast",
    specs="Plug-in detector for phone or tablet · resolution varies widely by model · app-based reporting",
    body="Convenient for quick checks and sending images from site, and modern high-resolution attachments rival pocket cameras. Check detector resolution and NETD rather than the phone screen size, confirm connector compatibility with your next phone, and remember the phone battery and drop risk are now part of the instrument."),
   dict(name="Electrical / plant thermal camera class (high temperature range)",
    best="Best for switchboards, motors and hot plant",
    specs="Range to 400-650 C on many models · spot and area alarms · manual focus · often higher resolution",
    body="For electrical maintenance and plant, temperature range, focus at safe distance and alarm functions matter more than building-survey finesse. Shiny busbars and terminals have low emissivity and reflect surroundings, so readings need correction and, where procedures allow, reference patches. Thermal imaging complements, and never replaces, electrical safety procedures and dead testing.")],
  mistakes=["Calling every cold patch damp. Cold can mean missing insulation, air leakage, thermal bridging or evaporation; confirm moisture with a moisture meter and inspection.",
   "Surveying without temperature difference: buildings need indoor-outdoor difference and stable conditions, ideally before sun loads the facade. Midday summer scans of sunlit walls show the sun, not the defects.",
   "Trusting readings on shiny metal, glass or foil without emissivity correction. The camera measures radiated energy, and reflective surfaces mostly show reflections.",
   "Buying display resolution or digital zoom instead of detector resolution and NETD. Upscaled pixels contain no new information."],
  faqs=[("What resolution thermal camera do I need for buildings?","160x120 detector resolution is a practical minimum for walkthroughs; 256x192 and above is better for facades, detail and formal reports. Always compare detector resolution, not screen size."),
        ("Can a thermal camera find water leaks?","It can show temperature patterns consistent with moisture or leaking pipes, especially hot-water leaks. It does not measure moisture content, so confirm with a moisture meter and opening-up where needed."),
        ("What NETD should I look for?","Lower is more sensitive. Around 50 mK or below suits building work with small temperature differences; much higher figures struggle to separate subtle defects."),
        ("When is the best time to scan a building?","With a clear indoor-outdoor temperature difference, heating or cooling running steadily, and facades out of direct sun, often early morning or after sunset. Wind and rain also distort surface temperatures.")]),
 dict(slug="best-circular-saws-construction", related=["how-to-choose-cordless-mitre-saw", "how-to-choose-cordless-plunge-saw", "how-to-choose-cordless-jigsaw", "how-to-choose-cordless-table-saw"], cat="Site Tools", published="2026-12-24",
  title="Best Circular Saws for Construction: Blade Size, Worm Drive vs Sidewinder and Cordless Platforms",
  desc="Circular saws compared on blade size, depth of cut, brake and guard design, dust extraction and battery platform for framing and sheet goods.",
  intro="The circular saw is still the framing and sheet-goods workhorse, and the choice is mostly about cut capacity, weight in the hand, and whether the saw matches the batteries and dust controls already on your site. Headline RPM matters less than blade quality, guard action and a baseplate that stays square. This guide compares the main classes from manufacturer specifications checked in December 2026.",
  criteria=["Blade size and depth of cut: 165 mm (6-1/2 in) cordless saws cut most framing lumber and sheet goods; 184 mm (7-1/4 in) gives deeper cuts and the widest blade choice; larger blades are for beams and sleepers.",
   "Drive layout: sidewinder saws are lighter and familiar; worm-drive and rear-handle saws put weight and torque differently and suit heavy framing, at the cost of weight and length.",
   "Electric brake and guard: a fast blade brake and a lower guard that retracts smoothly and snaps shut are safety features you feel on every cut. Test guard action before buying.",
   "Dust control: a proper extraction port that fits your extractor hose, plus blade choice, decides silica exposure on cement board and MDF. Dry cutting masonry belongs to other tools and controls.",
   "Bevel capacity and stops at 45 and 22.5 degrees, a readable depth scale, and a baseplate that does not flex when you lean on the saw.",
   "Battery platform and blade side: blade-left vs blade-right changes sight lines for right- and left-handed users. Match packs, chargers and blade bore to what the crew already stocks."],
  picks=[
   dict(name="165 mm (6-1/2 in) cordless circular saw class",
    best="Best everyday framing and sheet-goods saw",
    specs="Brushless motor · depth of cut around 57 mm at 90 degrees on many models · electric brake · extraction port",
    body="Light enough for overhead and ladder work within safe practice, deep enough for studs, joists on edge in some orientations and all sheet goods. This is the saw most crews reach for first. Check depth at 45 degrees if you cut bevels in thick stock, and keep a sharp framing blade and a fine sheet-goods blade rather than forcing one blade to do both."),
   dict(name="184 mm (7-1/4 in) cordless circular saw class",
    best="Best deeper cuts and widest blade choice",
    specs="Depth of cut around 65 mm class · full-size framing blades · heavier than 165 mm class",
    body="The full-size cordless class cuts deeper, takes the cheapest and widest range of blades, and handles wet or treated lumber with less complaint. The cost is weight and bulk in tight framing. If your work is decks, roofs and structural timber, the capacity earns its keep; for fit-out and sheet goods the smaller saw is kinder over a shift."),
   dict(name="Worm-drive / rear-handle saw class",
    best="Best torque and sight line for heavy framing",
    specs="Rear-handle layout · high torque gearing · blade-left on classic designs · heaviest class",
    body="Framers who cut all day often prefer the rear-handle balance and the view of the cut line, and the gearing pulls through dense and wet timber. It is long and heavy, awkward in tight bays, and the layout takes adjustment if you learned on a sidewinder. Try before committing a crew to the format."),
   dict(name="Track / plunge saw class",
    best="Best straight, splinter-controlled sheet cuts",
    specs="Guide rail system · plunge action · dust extraction port · fine-tooth blades for sheet goods",
    body="Not a framing saw, but the right answer for doors, worktops, panels and long straight cuts in sheet material where a freehand circular saw wanders and chips. The rail, splinter guard and extraction produce a finish the other classes cannot match. It complements rather than replaces a framing saw, and rails need storage and care to stay straight.")],
  mistakes=["Forcing a dull or wrong blade: burning, wandering and kickback risk all rise. Match tooth count and type to material and change blades before they are dangerous.",
   "Pinning or wedging the lower guard open. If the guard sticks, clean and repair it; a guard that does not snap shut is a stop-work defect.",
   "Dry cutting cement board, masonry or stone with a wood saw and no controls. Silica exposure and blade failure are both foreseeable.",
   "Cutting unsupported sheet goods so the offcut drops and binds the blade. Support both sides and plan where the waste falls."],
  faqs=[("6-1/2 in or 7-1/4 in circular saw?","6-1/2 in for weight and everyday framing and sheets; 7-1/4 in for deeper cuts, heavy timber and the widest blade choice. Check depth of cut at 90 and 45 degrees against your thickest stock."),
        ("Cordless or corded circular saw?","Modern brushless cordless saws cover most site cutting without cable hazards. Corded still suits fixed cutting stations and continuous heavy ripping where power is already at the bench."),
        ("Why does my saw kick back?","Usually a dull or pinched blade, unsupported material closing on the blade, or twisting the saw in the cut. Sharp correct blade, full support, straight feed and a working guard and brake are the controls."),
        ("Do I need dust extraction on a circular saw?","For wood dust it greatly improves visibility and exposure; for cement board and other silica materials, follow the silica control plan, which may require extraction, wet methods or a different tool entirely.")]),
 dict(slug="best-dust-extractors-vacuums-construction", related=["how-to-choose-cordless-mitre-saw", "how-to-choose-cordless-table-saw", "how-to-choose-cordless-oscillating-multi-tool"], cat="Site Tools", published="2026-12-24",
  title="Best Dust Extractors and Site Vacuums: HEPA, Dust Class L/M/H and Silica Control",
  desc="Dust extractors compared on filtration, dust class, airflow and auto filter cleaning, and how they fit an OSHA silica or EN dust-control plan.",
  intro="A site vacuum and a dust extractor look alike and do different jobs. A vacuum cleans up; an extractor is part of a dust-control system that captures dust at the tool, filters it to a stated class, and keeps airflow up as the filter loads. For silica work that distinction is legal as well as practical. This guide compares classes from manufacturer specifications and published standards checked in December 2026.",
  criteria=["Dust class: EN 60335-2-69 classes L, M and H define filtration and disposal requirements. Class M is the common minimum for wood and many mineral dusts in Europe; Class H is for the most hazardous dusts including asbestos work under strict rules. In the US, OSHA silica Table 1 tasks specify vacuum requirements including HEPA filtration for many tool tasks.",
   "HEPA means 99.97 percent at 0.3 micrometres under test. A HEPA filter in a leaking body with poor seals is not a HEPA system; look for sealed construction and bag systems that keep dust contained during disposal.",
   "Airflow and static lift together: extraction at a saw or grinder needs volume flow at the shroud; lifting debris and water needs lift. Compare both, with hose diameter and length you will actually use.",
   "Auto filter cleaning: electromagnetic or reverse-pulse cleaning keeps suction up during concrete grinding and chasing. Without it, airflow collapses and the tool shroud stops capturing.",
   "Tool-triggered start and power take-off, hose and cuff compatibility with your tools, and anti-static hose where fine dust and electronics matter.",
   "Capacity vs weight and disposal: large tanks fill with heavy concrete dust. Bags cost money but control exposure during emptying; budget them as consumables, not accessories."],
  picks=[
   dict(name="Class M HEPA dust extractor class (30-45 L)",
    best="Best main extractor for cutting, grinding and chasing",
    specs="Class M filtration · HEPA final filter on many models · auto filter cleaning · tool-triggered start · sealed bag disposal",
    body="The workhorse for silica-aware sites: enough airflow for saws, grinders and wall chasers, filter cleaning that sustains capture, and bag disposal that does not re-expose the operator. Match hose diameter to the tool shroud with proper cuffs; a taped, leaking connection can halve capture at source. This class, used as the tool manufacturer directs, is what silica control plans are built around."),
   dict(name="Compact HEPA extractor class (10-20 L, cordless options)",
    best="Best for fit-out, drilling and small tools",
    specs="Portable body · HEPA filtration options · battery or mains · lower airflow than full-size class",
    body="Ideal for drilling, small sanders, cut-out tools and snagging work where a full extractor will not be carried. Check that airflow meets the tool requirement; compact units cannot feed a large grinder or floor saw. Cordless versions remove cable hazards in finished areas but need battery rotation for continuous work."),
   dict(name="Wet/dry site vacuum class",
    best="Best clean-up, water pick-up and general debris",
    specs="Large tank · wet and dry pick-up · basic filtration unless HEPA specified · high lift",
    body="Excellent for flood water, slurry, rubble fines and end-of-day clean-up, and often cheaper per litre than a true extractor. Unless it is specified and sealed as a HEPA dust extractor of the required class, do not present it as silica control for tool tasks. Keep separate filters and bags for wet work so a soaked filter does not ruin dry extraction."),
   dict(name="Class H extractor class",
    best="Best only where the risk assessment demands it",
    specs="Class H filtration · sealed disposal · airflow monitoring on many models · specialist servicing",
    body="Class H is for the highest-hazard dusts and regulated work such as asbestos-related tasks under local rules, with strict disposal and maintenance requirements. It is heavier, costlier and needs disciplined servicing. Buy or hire it when the assessment and regulations call for it, not as a generic upgrade, and train operators on bag change and decontamination.")],
  mistakes=["Calling any vacuum with a HEPA-looking filter a silica control. Class, sealing, airflow at the tool and disposal method all form part of compliance.",
   "Running without bags to save money, then emptying loose silica dust into a skip in a cloud. Bag cost is small against exposure and clean-up.",
   "Long, narrow or kinked hoses and taped cuffs that strangle airflow while the motor sounds powerful. Capture happens at the shroud or not at all.",
   "Ignoring filter cleaning and maintenance: a loaded filter quietly turns an extractor into a dust blower with a hose."],
  faqs=[("Class L, M or H dust extractor?","Follow your risk assessment and local rules. Class M is the common construction minimum for many mineral and wood dusts in EN regimes; Class H is for the most hazardous dusts. US silica tasks specify HEPA vacuum requirements by task."),
        ("HEPA vacuum or dust extractor: what is the difference?","A HEPA vacuum filters exhaust air to HEPA standard. A dust extractor also sustains airflow at the tool, cleans its filter, starts with the tool and contains dust during disposal as a system."),
        ("Can I use a site vacuum for concrete grinding?","Only if it meets the dust class, filtration and airflow the grinder and silica plan require, with auto filter cleaning for sustained capture. Most general wet/dry vacuums do not."),
        ("Bags or bagless?","Bags cost more per hour and control exposure during disposal, which is why silica plans favour them. Bagless cyclonic systems suit clean-up debris better than fine hazardous dust.")]),
 dict(slug="best-reciprocating-saws-demolition", related=["how-to-choose-cordless-mitre-saw", "how-to-choose-cordless-jigsaw"], cat="Site Tools", published="2026-12-24",
  title="Best Reciprocating Saws for Demolition and Renovation: Stroke, Vibration and Blade Choice",
  desc="Reciprocating saws compared on stroke length, orbital action, vibration control and blade clamps for demolition, pipe and timber cutting.",
  intro="A reciprocating saw earns its place in demolition and renovation because it cuts where other saws cannot reach: nailed timber, pipe, studs in a wall, roots and awkward steel. Performance is stroke length, blade quality and vibration control more than headline strokes per minute. This guide compares classes from manufacturer specifications checked in December 2026.",
  criteria=["Stroke length: around 28-32 mm (1-1/8 to 1-1/4 in) clears chips and cuts fast in timber; short-stroke compact saws trade speed for access.",
   "Orbital action speeds wood cutting and should switch off for metal, where it destroys blades and control.",
   "Vibration control: counterbalance mechanisms and isolated handles decide how long you can work. Hand-arm vibration is a real exposure on demolition shifts; check stated vibration values.",
   "Blade clamp: tool-free clamps that work with gloves and eject hot blades safely. A clamp that needs a hex key will be cursed daily.",
   "Variable speed trigger and speed settings for metal vs wood, plus a shoe that adjusts to use fresh blade teeth and support the work.",
   "Battery platform and weight: full-size saws are heavy overhead. Compact one-handed saws suit pipe, conduit and tight stud bays but stall in heavy demolition."],
  picks=[
   dict(name="Full-size brushless reciprocating saw class",
    best="Best demolition and heavy renovation work",
    specs="Stroke around 32 mm class · orbital action · counterbalanced vibration control · tool-free blade clamp",
    body="The saw for stud walls, nailed framing, deck removal and mixed demolition where blade choice changes by the hour. Long stroke and orbital action clear timber fast, and vibration control keeps it usable beyond the first wall. Keep demolition blades with carbide teeth for nail-embedded wood; standard wood blades strip teeth on the first hidden nail."),
   dict(name="Compact one-handed reciprocating saw class",
    best="Best pipe, conduit and tight-space cutting",
    specs="Short stroke · one-hand grip · light body · lower cutting speed in thick timber",
    body="Plumbers, electricians and fit-out crews reach for this class in ceiling voids, stud bays and under floors. It cuts pipe, conduit, plasterboard and trim with control a full-size saw cannot match in tight quarters. It is not a demolition saw for structural timber, and forcing it there overheats blades and motors."),
   dict(name="Corded reciprocating saw class",
    best="Best continuous demolition at a fixed work area",
    specs="Mains power · long stroke options · no battery swaps · cable management required",
    body="Where power is at hand and cutting is continuous, corded saws still deliver sustained output without battery rotation, often with strong vibration control. The cable is the hazard to manage around ladders, water and sharp demolition edges. Many crews keep one corded unit for heavy strip-out and cordless units for everywhere else."),
   dict(name="Carbide demolition blade system (buy blades as a class)",
    best="Best upgrade to any reciprocating saw you already own",
    specs="Carbide-tooth demolition blades · metal and wood variants · longer life in nail-embedded material",
    body="Blade choice changes this tool more than motor badges. Carbide demolition blades survive nails and screws that destroy bi-metal blades, metal blades with fine teeth cut pipe cleanly at low speed, and pruning blades clear roots and green wood. Budget blades as consumables and change them when cutting slows; a dull blade makes the operator push, and pushing breaks blades and control.")],
  mistakes=["Using wood blades in nail-embedded demolition timber and blaming the saw. Carbide demolition blades exist for exactly this.",
   "Running orbital action and full speed in metal: heat kills teeth. Orbital off, slower speed, cutting oil where appropriate.",
   "Letting the shoe float off the work so the blade strokes in air and bends. Keep the shoe pressed to the material and let the stroke do the work.",
   "Ignoring vibration exposure on long demolition shifts. Rotate tasks, maintain blades, and choose counterbalanced saws for all-day use."],
  faqs=[("What stroke length reciprocating saw do I need?","Around 28-32 mm for demolition and timber speed; compact short-stroke saws for access and pipe work where control matters more than speed."),
        ("Cordless or corded reciprocating saw?","Cordless for mobility across a site; corded for continuous heavy strip-out near power. Battery platform and spare packs decide cordless practicality."),
        ("Why do my blades keep breaking?","Usually dull blades, forcing the cut, shoe not held against the work, or wrong blade for hidden nails and metal. Correct blade, sharp teeth and steady pressure fix most breakage."),
        ("Can a reciprocating saw cut steel pipe?","Yes with a fine-tooth metal blade, orbital off and controlled speed. Support the pipe so it does not pinch the blade as the cut completes.")]),
 dict(slug="best-insulated-tools-electrical-work", related=['how-to-choose-cordless-angle-grinder'], cat="Safety Gear", published="2026-12-24",
  title="Best Insulated Tools for Electrical Work: IEC 60900, 1000V Ratings and Inspection",
  desc="Insulated hand tools compared on IEC 60900 and ASTM F1505 ratings, handle design and inspection discipline for live-adjacent electrical work.",
  intro="Insulated tools are tested safety equipment, not ordinary tools with thick plastic handles. A genuine 1000V insulated screwdriver or pliers set is individually tested to IEC 60900 or ASTM F1505, marked with the rating and standard, and only protects you while the insulation is undamaged and clean. This guide explains the classes from published standards checked in December 2026. It does not make live working safe by itself: isolation, proving dead and your electrical safety procedure come first.",
  criteria=["Standard and marking: look for IEC 60900 or ASTM F1505 marking, the 1000V AC rating (1500V DC in IEC terms) and the double-triangle or equivalent symbol, printed on the tool, not only on packaging.",
   "Individual testing: IEC 60900 tools are dielectric tested piece by piece during manufacture. Unmarked lookalikes with dipped handles are not insulated tools, whatever the listing claims.",
   "Insulation design: multi-layer insulation with a contrasting inner layer shows damage through the outer layer. Check tips, shafts and handle ends, where drops and crushing do the damage.",
   "Tool quality underneath: hardened tips that fit screws properly, pliers that cut cleanly, and handles sized for gloved hands. A slipping insulated screwdriver is still a slipping screwdriver.",
   "Range discipline: screwdrivers, pliers, cutters, cable knives and sockets as a controlled set, stored separately from general tools so damaged or unrated tools do not creep in.",
   "Inspection and retirement: inspect before use, keep clean and dry, and withdraw any tool with cuts, cracks, swelling, contamination or worn markings. Follow manufacturer guidance on periodic testing and replacement."],
  picks=[
   dict(name="IEC 60900 insulated screwdriver set class",
    best="Best core set for panel and accessory work",
    specs="1000V AC rated · individually tested · two-layer insulation with damage indication · VDE/GS marked options",
    body="The foundation set: slotted, Phillips and Pozidriv or terminal drivers in the sizes your boards and accessories actually use. Slim insulated shafts reach recessed terminals that fat handles cannot. Buy from established electrical tool makers, keep the set complete, and replace individual drivers when tips wear, because cam-out damages terminals and hands."),
   dict(name="Insulated pliers and cutters class",
    best="Best for cable work near live-adjacent conductors",
    specs="IEC 60900 / ASTM F1505 options · combination, long-nose and diagonal cutters · insulated handles with guards",
    body="Combination pliers, long-nose pliers and diagonal cutters cover most termination and dressing work. Check cutting capacity against the cable sizes you handle; forcing oversize cable twists jaws and cracks insulation. Handle guards stop fingers sliding forward, a small detail that matters with gloves."),
   dict(name="Insulated socket and wrench set class",
    best="Best for busbar, battery and switchgear connections",
    specs="Insulated sockets, ratchets and extension bars · 1000V class options · torque tools available insulated",
    body="For battery systems, busbars and larger terminations, insulated sockets and ratchets keep hands and tools from bridging live parts. Torque matters on these connections, so insulated torque wrenches or verified procedures are part of the system. This is specialist kit: buy the drive sizes and socket range your plant requires rather than a generic giant set."),
   dict(name="Cable knife and stripping tool class",
    best="Best controlled cable preparation",
    specs="Insulated cable knives with hooked or straight blades · automatic strippers for repeat sizes",
    body="A proper insulated cable knife with a guarded, hooked blade strips outer sheaths without nicking conductor insulation, which is where future faults start. Automatic strippers speed repeat work on standard sizes. Blades are consumables; a dull cable knife needs force, and force near conductors is how injuries happen.")],
  mistakes=["Treating dipped-handle or unmarked tools as insulated. No IEC 60900 or ASTM F1505 marking and rating on the tool means no protection claim.",
   "Using damaged, dirty or wet insulated tools. Cuts, cracks, oil and moisture compromise insulation; inspect, clean, dry and retire as directed.",
   "Confusing insulated tools with arc-flash protection or voltage-rated gloves. They address different hazards and are specified separately in your procedure.",
   "Working live because the tools are insulated. Isolation and proving dead remain the primary controls; insulated tools are a last layer for defined tasks."],
  faqs=[("What does 1000V insulated mean?","The tool is designed and individually dielectric tested under IEC 60900 for work on systems up to 1000V AC (1500V DC), provided insulation is undamaged, clean and dry and procedures are followed."),
        ("IEC 60900 or ASTM F1505: which should I buy?","Either recognised standard with clear marking on the tool, matching your region and employer requirements. Avoid unmarked tools claiming insulation without a standard."),
        ("How often should insulated tools be inspected?","Visually before each use, and periodically or after damage exactly as the manufacturer and your electrical safety programme direct. Withdraw damaged tools immediately."),
        ("Do insulated tools protect against arc flash?","No. Arc flash requires arc-rated clothing and PPE selected by incident energy under NFPA 70E or local rules. Insulated tools address electric shock from contact, a different hazard.")]),
 dict(slug="best-arc-flash-clothing-ppe", cat="Safety Gear", published="2026-12-24",
  title="Best Arc Flash Clothing and PPE: Arc Ratings, NFPA 70E Categories and Layering",
  desc="Arc-rated clothing compared on arc rating in cal/cm2, ASTM F1506 labelling, NFPA 70E PPE categories and layering rules that keep protection valid.",
  intro="Arc flash clothing is selected by incident energy, not by preference. The label arc rating in cal/cm2, the ASTM F1506 specification behind it, and the NFPA 70E category or incident-energy method in your electrical safety programme decide what you wear. This guide explains the classes from published standards checked in December 2026. It is buying guidance, not a substitute for your arc flash risk assessment and labels on the equipment.",
  criteria=["Arc rating (ATPV or EBT) in cal/cm2 on the garment label: the system rating must meet or exceed the incident energy at your working distance, or the NFPA 70E PPE category assigned to the task.",
   "ASTM F1506 labelling for arc-rated textile materials, with care instructions. Unlabelled flame-resistant claims, and FR clothing without an arc rating, are not arc-rated PPE.",
   "Category reference points under NFPA 70E: Category 1 requires minimum 4 cal/cm2, Category 2 is 8, Category 3 is 25 and Category 4 is 40, with additional PPE beyond clothing at each level.",
   "Layering rules: arc-rated layers add protection only as a tested or properly assessed system, and meltable synthetic underlayers such as polyester or nylon must not be worn against skin where they can melt and stick.",
   "Coverage and fit: long sleeves, no exposed skin gaps at wrists and neck, correct size over underlayers, and closures that stay shut. Rolled sleeves void the point of the garment.",
   "Laundering and contamination: oil, grease and flammable contamination reduce protection. Follow manufacturer laundering, inspect for damage and retire garments that are torn, contaminated or past service guidance."],
  picks=[
   dict(name="Daily-wear arc-rated shirt and trouser class (8 cal/cm2 class)",
    best="Best routine electrical work up to Category 2 where assessed",
    specs="Arc rating around 8 cal/cm2 on labelled systems · ASTM F1506 · long-sleeve shirt and trousers or coverall",
    body="The everyday uniform class for electricians whose assessment places routine tasks at Category 1 or 2. Comfort decides compliance, so breathable fabrics, correct sizing and enough sets for laundering rotation matter as much as the rating. Confirm the rating covers the garment system you wear, and pair it with the eye, hearing, head and glove protection your programme specifies for the category."),
   dict(name="Arc-rated coverall class (12-25 cal/cm2 options)",
    best="Best single-garment coverage for higher-energy tasks",
    specs="Higher arc ratings available · one-piece coverage · often worn over daily-wear layers as assessed",
    body="A coverall removes waist gaps and simplifies dressing for switching and maintenance tasks above daily-wear ratings. Heat stress is the trade-off: higher ratings and extra layers raise thermal burden, so work planning, rest and hydration belong in the same procedure. Check that the coverall rating, alone or as an assessed layered system, meets the equipment label value."),
   dict(name="Arc flash suit kit class (40 cal/cm2 class)",
    best="Best Category 4 and high incident-energy work",
    specs="Suit, hood with face shield, gloves and accessories as a kit · 40 cal/cm2 class ratings",
    body="Full suit kits are for the highest assessed energies, worn for defined tasks such as certain switching operations, not for all-day work. Vision, hearing, dexterity and heat stress all degrade, which is why engineering controls, remote operation and de-energising come first in the hierarchy. Kits need inspection, clean storage and trained users; a suit in a locker that nobody has practised in is not a control."),
   dict(name="Arc-rated base layer and balaclava class",
    best="Best layering system component and neck/face coverage",
    specs="Arc-rated knit base layers · balaclavas and hoods for head and neck · non-melting fibres",
    body="Arc-rated base layers replace meltable synthetics against the skin and can contribute to a layered system rating where the manufacturer or assessment supports it. Balaclavas and hoods close the neck and face gap that shirts leave. Never assume layer ratings simply add; use tested system values or your programme's method.")],
  mistakes=["Buying flame-resistant clothing without an arc rating and treating it as arc PPE. FR and arc-rated are related but not interchangeable; check ASTM F1506 and cal/cm2 on the label.",
   "Wearing polyester or nylon base layers under arc clothing. Meltable fibres against skin worsen burn injury; use arc-rated or natural-fibre underlayers as your programme directs.",
   "Rolled sleeves, open collars and unzipped coveralls. Exposed skin is unprotected skin, whatever the garment rating.",
   "Ignoring laundering and contamination: oil-soaked or damaged garments, home washing with fabric softener against instructions, and repairs with non-rated thread all undermine protection."],
  faqs=[("What arc rating do I need?","The rating must meet the incident energy on the equipment label at your working distance, or the NFPA 70E PPE category your programme assigns. Common category minimums are 4, 8, 25 and 40 cal/cm2 for Categories 1 to 4."),
        ("Is FR clothing the same as arc-rated clothing?","No. Arc-rated clothing is tested for arc thermal performance and labelled with an arc rating under ASTM F1506. Some FR garments have no arc rating and must not be used as arc PPE."),
        ("Can I layer arc clothing to increase protection?","Yes as an assessed system using manufacturer tested values or your programme method. Ratings do not always add arithmetically, and meltable underlayers are prohibited against skin."),
        ("How should arc clothing be washed?","Exactly per the manufacturer label, separated from contaminating laundry, without fabric softeners or bleach unless allowed. Inspect after washing and retire damaged or contaminated garments.")]),
 dict(slug="best-nail-guns-framing-finishing", related=['how-to-choose-cordless-framing-nailer', 'how-to-choose-cordless-brad-nailer', 'how-to-choose-cordless-finish-nailer'], cat="Site Tools", published="2026-12-24",
  title="Best Nail Guns for Framing and Finishing: Cordless, Pneumatic and Gas Compared",
  desc="Nail guns compared by application: framing, finish and brad nailers, power source, trigger type and fastener compatibility for site work.",
  intro="Nail guns are bought by application first and power source second. A framing nailer, a 15 or 16 gauge finish nailer and an 18 gauge brad nailer drive different fasteners into different work, and no single gun covers all three well. Trigger type and fastener compatibility are safety and running-cost decisions, not details. This guide compares classes from manufacturer specifications checked in December 2026.",
  criteria=["Application and fastener: framing nailers drive 50-90 mm class nails at set collation angles (21, 28 or 30-34 degrees); finish nailers use 15 or 16 gauge angled or straight nails; brad nailers use 18 gauge pins for trim. Confirm nail angle, gauge and length range before buying, because fastener ecosystems lock you in.",
   "Power source: pneumatic guns are light and fast but need a compressor and hose; cordless battery guns remove the hose at the cost of weight and cycle speed; gas cartridge guns sit between, with fuel cells as a running cost and cold-weather limits.",
   "Trigger type: sequential (single-shot) triggers require nose contact then trigger pull for each nail and are the safer default, especially on ladders and roofs. Contact (bump) triggers are faster for experienced framing crews and carry higher double-fire and injury risk; OSHA and ANSI guidance favour sequential operation for most users.",
   "Depth adjustment and dry-fire lockout protect workpieces and drivers; tool-free jam clearing with gloves decides downtime.",
   "Weight and balance for overhead and roof work, belt hook, and whether the nose marks finished surfaces. Finish guns need no-mar tips; framing guns need aggressive teeth that grip lumber.",
   "Battery platform, magazine capacity and local fastener availability. The cheapest gun is expensive if its nails are special-order in your area."],
  picks=[
   dict(name="Cordless framing nailer class",
    best="Best framing without compressor or hose",
    specs="Battery powered · 50-90 mm framing nails · sequential and contact modes on many models · heaviest framing option",
    body="Cordless framing nailers have removed the compressor from most residential and renovation framing, and the freedom on roofs and scaffolds is real. They are heavier and cycle slower than pneumatic guns, and battery rotation matters on production framing. Confirm collation angle against the nails your merchant stocks, and default to sequential trigger unless your crew procedure and training support contact mode."),
   dict(name="Pneumatic framing nailer class",
    best="Best speed and weight for production framing",
    specs="Air powered · light gun body · fast cycling · compressor, hose and air quality required",
    body="Still the production framing standard where a compressor is already running: light in the hand, fast, and simple to maintain. The system cost is the compressor, hoses, fittings and air drying, plus hose management as a trip and snag hazard. Drain the compressor and oil or maintain the gun as directed; water and dirt are what kill pneumatic tools."),
   dict(name="16 gauge cordless finish nailer class",
    best="Best skirting, architrave and general trim",
    specs="16 gauge finish nails · depth adjustment · no-mar tip · battery powered",
    body="The trim carpenter's daily gun: enough holding power for skirting boards, door casing and heavier trim, with holes small enough to fill easily. Straight vs angled magazine decides corner access; angled guns reach into tight corners better. Test depth settings on offcuts of the actual material, because softwood and hardwood need different settings."),
   dict(name="18 gauge brad nailer and pin nailer class",
    best="Best delicate trim, beading and cabinet work",
    specs="18 gauge brads, 23 gauge pins on pin nailers · minimal marking · light bodies",
    body="Brad and pin nailers fix beading, glazing bars, cabinet trim and delicate mouldings with near-invisible holes. They have little structural holding power and are not substitutes for finish or framing guns. Pin nailers in particular suit pre-finished work where filling is not an option; keep pins and brads in the lengths your trim actually needs.")],
  mistakes=["Buying the gun before checking local fastener angle, gauge and length availability. Collation ecosystems differ and nails are the running cost.",
   "Using contact/bump trigger by default, especially on ladders, roofs or with inexperienced users. Sequential mode prevents most double-fire injuries.",
   "Treating nail guns as toys between tasks: disconnect air or remove battery, keep fingers off trigger when carrying, and never point at anyone, loaded or not.",
   "Driving finish nails with a framing gun or structural fixings with a brad nailer. Fastener size and holding power must match the connection design."],
  faqs=[("Cordless or pneumatic nail gun?","Cordless for mobility, roofing and renovation without a compressor; pneumatic for production speed and lightest gun weight where air is already available. Gas guns remain an option where batteries struggle in cold, with fuel cost."),
        ("Sequential or contact trigger?","Sequential for safety and most users; it requires nose contact before each shot. Contact mode is faster for experienced framing crews but increases double-fire risk and is restricted by many site rules."),
        ("What nail angle framing gun should I buy?","The angle whose nails your local merchants stock in the lengths and coatings you need: commonly 21 degree plastic collated, 28 degree wire, or 30-34 degree paper tape. Confirm before purchase."),
        ("16 gauge or 18 gauge finish nailer?","16 gauge for skirting, casing and heavier trim holding power; 18 gauge brads for lighter trim and beading with smaller holes. Many trim kits carry both.")]),
 dict(slug="best-rebar-locators-cover-meters", related=['how-to-choose-cordless-sds-plus-rotary-hammer'], cat="Measuring Tools", published="2026-12-24",
  title="Best Rebar Locators and Cover Meters: Cover Depth, Bar Size and Congestion Limits",
  desc="Rebar locators and cover meters compared on cover measurement accuracy, bar diameter estimation, depth range and performance in congested reinforcement.",
  intro="A rebar locator answers three questions before you drill, cut or assess durability: where is the steel, how deep is the cover, and roughly what bar size is it. Electromagnetic cover meters do this well in normal reinforcement and struggle in congested, multi-layer steel, where ground-penetrating radar or opening-up may be needed. This guide compares classes from manufacturer specifications and published guidance such as BS 1881-204 and ACI 228.2R principles, checked in December 2026.",
  criteria=["Cover depth range and accuracy: typical cover meters measure to around 100-180 mm depending on bar size and mode, with accuracy of a few millimetres in good conditions. Accuracy degrades with depth, congestion and unknown bar diameter.",
   "Bar diameter estimation needs correct cover and spacing assumptions; treat diameter readings as estimates and verify by exposure where the value matters for structural assessment.",
   "Congestion performance: closely spaced bars, double layers, links and mesh confuse electromagnetic instruments. Signal strength, sizing modes and orthogonal scanning technique decide usable results.",
   "Data logging and grid scanning: for cover surveys, stored readings, grid maps and exportable reports separate a survey instrument from a drilling-avoidance detector.",
   "Calibration and checks: zeroing, calibration blocks or known-cover checks, and accounting for bar orientation, surface condition and nearby steel such as tie wire and spacers.",
   "IP rating, battery life and display readability in sunlight for slab and facade work; a wheeled encoder helps grid surveys on flat elements."],
  picks=[
   dict(name="Professional cover meter class (logging and grid scan)",
    best="Best cover surveys and durability assessment",
    specs="Cover and bar diameter modes · data storage and export · grid scanning options · stated accuracy by depth and bar size",
    body="The instrument for cover surveys, handover checks and durability investigations where readings must be recorded, mapped and defended. Proper technique matters as much as the badge: scan in both directions, mark bar positions, set bar diameter where known, and verify a sample by local exposure. In congested zones report the limitation honestly rather than inventing precision."),
   dict(name="Handheld rebar locator class (drilling avoidance)",
    best="Best locating bars before drilling and coring",
    specs="Compact body · depth indication · audio and visual signals · faster, simpler interface",
    body="For fixing, coring and anchor drilling, a handheld locator that reliably shows bar position and approximate depth prevents most strikes. It is not a full cover survey instrument, and diameter estimates are rough. Scan slowly in a cross pattern, mark both edges of the bar, and keep drill positions clear of marked steel and edge distances in the fixing design."),
   dict(name="Wall scanner with rebar mode class",
    best="Best mixed detection in walls and slabs",
    specs="Multi-mode detection: metal, live cable, studs · limited depth vs dedicated cover meters",
    body="General wall scanners find metal, cables and voids for fit-out work and can indicate rebar near the surface. Depth and sizing performance in structural concrete is well below a dedicated cover meter, especially with double-layer reinforcement. Use it for avoidance in partitions and shallow fixings, not for cover compliance surveys. Our wall scanner guide covers this class in detail."),
   dict(name="Ground-penetrating radar (GPR) class",
    best="Best congested slabs, post-tensioning and deeper targets",
    specs="Radar imaging through concrete · depth slices and line scans · specialist interpretation",
    body="GPR sees reinforcement, post-tensioning tendons, conduits and voids deeper and in more congested elements than electromagnetic cover meters, and produces images clients understand. It costs more, needs trained interpretation, and depth accuracy depends on dielectric calibration. Hire or buy it for post-tensioned slabs, thick elements and high-consequence coring; do not drill post-tensioned concrete on a basic locator reading alone.")],
  mistakes=["Drilling on a single quick scan. Scan in both directions, mark bar centre and edges, and re-scan after marking; bars are rarely where the drawing says.",
   "Reporting cover to the millimetre in congested double-layer steel. State the method, assumptions and limitations, and verify by exposure where decisions depend on it.",
   "Ignoring links, mesh and second layers that bias cover readings shallow. The instrument responds to the nearest steel, not necessarily the main bar.",
   "Using a basic locator over post-tensioning tendons. Tendon strikes are a serious safety and structural event; use GPR and the PT drawings and procedure."],
  faqs=[("Cover meter or rebar locator: what is the difference?","A cover meter measures concrete cover depth and estimates bar diameter with logging for surveys. A basic rebar locator mainly finds bar position and approximate depth for drilling avoidance."),
        ("How accurate is cover measurement?","A few millimetres in favourable conditions with known bar size and single-layer steel. Accuracy worsens with depth, congestion, unknown diameter and nearby steel, so verification exposures matter."),
        ("Can it find post-tensioning tendons?","Electromagnetic locators may indicate tendons but cannot reliably distinguish them from rebar. Use GPR, drawings and specialist procedure before coring post-tensioned elements."),
        ("How deep can a cover meter measure?","Commonly around 100-180 mm depending on bar size, mode and congestion. Larger bars are detectable deeper; small bars in mesh disappear sooner.")]),
 dict(slug="best-sound-level-meters-noise-surveys", cat="Measuring Tools", published="2026-12-24",
  title="Best Sound Level Meters for Construction Noise Surveys: Class 1 vs Class 2 and Leq Logging",
  desc="Sound level meters compared on IEC 61672 class, A-weighting, Leq logging, calibration and wind protection for site noise monitoring.",
  intro="A sound level meter for construction work must do more than flash a number: it needs the right IEC 61672 class, A-weighted equivalent level (Leq) logging over the survey period, and calibration checks before and after. Phone apps are screening tools, not survey evidence. This guide compares classes from manufacturer specifications and published standards checked in December 2026.",
  criteria=["IEC 61672 class: Class 1 is the precision grade for environmental and contractual surveys; Class 2 suits general occupational and screening measurements. Match the class to the specification or permit condition you must satisfy.",
   "Metrics: A-weighted Leq over selectable periods, Lmax, and percentile levels such as L90 for background. Instantaneous dB readings alone cannot answer most noise complaints or permit limits.",
   "Logging and export: time-history logging with intervals of a second or better, enough memory for the survey, and software or CSV export that a consultant or regulator can audit.",
   "Calibration: an acoustic calibrator producing 94 dB and/or 114 dB at 1 kHz, with field checks before and after each survey and periodic laboratory calibration. Budget the calibrator with the meter.",
   "Microphone and windscreen: free-field microphone for environmental work, proper windscreen outdoors, tripod mounting away from reflective surfaces, and weather protection for longer deployments.",
   "Range and noise floor: construction plant needs headroom to 130 dB class peaks, while background surveys need a low self-noise floor. Check both ends, not only maximum level."],
  picks=[
   dict(name="Class 1 integrating sound level meter class",
    best="Best environmental, permit and dispute surveys",
    specs="IEC 61672 Class 1 · Leq, Lmax and percentile logging · time history · calibrator required",
    body="The grade for boundary monitoring, planning conditions and noise disputes where results may be challenged. Paired with a calibrator, tripod, windscreen and a written method (positions, periods, weather, plant operating), it produces defensible data. The meter is only part of the system; an uncalibrated Class 1 meter with no field checks is weaker evidence than a disciplined Class 2 survey."),
   dict(name="Class 2 integrating sound level meter class",
    best="Best occupational checks and general site surveys",
    specs="IEC 61672 Class 2 · A-weighted Leq logging on integrating models · lower cost than Class 1",
    body="Suitable for checking plant noise, comparing equipment, hearing-protection zone screening and internal surveys where Class 1 is not specified. Choose an integrating model with Leq and logging rather than a basic spot-reading meter; the price difference is small against the usefulness. For personal noise exposure, a dosimeter worn by the worker answers a different question than a handheld meter."),
   dict(name="Noise dosimeter class",
    best="Best personal exposure assessment",
    specs="Shoulder-worn microphone · dose and TWA calculation · OSHA and NIOSH criteria settings",
    body="When the question is what a worker actually received over a shift, a dosimeter worn near the ear with correct exchange rate and threshold settings is the right instrument. OSHA uses a 90 dBA permissible exposure limit with 5 dB exchange; NIOSH recommends 85 dBA with 3 dB exchange. Set the instrument to the criteria your assessment requires and record which you used."),
   dict(name="Phone app / basic spot meter class",
    best="Best screening only, never compliance evidence",
    specs="Uncalibrated microphone · A-weighting approximations · no traceable calibration",
    body="Useful to compare two tools, find the loudest plant, or decide whether a proper survey is needed. Phone microphones, cases and app processing make absolute levels unreliable, and results will not stand up for permits, disputes or exposure assessment. Treat any reading near a limit as a trigger to hire or buy a calibrated integrating meter.")],
  mistakes=["Reporting instantaneous dB instead of Leq over the specified period. Noise limits are almost always time-averaged; a peak reading answers the wrong question.",
   "No calibration checks. Field-calibrate before and after, record drift, and keep laboratory calibration current; uncalibrated data is opinion.",
   "Measuring beside walls, cabins or vehicles without noting reflections, or outdoors without a windscreen in wind that becomes the loudest source.",
   "Confusing dBA with unweighted dB, or mixing OSHA and NIOSH criteria without stating which. Weighting, exchange rate and period belong in every report."],
  faqs=[("Class 1 or Class 2 sound level meter?","Class 1 for environmental, permit and dispute work where precision is specified; Class 2 for occupational screening and general site checks. Always match the class your specification or permit requires."),
        ("What is Leq and why does it matter?","Leq is the energy-average sound level over a period, in dBA for most construction criteria. It represents total noise exposure better than spot readings and is what limits are usually written in."),
        ("Can I use a phone app for a noise survey?","For screening and comparisons, yes. For permits, complaints, exposure assessment or any challenged result, no: use a calibrated integrating meter with field calibration checks."),
        ("Do I need a calibrator?","Yes. An acoustic calibrator for before-and-after field checks, plus periodic laboratory calibration, is part of a defensible measurement system, not an optional accessory.")]),
]

ARTICLES += [
 dict(slug="how-to-choose-cordless-impact-driver", related=["best-cordless-drill-driver-site-diy", "best-utility-knives-construction"], cat="Site Tools", published="2026-12-24",
  title="How to Choose a Cordless Impact Driver for Site Work",
  desc="Compare cordless impact drivers by torque rating, speed and impact modes, 1/4-inch hex holder, brushless motor, LED, weight and battery platform, using manufacturer specifications.",
  intro="A cordless impact driver is built for driving screws and fasteners, not for precision drilling. Its hammer mechanism delivers rotational impacts when resistance rises, which helps drive long screws, structural fasteners and lag bolts with less reaction torque at the wrist than a drill-driver. That same mechanism makes torque figures, speed modes and bit choice more important than a single headline number. This guide explains the specifications that matter, using manufacturer information from Makita, DEWALT, Milwaukee and Bosch checked on 2026-12-24. Model names, included batteries and ratings vary by region, so always check the exact SKU before buying.",
  criteria=["Torque: read the exact label. Maximum torque, max tightening torque and fastening torque are measured under each brand's own conditions; do not treat them as identical or rank tools by converting units alone. Breakaway (nut-busting) torque is a different figure, mainly quoted for impact wrenches and hybrid driver/wrenches — Bosch lists no breakaway figure for the GDR 18V-210 C driver, while its GDX sibling with a 1/2-inch square drive lists 370 Nm breakaway. Never compare one tool's tightening torque with another's breakaway torque, and never use either as a substitute for a calibrated torque wrench where a specified tightening torque must be verified.",
   "Speed and impact rate: no-load RPM shows how fast the bit can spin; impacts per minute (IPM, also written bpm) shows how often the hammer strikes under load. Control at low speed matters for small screws, sheet metal and hardware. Where a figure is not stated on the official page, leave it as not stated rather than borrowing it from a retailer listing.",
   "Modes and trigger control: speed and torque modes cap output in steps and make a powerful driver usable on small fasteners. Look for a genuine low setting, not just a sensitive trigger, and check what each assist or self-tapping mode actually does in the manual — names differ by brand and region.",
   "1/4-inch hex holder and bits: confirm single-hand insert, bit ejection and whether short insert bits need a bit holder. Use impact-rated bits and sockets; standard screwdriver bits can shatter under impact loading.",
   "LED and size: LED placement matters in cabinets and ceiling voids, and a status indicator is not a work light. Head length and weight decide overhead comfort — always compare weight on the same basis, bare tool versus with battery, and with the battery size you will actually carry.",
   "Battery platform, bare tool or kit: a bare tool suits you only if you already own compatible batteries and a charger. Check battery capacity, charger voltage and plug type for your region, and whether connected features are included or sold separately."],
  picks=[
   dict(name="Makita TD001GZ (40V Max XGT)",
    best="XGT platform example with four capped speed ranges",
    specs="220 Nm max tightening torque (170/50/20 Nm lower ceilings) · 0-3,700 rpm / 0-4,400 ipm, 4 ranges · 1/4-in hex · LED not stated on opened page · 120 mm · 1.0 kg skin, 2.0 kg with BL4040 battery · battery/charger inclusion not stated on opened page",
    body="Makita Australia lists the TD001GZ at 220 Nm maximum tightening torque, with Hard, Medium and Soft ceilings of 170, 50 and 20 Nm — the Soft range (0-1,100 rpm and 0-1,100 ipm) is what protects small fasteners. Weight is stated on two bases, 1.0 kg skin and 2.0 kg with a BL4040 battery, so compare it against rivals only on the same basis. LED details and battery/charger inclusion were not stated on the opened specification page, so check the exact regional SKU before assuming either."),
   dict(name="DEWALT DCF845B (20V MAX XR)",
    best="Tool-only example with 3-LED work light",
    specs="1,825 in-lbs max torque · 3,400 RPM, 3-speed setting, variable-speed trigger · impact rate not stated on opened official page · 1/4-in holder · 3-LED work light · tool only, battery and charger sold separately · weight and length not stated on opened page",
    body="DEWALT labels the DCF845B figure as max torque — 1,825 in-lbs — which is not the same label as Makita's or Bosch's tightening torque, so do not rank it directly against them. The 3-LED work light and three speed settings suit cabinet and ceiling-void work. The impact rate, weight and length were not stated on the official page opened for this guide; they stay not stated here rather than being filled from a retailer listing."),
   dict(name="Milwaukee 2957-20 (M18 FUEL, ONE-KEY)",
    best="M18 example with self-tapping screw mode",
    specs="2,000 in-lbs torque (no qualifier stated) · 3,900 RPM · 0-4,400 ipm per official manual · 4-mode drive control incl. self-tapping mode · 1/4-in hex, single-hand insert · Tri-LED lighting · 4.47 in. long · 2.2 lb, weight basis not stated",
    body="Milwaukee lists the 2957-20 at 2,000 in-lbs of torque with no tightening or breakaway qualifier, so it cannot be ranked against labelled tightening figures from other brands. The 4-mode drive control includes a self-tapping screw mode that shuts the tool down when the fastener seats, intended to reduce damage in sheet metal. The 2.2 lb weight is listed without a stated basis — do not read it as a bare-tool weight."),
   dict(name="Bosch GDR 18V-210 C (18V Professional)",
    best="Compact 18V example with three torque levels",
    specs="210 Nm tightening torque (80/160/210 Nm levels) · 0-3,400 rpm / 0-2,200/3,300/4,100 bpm · 1/4-in hex · LED light, status indicator listed separately · 126 mm · 1.1 kg excluding battery · no breakaway figure listed for this driver",
    body="Bosch lists the GDR 18V-210 C at 210 Nm tightening torque with three capped levels of 80, 160 and 210 Nm, a status indicator and an LED light as separate items, and 1.1 kg excluding battery. The 370 Nm breakaway figure in Bosch's range belongs to the GDX sibling with a 1/2-inch square drive, not to this driver — never transfer it across. Check whether connected features need a separately sold module on your regional SKU.")],
  mistakes=["Comparing torque labels as if identical. Tightening, maximum and breakaway figures measure different things.",
   "Buying maximum power with no low mode. Small screws and sheet metal need a capped low setting.",
   "Using non-impact bits. Standard bits can break under impact loading; buy impact-rated accessories.",
   "Ignoring the platform. A bare tool is only economical with compatible batteries and charger already owned.",
   "Comparing bare weight with with-battery weight, or a weight whose basis is not stated. Check which battery, if any, is included in the figure.",
   "Assuming kit contents match across regions. Batteries, chargers, cases and connected modules vary by market.",
   "Using an impact driver as a drill or torque wrench. It does neither job properly; verify specified torques with a calibrated torque wrench."],
  faqs=[("Do I need an impact driver if I own a drill-driver?","For occasional screws, no. For repeated or heavy fastening — long screws, structural fixings, metal work — an impact driver is faster and easier on the wrist, while the drill-driver keeps the drilling and clutch-controlled work."),
        ("How much torque is enough?","For general site fastening, models in the class above are all capable; the usable low modes matter more than the headline maximum. Choose by platform, control and size first, then check the exact torque label on the model."),
        ("Can an impact driver remove lug nuts or seized bolts?","A 1/4-inch hex driver with a socket adapter is not an impact wrench. For wheel nuts and seized fixings, use a proper impact wrench with a square drive and impact sockets, and finish wheel nuts with a torque wrench to the vehicle specification."),
        ("Why do screws snap or heads strip?","Usually too much speed or torque for the fastener, a worn or wrong-size bit, or no pilot hole in hard material. Drop to the lowest mode, use a fresh impact-rated bit that fits fully, and pre-drill where the fastener manufacturer requires it.")]),
 dict(slug="how-to-choose-cordless-angle-grinder", related=["best-utility-knives-construction", "best-insulated-tools-electrical-work"], cat="Site Tools", published="2026-12-24",
  title="How to Choose a Cordless Angle Grinder for Site Work",
  desc="Compare cordless angle grinders by disc size, switch type, brake, kickback protection, guard adjustment and battery platform, using manufacturer specifications.",
  intro="A cordless angle grinder is one of the most useful cutting and grinding tools on site, but it is also one of the least forgiving. The right choice is not simply the model with the highest speed or the largest battery. Disc size, switch type, braking, kickback protection, guard design and the battery platform you already own all affect whether the tool suits the work. This guide explains the specifications that matter, using manufacturer information from Makita, DEWALT, Milwaukee and Bosch checked on 2026-12-24. Regional model names and included accessories vary, so always check the exact SKU before buying.",
  criteria=["Disc diameter and mounting: most site cordless grinders accept 115 mm (4-1/2 in.) or 125 mm (5 in.) discs. Check the mounting system too — threaded spindle (5/8 in.-11 in North America, M14 in many other markets) versus Bosch X-LOCK / Makita X-Lock snap-on. X-LOCK discs are not interchangeable with ordinary centre-hole discs merely because the diameter matches. The disc's maximum rated speed must be at least the grinder's maximum speed.",
   "Speed and variable-speed control: typical no-load speeds in this class range from about 8,500 to 9,000 rpm, and higher is not automatically better — the correct speed depends on disc type, diameter and material. Variable speed helps surface preparation and heat-sensitive work; fixed speed suits standard metal cutting and grinding with correctly rated discs.",
   "Paddle versus slide switch: a paddle switch is a dead-man control — release it and the motor stops. A lock-on slide switch reduces finger pressure on longer passes but keeps running until deliberately switched off. Site rules and the task risk assessment may dictate which type is permitted.",
   "Brake, kickback protection and anti-restart: an electric brake stops the disc faster after switch-off but is an aid, not permission to put the tool down immediately. Kickback or bind-up protection shuts the tool down on a pinch or stall; it reduces reaction forces but does not make kickback impossible. Anti-restart prevents unexpected starting when a battery is inserted with the switch already on.",
   "Guard adjustment and guard type: the guard must match the wheel and operation. A Type 27 guard for depressed-centre grinding wheels is not automatically correct for thin cut-off wheels; some tools use a separate Type 1 clip-on cutting guard. Check whether the cutting guard is in the box or sold separately, keep the side handle fitted, and never remove the guard to gain access.",
   "Dust, water and LED: sealed switches and dust screens do not make a grinder waterproof. Unless the manufacturer states an ingress-protection rating for the exact model, treat IP rating as not stated. None of the four official pages or manuals checked for this guide states an LED work light, so LED is not stated for all four — do not assume a work light is fitted.",
   "Battery platform, bare tool or kit: grinders draw sustained current, so small compact packs can mean short runtime and earlier thermal cut-out. Check the recommended battery capacity, and confirm exactly what the regional kit includes — batteries, charger, guards and switch types differ by market. Weight figures below use different bases and must not be ranked against each other."],
  picks=[
   dict(name="Makita GA044GZ02 (40V Max XGT)",
    best="Variable-speed X-Lock example, skin tool",
    specs="125 mm X-Lock · 3,000-8,500 rpm variable dial · paddle switch · electric brake, anti-restart, kickback shutdown · LED not stated · 2.3 kg skin, 3.3 kg with BL4040 battery · no battery/charger included; kit version is GA044GM202",
    body="Makita Australia lists the GA044GZ02 with a 3,000-8,500 rpm dial — the variable-speed option among these four as listed — plus electric brake, anti-restart and kickback shutdown. The GZ02 standard accessories do not include a battery or charger; the version with two 4.0 Ah batteries is the separate GA044GM202 kit, so do not read kit contents across suffixes. Weight is 2.3 kg skin and 3.3 kg with a BL4040 battery."),
   dict(name="DEWALT DCG413FB (20V MAX XR)",
    best="Paddle-switch example with Kickback Brake, tool only",
    specs="5 in. class; 4.5 in. Type 27 guard listed in the included-items text · speed not stated on opened official page · paddle switch, two-stage trigger · Kickback Brake, power-loss reset · LED not stated · weight not stated on opened official page · battery and charger sold separately",
    body="DEWALT describes the DCG413FB as a paddle-switch tool with a two-stage trigger, Kickback Brake and power-loss reset, with battery and charger sold separately. Note the guard discrepancy and keep it as published: the tool is in the 5 in. class while the listed guard is a 4.5 in. Type 27 — do not describe it as supplied with a 5 in. guard. Speed and weight were not stated on the opened official page, so they stay not stated here rather than being borrowed from a sibling model."),
   dict(name="Milwaukee 2880-20 (M18)",
    best="Manual-documented example with RAPIDSTOP brake",
    specs="4-1/2 / 5 in. discs · 8,500 rpm rated · paddle switch with lock-off · RAPIDSTOP braking · manual lists Type 27 guard and Type 1 clip-on guard (parts description, not a box-contents list) · LED not stated · weight: 3.1 lb bare / 5.5 lb with battery in third-party specification tables, not stated in the official manual",
    body="Milwaukee's manual for the 2880-20 describes RAPIDSTOP braking when the switch is released, while warning there may be a delay and that frequent brake misses require service. The manual lists a Type 27 guard and a Type 1 clip-on guard and warns not to use the Type 27 guard for cut-off operations — but a manual parts list is not proof both guards are in the box, so check the exact SKU. The 3.1/5.5 lb weight figures come from third-party tables with bare and with-battery bases; the official manual does not state weight or box contents."),
   dict(name="Bosch GWX18V-50PC (18V, GWX18V-50PCB14 kit)",
    best="X-LOCK kit example with 8 Ah battery included",
    specs="4-1/2-5 in. X-LOCK · 9,000 rpm fixed, no variable-speed control · no-lock-on paddle switch · X-Brake, KickBack Control, drop control, restart protection · tool-free adjustable guard, one wheel guard included, cutting guard listed only as a spare part · LED not stated · 6.6 lb listed on kit page, basis not stated · kit includes 8 Ah CORE18V battery, fast charger, side handle and bag",
    body="The current Bosch listing checked is the GWX18V-50PCB14 kit, which includes the GWX18V-50PC tool, one 8 Ah CORE18V battery, a fast charger, a Vibration Control side handle, a wheel guard and a bag — it must not be described as a bare tool with battery sold separately. Speed is a fixed 9,000 rpm, not variable. The 6.6 lb figure is listed without a stated basis, so it cannot be ranked against other tools' bare or with-battery weights, and a cutting guard is not included as standard.")],
  mistakes=["Buying by voltage alone. A higher-voltage platform does not guarantee the right disc system, guard or switch.",
   "Ignoring disc mounting. X-LOCK, M14 and 5/8 in.-11 accessories are not freely interchangeable.",
   "Assuming the correct guard is included. Check whether a cutting guard is in the box or sold separately, and match guard type to wheel type.",
   "Choosing a lock-on switch without checking site rules. Some employers require dead-man paddle switches.",
   "Using small batteries for sustained grinding. Runtime and thermal performance may disappoint.",
   "Treating dust resistance as waterproofing, or assuming an LED work light is fitted when the official page does not state one.",
   "Comparing regional kits and weight figures as if identical. Batteries, chargers, guards, switch types and weight bases differ by market and listing."],
  faqs=[("Is 125 mm better than 115 mm?","Not always. A 125 mm disc offers a little more depth and abrasive life, but 115 mm accessories may be easier to obtain and control. Guard and disc compatibility matter more than the small size difference."),
        ("Do I need variable speed?","Choose variable speed if you regularly use accessories or materials that require lower rpm. For standard metal cutting and grinding with correctly rated discs, a fixed-speed model may be entirely suitable."),
        ("Is a paddle switch safer than a slide switch?","A paddle switch stops the motor when released, which many sites prefer. A lock-on slide switch can reduce hand fatigue during longer passes but keeps running until switched off. Follow employer policy and the tool manual."),
        ("Can I use any disc that fits the spindle?","No. Diameter, bore, thickness, maximum rpm, material, wheel type and guard must all be correct. Physical fit alone does not make an accessory safe or approved.")]),
 dict(slug="how-to-choose-cordless-sds-plus-rotary-hammer", related=["best-wall-scanners-stud-finders-construction", "best-rebar-locators-cover-meters"], cat="Site Tools", published="2026-12-24",
  title="How to Choose a Cordless SDS-Plus Rotary Hammer for Site Work",
  desc="Compare cordless SDS-Plus rotary hammers by impact energy, drilling capacity, modes, dust extraction and battery platform, using manufacturer specifications.",
  intro="A cordless SDS-Plus rotary hammer is the tool for repeated anchor holes, conduit fixings and light chiselling in concrete and masonry where a combi drill slows down. This guide compares four current models — Makita GRH07M1W, DEWALT DCH273B, Milwaukee 2912-20 and Bosch GBH18V-28CN — on the figures manufacturers actually publish, checked on 2026-12-24. Where an official product page does not state a field, this guide leaves it as not stated rather than filling it from a retailer listing.",
  criteria=["Impact energy: read the label, not just the number. Of these four, only Bosch labels its figure EPTA (2.6 ft-lbs). Makita's 2.7 ft-lbs / 3.7 J, DEWALT's 2.1 J and Milwaukee's 2 ft-lbs carry no EPTA label, and Milwaukee publishes no joule figure — a converted joule value is an approximation, not an official rating. Do not rank the four by converting everything to joules, and do not mix in regional figures such as the European Bosch 3.3 J (EPTA 05/2016) listing.",
   "Drilling capacity: maximum concrete diameter is a ceiling, not an all-day working size. Check the optimum range where stated, and treat sustained large-diameter or core work as SDS-Max territory. Fields the official page does not list — optimum range, core-bit capacity — stay not stated.",
   "Modes: all four offer three mechanical modes (rotary hammer, hammer only, rotation only). App work modes such as Bosch Auto, Favorite and Soft are a second, different set of modes and may need a separately sold connectivity module.",
   "Dust extraction: silica control is where these kits differ most. Only the Makita includes its extractor as standard; the DEWALT, Milwaukee and Bosch extractors are matching accessories sold separately, and compliance claims that depend on them only hold when the extractor is actually fitted.",
   "LED and box contents: an LED work light is officially confirmed for the Makita and Bosch; the DEWALT and Milwaukee pages checked do not state one. Only the Makita kit here includes a battery and charger — the other three listings are bare tools. Runtime claims need their battery conditions attached.",
   "Weight basis: with-battery, bare and not-stated figures cannot be ranked against each other. Check the basis before judging overhead or ladder work."],
  picks=[
   dict(name="Makita GRH07M1W (40V max XGT)",
    best="Only example here with extractor, battery and charger in the box",
    specs="2.7 ft-lbs / 3.7 J, no EPTA label · 0-980 rpm, 0-5,000 bpm · concrete 1-1/8 in., optimum 3/16-3/4 in., core bit 2-9/16 in. · 3 modes · DX15 HEPA dust extractor included as standard · LED with own switch · kit includes 1x 40V max XGT 4.0Ah battery and rapid charger · 10 lb with battery fitted",
    body="For mostly 3/16-3/4 in. anchor holes with dust control built in, the Makita kit is the only one here that arrives with the DX15 HEPA extractor (listed for OSHA Table 1 work), battery and charger included — at the cost of joining the 40V max XGT platform and carrying a 10 lb with-battery tool. That weight is a with-battery figure, not a bare-tool weight. AWS wireless activation needs a separately bought transmitter."),
   dict(name="DEWALT DCH273B (20V MAX XR)",
    best="Bare-tool example for existing 20V MAX owners",
    specs="2.1 J, no EPTA label · 1 in. SDS-Plus headline capacity · 3 modes (drill, hammer drill, chip) · rpm, bpm, optimum range, core-bit capacity, LED and weight not stated on official product page · DWH303DH extractor sold separately · bare tool with side handle, depth rod and hook; battery and charger sold separately",
    body="DEWALT lists 2.1 J impact energy with no EPTA label and a 1 in. SDS-Plus capacity across three modes on a rotary dial. The official product page does not list rpm, bpm, an optimum drilling range, core-bit capacity, an LED work light or a weight, so those fields are not stated here. The DWH303DH on-board extractor is a matching accessory, not part of the standard bare-tool listing."),
   dict(name="Milwaukee 2912-20 (M18 FUEL)",
    best="Bare-tool example for existing M18 owners",
    specs="2 ft-lbs, no EPTA label and no official joule figure · 1,330 rpm, 4,800 bpm · 1 in. SDS-Plus capacity · 3 modes · optimum range, core-bit capacity, LED and weight not stated on official product page · 2912-DE HAMMERVAC extractor sold separately or as 2912-22DE kit · bare tool · 125-hole runtime claim assumes separately bought M18 HIGH OUTPUT XC6.0 battery",
    body="Milwaukee lists 2 ft-lbs impact energy with no EPTA label and no official joule figure; any joule number worked out from foot-pounds is a conversion approximation, not a rating. Optimum range, core-bit capacity, LED and weight are not stated on the official product page, and retailer weights are not official figures. The 125-hole runtime claim assumes a separately bought XC6.0 battery — attach that condition before comparing runtime."),
   dict(name="Bosch GBH18V-28CN (18V)",
    best="Only EPTA-labelled impact-energy figure of the four",
    specs="2.6 ft-lbs (EPTA) · 0-950 rpm, 0-4,220 bpm · concrete 1-1/8 in., steel 1/2 in., wood 1-1/4 in., thin-wall core bit 3 in. · 3 mechanical modes plus Auto/Favorite/Soft work modes via separately sold connectivity module · LED worklight listed · GDE18V-16 extractor sold separately · bare tool, battery and charger not included · 7.3 lb without battery",
    body="Bosch lists 2.6 ft-lbs explicitly labelled EPTA — the only EPTA-labelled figure of the four — so it still cannot be sorted against unlabelled figures as if the test basis were shared. A European 3.3 J figure belongs to a different regional listing and must not be mixed into this row. The LED worklight is confirmed, the GDE18V-16 extractor is a separate purchase, and the 7.3 lb weight is a bare-tool figure.")],
  mistakes=["Ranking impact energy by converting every figure to joules. Labels and test bases differ; only Bosch's figure here is EPTA-labelled.",
   "Borrowing a regional figure across listings, such as the European Bosch 3.3 J, or filling not-stated fields from retailer pages.",
   "Assuming dust extraction is included. Only the Makita kit here includes its extractor; the other three are separate purchases.",
   "Assuming a battery is included, or comparing runtime claims made with different separately bought batteries.",
   "Working all day at the maximum concrete diameter. The headline capacity is a ceiling; keep everyday holes inside the optimum range where stated.",
   "Comparing with-battery, bare and not-stated weights as if they were the same basis."],
  faqs=[("Can I compare impact energy across these four directly?","Only with the labels attached. Bosch's 2.6 ft-lbs is EPTA-labelled; Makita's 3.7 J, DEWALT's 2.1 J and Milwaukee's 2 ft-lbs carry no EPTA label on the pages checked, and Milwaukee publishes no joule figure. Sorting converted numbers would imply a common test basis the manufacturers have not stated."),
        ("Which one includes dust extraction?","Only the Makita GRH07M1W, with the DX15 HEPA unit as standard. The DEWALT DWH303DH, Milwaukee 2912-DE and Bosch GDE18V-16 are separate purchases."),
        ("Do they include a battery?","Only the Makita kit, with one 40V max XGT 4.0Ah battery and a rapid charger. The DEWALT DCH273B, Milwaukee 2912-20 and Bosch GBH18V-28CN listings here are bare tools. Runtime claims such as Milwaukee's 125 holes assume a specific separately bought battery."),
        ("Why are some weights missing?","Because the official product pages do not state them. Makita's 10 lb is with battery and Bosch's 7.3 lb is bare; DEWALT and Milwaukee weights are not stated on the pages checked, so no like-for-like weight ranking is possible from official figures alone.")]),
 dict(slug="how-to-choose-cordless-framing-nailer", related=["best-nail-guns-framing-finishing", "how-to-choose-cordless-brad-nailer"], cat="Site Tools", published="2026-12-24",
  title="How to Choose a Cordless Framing Nailer for Site Work",
  desc="Compare cordless framing nailers by collation angle, nail length and diameter, magazine capacity, depth adjustment, LED, battery platform, bare-tool or kit supply and weight.",
  intro="A cordless framing nailer drives 50-90 mm (2-3-1/2 in.) nails for stud walls, floor and roof framing, sheathing, subflooring, decking and general first-fix work, without a compressor, hose or gas cartridge. It does not remove the need for the correct nail specification: a framing nailer is only as compliant as the length, diameter, head type and collation it is loaded with. Choose first by collation angle and nail type, then by battery platform, magazine capacity, depth control and weight with the battery you will actually use. Specifications below are manufacturer figures checked on 2026-12-24; recheck the exact SKU and approved nail series before ordering.",
  criteria=["Collation angle, head type and nail supply: 21-degree plastic-collated full round head and 30-34-degree paper-collated clipped-head or offset round-head are different nail systems. Check local supply of lengths, diameters, finishes and head types, and whether your code or engineer's specification accepts clipped-head nails or requires full round head, before buying the tool. Paper collation leaves less debris but must be kept dry; plastic collation sheds fragments.",
   "Nail length and diameter: all four examples drive up to 90 mm (3-1/2 in.) nails. Diameter range is where systems differ — most 30-degree tools here specify 0.113-0.131 in. shanks. If your specification calls for 0.148 in. (3.8 mm) nails, verify the exact model accepts them; that diameter is typically a 21-degree full-round-head requirement.",
   "Magazine capacity and dry-fire protection: standard capacities are modest because framing strips are short, and angle choice affects reload frequency. Dry-fire lockout, a visible remaining-nail window and genuinely tool-free jam clearing matter more than a few nails of capacity. Extended magazines are sold separately where offered.",
   "Depth adjustment and actuation: overdriving can fail a sheathing inspection just as surely as underdriving, so test depth on offcuts of the same material stack. Sequential actuation suits precise placement and toe-nailing; contact/bump mode is faster for sheathing but increases double-fire risk. Follow site rules — some employers require sequential-only operation.",
   "LED: work light or indicator? A mode, battery or jam indicator tells you about the tool; a work light helps you see layout lines and stud edges. Do not describe an indicator LED as a work light, and mark the work light not stated where the official page does not state one.",
   "Battery platform, supply basis and weight: runtime claims need their battery conditions and are not a direct ranking across brands. Confirm bare tool versus kit contents by suffix, and compare weight only on the same basis — skin, tool only, with battery, or not stated. Add your battery before judging overhead, ladder or one-handed use."],
  picks=[
   dict(name="Makita BN001GZ (40V Max XGT)",
    best="30-34-degree clipped-head example, skin version",
    specs="30-34 degrees, clipped head (BN002G is the separate 20-22-degree round-head model) · 50-90 mm nails, 2.9-3.3 mm (0.113-0.131 in.) shanks · magazine 51-58 depending on strip · dial depth adjustment · single LED job light with preglow/afterglow · anti-dry-fire mechanism · skin version, battery and charger not listed as included · 4.6 kg skin, 5.6 kg with BL4040 battery (Makita Australia); manual net-weight range 5.3-6.5 kg across battery combinations",
    body="Makita's BN001GZ is a 30-34-degree clipped-head tool — do not confuse it with the BN002G, which is the separate 20-22-degree round-head model. Magazine capacity is stated as 51-58 depending on strip, depth adjusts by dial, and the single LED is a job light with preglow and afterglow. The BN001GZ listing is the skin version with no battery or charger listed as included. Weight needs its basis attached: 4.6 kg skin and 5.6 kg with a BL4040 battery on the Australian page, with a 5.3-6.5 kg manual range across battery combinations."),
   dict(name="DEWALT DCN930B (20V MAX XR)",
    best="30-degree paper-collated example, tool only",
    specs="30 degrees, paper collated, clipped/offset round head (manual) · 2-3-1/2 in. nails, 0.113-0.131 in. diameter (manual, not product page) · 55-nail standard magazine (manual); optional extended magazine holding two strips sold separately · depth adjustment wheel (manual) · LED indicator light for jam/stall indication, not a work light · tool only · 8.65 lb tool only · runtime claim conditioned on separately sold DCB205 5 Ah battery",
    body="DEWALT's DCN930B is a 30-degree paper-collated tool-only listing. Nail diameter, head type, the 55-nail magazine and the depth wheel come from the manual rather than the product page, so confirm them for the exact SKU. The LED is an indicator light for jam/stall indication — it is not a work light and must not be described as one. The optional extended magazine is sold separately, weight is 8.65 lb tool only, and the area-per-charge runtime claim assumes a DCB205 5 Ah battery sold separately under DEWALT's stated nail counts."),
   dict(name="Milwaukee 2745-20 (M18 FUEL)",
    best="30-degree paper-collated example, bare tool",
    specs="30 degrees, paper collated, clipped/offset round-head nails (Milwaukee official page wording: full round head) · 2-3-1/2 in. nails, 0.113-0.131 in. diameter (launch specification) · 51-nail magazine (manual); extended magazine accessory · sequential and contact modes · dry-fire lockout · LED work light and tool-free depth adjustment stated in launch specification, not product-page body · bare tool; 2745-21 kit adds XC5.0 battery, charger, rafter hook, no-mar tip and bag · weight not stated on official product page opened",
    body="Milwaukee's 2745-20 drives 30-degree paper-collated clipped/offset round-head nails, even though the official page wording says full round head — keep both statements attached and do not confuse it with 21-degree plastic-collated full-round systems. Magazine capacity comes from the manual, and the LED work light and tool-free depth adjustment from launch specification rather than the product-page body. The 2745-20 is the bare tool; the 2745-21 kit is the version with battery and charger. Weight is not stated on the official product page opened, so no retailer figure is borrowed here."),
   dict(name="Bosch EXPERT EXNH18V-90MRN (18V AMPShare)",
    best="21-degree plastic-collated full round head example",
    specs="21 degrees (manual range 20-22 degrees), plastic collated, R/full round head — not the 30-34-degree paper-collated EXNH18V-90MD · 2-3-1/2 in. nails, 0.113-0.131 in. diameter (manual) · 37-nail magazine; 65 with extended magazine sold separately (manual) · stepless thumb-wheel depth adjustment · status LED indicators only, work light not stated · listing includes nailer, belt clip and no-mar pad, no battery or charger listed · weight not stated (unit unconfirmed in official page extraction)",
    body="Bosch's EXNH18V-90MRN is the 21-degree plastic-collated R/full round head model — never mix its specification with the 30-34-degree paper-collated EXNH18V-90MD. The standard magazine holds 37 nails, with 65 only via the extended magazine sold separately. The LED provision is status indication; a work light is not stated. The listing includes the nailer, belt clip and no-mar pad with no battery or charger listed, and weight stays not stated until the unit is verified from the official specification.")],
  mistakes=["Buying the tool before checking local nail supply for its angle, collation and head type.",
   "Assuming clipped-head nails satisfy a specification that requires full round head.",
   "Assuming a 30-degree tool accepts 0.148 in. diameter nails without checking the manual.",
   "Comparing skin weight with with-battery weight, or borrowing an unstated weight from a retailer listing.",
   "Assuming a bare-tool listing includes battery, charger, case and extended magazine.",
   "Mistaking mode, battery or jam indicator LEDs for a work light, or assuming an unstated LED is fitted.",
   "Setting depth on softwood, then overdriving sheathing or underdriving LVL without a test on the same material stack.",
   "Comparing nails-per-charge or area-per-charge claims made with different batteries and nail schedules."],
  faqs=[("21-degree or 30-degree framing nailer?","Choose 21-degree plastic-collated for full round head nails and code specifications that require them, accepting fewer nails per strip and plastic debris. Choose 30-34-degree paper-collated for a more compact magazine, more nails per strip and less debris, provided clipped or offset round heads satisfy your specification and local supply is good."),
        ("What nail length and diameter do I need?","Match the fixing schedule first: length, diameter, head type and finish are usually specified for structural work. Most cordless framers cover 50-90 mm nails at 0.113-0.131 in. diameter; if the schedule calls for 0.148 in. nails, verify the exact model accepts them before buying."),
        ("Bare tool or kit?","Bare tool suits an existing battery platform with suitable large packs. A kit suits a new platform, but confirm battery size, charger, case or bag, hooks, no-mar tip and any extended magazine are actually included."),
        ("Do I need an extended magazine?","For sheathing, subflooring and long wall runs, yes if it does not stop the tool fitting between studs. For intermittent framing and repairs, the standard magazine keeps the tool shorter and lighter.")]),
 dict(slug="how-to-choose-cordless-brad-nailer", related=["best-nail-guns-framing-finishing", "how-to-choose-cordless-framing-nailer"], cat="Site Tools", published="2026-12-24",
  title="How to Choose a Cordless Brad Nailer for Site Work",
  desc="Compare cordless brad nailers by 18-gauge brad length, magazine capacity, depth adjustment, LED work light, battery platform, bare-tool or kit supply and weight.",
  intro="A cordless brad nailer drives 18-gauge brads for skirting, architrave, casing, decorative moulding, cabinet trim, shoe moulding and light panel work, without a compressor, hose or gas cartridge. It is not a substitute for a finish nailer, framing nailer or screws where holding power or a specified fixing schedule matters. Choose first by brad length and battery platform, then by depth control, nose visibility, dry-fire protection and weight with the battery you will actually use. Specifications below are manufacturer figures checked on 2026-12-24; contents vary by suffix and country, so recheck the exact SKU before ordering.",
  criteria=["Brad gauge, length and collation: all four examples use 18-gauge brads. Length range is the first real difference — Makita's maximum is 50 mm (2 in.) while the other three state 5/8-2-1/8 in. (about 16-54 mm); do not round Makita's maximum up to match. Minimum length matters for thin bead and returns. Confirm collation angle and strip type for the exact magazine; do not assume every 18-gauge strip fits every tool.",
   "Magazine capacity and dry-fire protection: capacity differs little here, so a visible reload indicator and dry-fire lockout matter more — dry firing can mark finished trim and leave a joint apparently fixed when no brad was driven. Where the official product page does not state capacity, it stays not stated rather than being borrowed from a retailer.",
   "Depth adjustment and nose design: depth decides whether the brad head sits just below the surface, stands proud, or blows through thin material. Test on offcuts of the same material, trim thickness and brad length, with the non-marring tip fitted. A slim nose and clear sight line help place brads close to edges and inside profiles.",
   "LED: work light or diagnostic? A diagnostic or low-battery indicator tells you about the tool; a work light helps you see the pencil line inside cabinets and stairwells. Some models combine illumination and diagnostics in one LED system — do not describe that as two independent lights.",
   "Battery platform, supply basis and weight: a compact battery usually gives better balance than a large pack on a brad nailer. Runtime claims need their battery conditions and are not a direct ranking. Confirm bare tool versus kit contents by suffix, and compare weight only on the same basis — with-battery combinations, basis not stated, or not stated at all. Do not rank these four by weight."],
  picks=[
   dict(name="Makita DBN501 (18V LXT)",
    best="Example with 50 mm maximum brad length — shorter than the other three",
    specs="18Ga brads, 15-50 mm in listed steps (maximum 50 mm / 2 in., not 54 mm) · 110-nail magazine · depth adjuster with 8.0 mm adjustment range (manual) · work lamp separate from power/mode indicator · DBN501Z bare tool; kit contents vary by region and suffix · 2.7-3.0 kg net weight including lightest and heaviest specified battery combinations, not a bare-tool weight",
    body="Makita's DBN501 manual lists brad lengths from 15 to 50 mm, so its maximum is 50 mm / 2 in. — shorter than the 54 mm / 2-1/8 in. stated by the other three, and it must not be rounded up to match them. The magazine holds 110 nails, the depth adjuster has an 8.0 mm range, and the work lamp is separate from the power/mode indicator. The 2.7-3.0 kg figure includes battery combinations, so it is not a bare-tool weight."),
   dict(name="DEWALT DCN680B (20V MAX XR)",
    best="Tool-only example with combined illumination/diagnostic LED",
    specs="18Ga brads, 5/8-2-1/8 in. · magazine capacity not stated on official product page · tool-free depth adjustment · multi-functional LED combining workspace illumination and tool diagnostics (one system, not two independent lights) · low-nail lockout, tool-free jam release, stall-release lever, micro nose · tool only; DCN680D1 kit adds 2.0 Ah battery and charger · weight not stated on official product page",
    body="DEWALT lists one multi-functional LED system for both workspace illumination and tool diagnostics on the DCN680B — do not split it into two independent lights. Magazine capacity and weight were not stated on the official product page opened for this guide, so both stay not stated here rather than being borrowed from retailer listings. The DCN680B is tool only; the DCN680D1 is the kit version with battery and charger."),
   dict(name="Milwaukee 2746-20 (M18 FUEL)",
    best="Bare-tool example with 110-nail magazine",
    specs="18Ga / 1.2 mm brads, 5/8-2-1/8 in., 0-degree collation (manual) · 110-nail magazine · depth selector (manual) · LED work light separate from power, battery and actuation indicators · dry-fire lockout in launch specification · bare tool; 2746-21CT kit adds 2.0 compact battery, charger and contractor bag · weight not stated in official product page or manual opened · 1,500 nails per charge claim on REDLITHIUM 2.0 compact battery",
    body="Milwaukee's 2746-20 holds 110 brads, specifies 0-degree collation in the manual, and lists an LED work light separate from its power, battery and actuation indicators. Weight is not stated in the official product page or manual opened, so no retailer figure is used here. The 2746-20 is the bare tool and the 2746-21CT is the kit; the 1,500 nails-per-charge claim is tied to a REDLITHIUM 2.0 compact battery and unstated material, so it is not a ranking against other brands' claims."),
   dict(name="Bosch GNH18V-18MN (18V)",
    best="Example with 105-nail magazine and double LED work light",
    specs="18Ga brads, 5/8-2-1/8 in. · 105-nail magazine (not 110) · ergonomic thumb wheel, stepless depth adjustment · double LED work light separate from service alerts · dry-fire lockout when five nails remain · tool-free jam clearing · MN listing is nailer only; GNH18V-18MB12 kit includes BAT612 2 Ah battery and GAL18V-40 charger · 6.6 lb, basis not stated · up to 2,000 nails per charge claim with CORE18V 4 Ah battery sold separately",
    body="Bosch states a 105-nail magazine for the GNH18V-18MN — not the 110 of the Makita and Milwaukee — with dry-fire lockout when five nails remain and a double LED work light separate from the service alerts. The MN listing is the nailer only; the MB12 kit is the version with battery and charger. The 6.6 lb weight is listed without a stated basis, so it cannot be ranked as a bare-tool weight, and the 2,000 nails-per-charge claim assumes a CORE18V 4 Ah battery sold separately.")],
  mistakes=["Using 18-gauge brads where a finish nail or screw is needed for holding power.",
   "Buying by maximum brad length without checking the shortest length, local strip supply — or rounding a 50 mm maximum up to 54 mm.",
   "Assuming all 18-gauge strips have the correct collation angle and head form for every magazine.",
   "Mistaking a diagnostic LED for a work light, splitting a combined LED system into two lights, or assuming an unstated LED is fitted.",
   "Comparing net weight, bare-tool weight, with-battery weight and basis-not-stated weight as if equal.",
   "Assuming a bare-tool listing includes battery, charger, case and spare nose tips.",
   "Setting depth on softwood, then using the same setting on hardwood or prefinished MDF without a test.",
   "Comparing nails-per-charge claims made with different battery sizes and materials."],
  faqs=[("What brad length do I need?","Choose a brad long enough to pass through the trim and bite into the substrate, but not so long that it exits the back or side. For thin bead and returns, the shortest available lengths matter as much as the maximum."),
        ("Can a brad nailer replace a finish nailer?","No. An 18-gauge brad leaves a smaller hole but has less holding power than a 16- or 15-gauge finish nail. Use the heavier nailer for jambs, heavier casing and crown that must be pulled tight."),
        ("Bare tool or kit?","Bare tool suits an existing battery platform. A kit suits a new platform, but confirm battery size, charger, case or bag, brads and spare nose tips are actually included."),
        ("Do I need dry-fire lockout?","It is strongly worth having on finished work. It reduces blank-firing marks and tells you to reload before a joint is left unfixed.")]),
]

ARTICLES += [
 dict(slug="how-to-choose-cordless-finish-nailer", related=["how-to-choose-cordless-brad-nailer", "how-to-choose-cordless-framing-nailer", "best-nail-guns-framing-finishing"], cat="Site Tools", published="2026-12-24",
  title="How to Choose a Cordless Finish Nailer for Site Work",
  desc="Compare cordless finish nailers by 15- and 16-gauge nails, collation angle, nail length, magazine capacity, depth adjustment, LED, battery supply and weight.",
  intro="A cordless finish nailer drives 15- or 16-gauge nails for skirting, architrave, door and window casing, crown moulding, jambs, stair trim and heavier cabinet work, without a compressor, hose or gas cartridge. That freedom matters in finished rooms, on snagging work and when moving between plots. It does not make the tool a substitute for a framing nailer or screws where a specified structural fixing schedule applies. Choose first by gauge, collation angle and nail length, then by battery platform, depth control, nose visibility and weight with the battery you will actually use, using manufacturer specifications checked on 2026-12-24.",
  criteria=["15-gauge or 16-gauge: gauge runs backwards, so 15-gauge nails are thicker, generally hold heavier jambs, casing and crown tighter, leave a larger hole and use DA-style angled nails (Milwaukee specifies DA-style compatibility for its 15-gauge 2839-20, kept separate from the 16-gauge table below). 16-gauge is the common all-round choice for skirting, architrave and casing. Do not assume 15- and 16-gauge strips, or straight and angled strips, are interchangeable.",
   "Collation angle: Makita, Milwaukee and Bosch state 20 degrees for the angled 16-gauge models below. DEWALT's official DCN660B page opened for this guide says angled without stating the degree in the extracted product details, so that degree is Not stated here; confirm the exact strip specification before ordering nails, and check local strip supply in the lengths and finishes you need.",
   "Nail length and magazine: Makita states 32-64 mm; DEWALT, Milwaukee and Bosch state 1-1/4 to 2-1/2 in. Makita and Milwaukee state 110-nail magazines, Bosch 105; DEWALT's official page opened does not state magazine capacity, so it stays Not stated. Dry-fire protection matters more than five extra nails: Makita locks the contact arm with the last 6-9 nails remaining, Bosch stops when five remain.",
   "Depth adjustment and nose: Makita uses a dial at the top of the nose, DEWALT and Milwaukee list tool-free depth adjustment, Bosch a thumb wheel for stepless changes. Test depth on offcuts of the same material, trim thickness and nail length, with any non-marring nose tip fitted. Sequential actuation suits precise placement; contact mode is faster but risks an unintended second firing. Remove the battery before clearing a jam.",
   "LED: work light or diagnostic. Makita lists a single LED job light with preglow and afterglow, DEWALT multi-functional LEDs for illumination and diagnostics combined (not split into separate lights), Milwaukee an LED work light, and Bosch a double LED work light with service alerts kept separate as indicators, not work lighting.",
   "Battery, supply and weight: runtime claims keep their conditions and are not ranked (Makita over 1,000 shots on 6.0 Ah, Milwaukee up to 800 on CP2.0, Bosch up to 1,600 with a CORE18V 4 Ah sold separately). Supply differs by suffix: DEWALT DCN660B tool only versus DCN660D1 kit, Milwaukee 2841-20 bare versus 2841-21CT kit, Bosch GNH18V-16MAN nailer only versus GNH18V-16MAB12 kit, and Makita's booklet lists hook and two nose adaptors with no battery or charger in that list. Compare weight on the same basis only."],
  picks=[
   dict(name="Makita DBN610Z (18V LXT)",
    best="16Ga angled example with stated skin and with-battery weights",
    specs="16Ga, 20-degree collation, 32-64 mm nails · 110-nail magazine, dry-fire lockout at last 6-9 nails · depth dial at top of nose · single LED job light with preglow/afterglow · standard accessories listed: hook and two nose adaptors, no battery/charger in that list, contents vary by suffix · 2.7 kg skin, 3.3 kg with BL1860B battery",
    body="Makita states 20-degree collation, 32-64 mm nail length and a 110-nail magazine, with the contact arm locking when the last 6-9 nails remain. Weight is given on two bases, 2.7 kg skin and 3.3 kg with a BL1860B battery, so compare it only against the same basis. The information booklet lists a hook and two nose adaptors as standard accessories with no battery or charger in that list; contents vary by suffix and country, so confirm battery, charger and case before comparing listings."),
   dict(name="DEWALT DCN660B (20V MAX XR)",
    best="Tool-only example; angle degree and magazine not stated on official page opened",
    specs="16Ga angled, collation degree Not stated on official page opened · 1-1/4 to 2-1/2 in. nails · magazine capacity Not stated on official page opened · tool-free depth adjustment · multi-functional LEDs for workspace illumination and diagnostics combined · tool only, battery and charger sold separately; DCN660D1 kit adds 2.0 Ah battery, charger and kit box · weight Not stated on page opened",
    body="DEWALT's official DCN660B page opened for this guide says angled without stating the degree, and does not state magazine capacity or weight, so those fields stay Not stated here rather than being borrowed from retailer listings. The multi-functional LEDs cover illumination and diagnostics together and should not be split into separate work and diagnostic lights. The B suffix is tool only; the D1 kit is the version with battery, charger and box."),
   dict(name="Milwaukee 2841-20 / 2841-21CT (M18 FUEL)",
    best="16Ga example with 110-nail magazine; 15Ga 2839-20 kept separate",
    specs="16Ga / 1.6 mm, 20-degree collation, 1-1/4 to 2-1/2 in. nails · 110-nail magazine · tool-free depth adjustment · LED work light · 2841-20 bare tool in manual; 2841-21CT kit adds CP2.0 battery, multi-voltage charger and contractor bag · weight Not stated in sources opened · separate 15Ga model 2839-20 uses DA-style nails, 110 magazine, LED work light",
    body="Milwaukee's 16-gauge 2841 states 20-degree collation and a 110-nail magazine with tool-free depth adjustment and an LED work light. The 2841-20 is the bare-tool catalogue number in its manual and the 2841-21CT is the kit; weight was not stated in the sources opened, so it is not estimated. Do not confuse it with Milwaukee's separate 15-gauge 2839-20, which uses thicker DA-style nails for heavier trim and leaves a larger hole."),
   dict(name="Bosch GNH18V-16MAN (18V)",
    best="Example with 105-nail magazine and double LED work light",
    specs="16Ga, 20-degree collation, 1-1/4 to 2-1/2 in. nails · 105-nail magazine, dry-fire stop when five remain · thumb wheel, stepless depth adjustment · double LED work light separate from service alerts · MAN listing is nailer only; GNH18V-16MAB12 kit includes 2 Ah battery and charger · 6.6 lb, weight basis not stated on page opened",
    body="Bosch states a 105-nail magazine (not 110), stepless thumb-wheel depth adjustment and a double LED that illuminates the work area, with service alerts delivered separately as indicators. The MAN listing includes the nailer only, while the MAB12 kit includes a 2 Ah battery and charger, so the two suffixes must not be compared as the same supply. The 6.6 lb weight is listed without a clearly stated battery basis, so it cannot be ranked as a bare-tool weight.")],
  mistakes=["Choosing 15-gauge for holding power without accepting the larger hole and DA-style nail supply.",
   "Assuming angled, straight, 15-gauge and 16-gauge strips are interchangeable, or assuming an unstated collation degree.",
   "Buying by maximum nail length without checking the shortest length and local strip supply.",
   "Mistaking a diagnostic LED for a work light, splitting a combined LED system, or assuming an unstated specification is fitted.",
   "Comparing skin weight, bare-tool weight, with-battery weight and basis-not-stated weight as if equal.",
   "Assuming a bare-tool listing includes battery, charger, case and spare nose tips.",
   "Setting depth on softwood, then using the same setting on hardwood or prefinished MDF without a test.",
   "Comparing nails-per-charge claims made with different battery sizes and materials."],
  faqs=[("Should I buy 15-gauge or 16-gauge?","Choose 16-gauge for general skirting, architrave and casing where hole size matters. Choose 15-gauge where heavier trim must be pulled tight and the larger hole and DA-style nails are acceptable."),
        ("What nail length do I need?","Choose a nail long enough to pass through the trim and bite into the substrate, but not so long that it exits the back or side. For thin returns, the shortest available lengths matter as much as the maximum."),
        ("Bare tool or kit?","Bare tool suits an existing battery platform. A kit suits a new platform, but confirm battery size, charger, case or bag, nails and spare nose tips are actually included."),
        ("Do I need dry-fire lockout?","It is strongly worth having on finished work. It reduces blank-firing marks and tells you to reload before a joint is left unfixed.")]),
 dict(slug="how-to-choose-cordless-mitre-saw", related=["best-circular-saws-construction", "best-reciprocating-saws-demolition", "best-dust-extractors-vacuums-construction"], cat="Site Tools", published="2026-12-24",
  title="How to Choose a Cordless Mitre Saw for Site Work",
  desc="Compare cordless mitre saws by blade size, arbor, mitre and bevel range, cutting capacity, cut-line system, battery platform and weight basis.",
  intro="A cordless mitre saw is bought on four things: the largest board it can crosscut at 90 degrees and at 45 degrees, whether it bevels one way or both, how the cut line is shown, and which battery platform you already own. Blade diameter alone does not settle capacity, because slide travel, fence height and head geometry differ between models with the same blade. The four saws below span three blade classes, so read the capacity figures, not just the blade size. Specifications are manufacturer figures checked on 2026-12-24.",
  criteria=["Blade diameter and arbor: check both before buying blades. Makita's manual lists the LS002G hole diameter as country specific (15.88 mm / 5/8 in., 25.4 mm or 30 mm by market); Bosch lists 30 mm bore on one version and 25.4 mm on another; DEWALT DCS361B and Milwaukee 2734-20 use 5/8 in. arbors in North American specification. A blade bought for one regional version may not fit another.",
   "Mitre and bevel range: Makita mitres 60 degrees both ways and bevels 48 both ways; Milwaukee mitres 50 left / 60 right and bevels 48 both ways per its manual; DEWALT mitres 48 both ways but bevels left only to 48, with no right bevel. Bosch product page lists 48 degrees mitre and 47 bevel both ways, while one Bosch manual edition states mitre -52 to +60 degrees; that discrepancy is preserved, not merged, so confirm the exact article number before relying on cuts beyond 48 degrees.",
   "Cutting capacity is height x width at a stated angle: flat crosscut, vertical baseboard and nested crown figures are different measures and must not be substituted for one another. Read capacity at 90 degrees, at 45-degree mitre and at bevel together.",
   "Cut-line system: Makita, DEWALT (XPS) and Milwaukee use an LED shadow line or cut-line indicator that follows the fitted blade; Bosch uses dual laser lines that need alignment checks after blade changes or knocks. A shadow line or laser is not a general work light: Milwaukee's separate area work light is Not stated in the manual material opened, and Bosch's LED work light is Not stated on the product page opened.",
   "Battery, supply and runtime conditions: the exact suffixes below are skin, tool-only or bare tool, with kit suffixes sold separately. Runtime claims keep their battery and material conditions (Milwaukee up to 400 cuts tied to an 8.0 battery not included; DEWALT 183 cuts of 2x4 pine tied to a 4.0 Ah pack in launch material, battery not named on the current page) and are not ranked across brands.",
   "Weight basis differs (skin, with battery, manual figure, basis not stated), so this guide does not rank the four by weight. Check all-in carry weight with your battery and stand. Dust bags and ports are fitted, but no comparable extraction percentage is stated across the four makers, so none is quoted."],
  picks=[
   dict(name="Makita LS002GZ (40V Max XGT)",
    best="216 mm sliding compound example, widest mitre range here",
    specs="216 mm (8-1/2 in.) blade · arbor country specific 15.88 / 25.4 / 30 mm per manual · mitre 60 L / 60 R, bevel 48 L / 48 R · capacity 70 x 312 mm at 90 degrees, 70 x 220 mm at 45-degree mitre, 50 x 312 mm left bevel, 30 x 312 mm right bevel · LED shadow cutting line · skin version, kits add batteries/charger · 15.3 kg skin, 16.0 kg with battery (AU listing); manual net 16.4-17.0 kg by battery combination",
    body="The LS002GZ is a 216 mm sliding compound saw with 60-degree mitre both ways and 48-degree bevel both ways. Its manual makes the arbor country specific, so the suffix on the box matters more than the model family name when buying blades. The LED lamp casts a calibration-free shadow cutting line. LS002GZ is the skin version; kit listings add batteries and charger, and AWS extraction needs the optional wireless unit and compatible vacuum depending on suffix."),
   dict(name="DEWALT DCS361B (20V MAX)",
    best="Smallest blade class here; bevels left only",
    specs="7-1/4 in. (184 mm) blade, 5/8 in. arbor · mitre 48 L / 48 R · bevel left only to 48 degrees, no right bevel · capacity 2x8 laid flat, 3-1/2 in. baseboard vertical, 3-5/8 in. nested crown · XPS LED shadow line, also flashes as battery fault warning · tool only, DCS361M1 is the kit · 30 lb tool weight; launch material quoted 31.6 lb with battery, a different basis",
    body="The DCS361B suits trim and flooring within its stated capacities and is the easiest class to carry, but it bevels left only, so some cuts mean flipping the workpiece. Its XPS system is an LED shadow line, not general bench lighting. DCS361B is tool only with battery and charger sold separately, and its 30 lb tool weight must not be compared directly with with-battery figures from other makers."),
   dict(name="Milwaukee 2734-20 (M18 FUEL)",
    best="10 in. dual-bevel sliding compound example",
    specs="10 in. (254 mm) blade, 5/8 in. arbor · mitre 50 L / 60 R, bevel 48 L / 48 R per manual · capacity 2x12 laid flat at 90 degrees, 5-3/4 in. baseboard vertical, 5-1/4 in. nested crown · cut-line indicator confirmed in manual; separate area work light Not stated in manual material opened · tool only · 45 lb in manual · up-to-400-cuts claim tied to M18 HIGH OUTPUT 8.0 battery not included",
    body="Milwaukee's 2734-20 is a 10 in. dual-bevel sliding compound saw rated for a 2x12 laid flat, with vertical baseboard and nested crown figures stated separately. The manual confirms a cut-line indicator; a separate area work light is not stated in the manual material opened, so none is claimed here. It is tool only, and the cuts-per-charge claim depends on an 8.0 battery that is not included."),
   dict(name="Bosch GCM 18V-254 D (18V Professional BITURBO)",
    best="254 mm example with tallest straight capacity here; dual laser lines",
    specs="254 mm blade · bore 30 mm or 25.4 mm by version · product page mitre 48 L / 48 R, bevel 47 L / 47 R; one manual edition states mitre -52 to +60 degrees, discrepancy preserved not merged · capacity 90 x 305 mm at 0 degrees, 90 x 215 mm at 45-degree mitre, 55 x 305 mm at 45-degree bevel · dual laser lines; LED work light Not stated on product page opened · bare tool in listings checked · 17.7 kg, weight basis not stated",
    body="Bosch lists the tallest straight capacity here at 90 x 305 mm, with dual laser lines either side of the blade instead of a shadow line, so alignment needs checking after blade changes or knocks. Bore is 30 mm or 25.4 mm depending on version. The mitre-range discrepancy between the product page and one manual edition is kept visible rather than merged: confirm the exact article number before relying on cuts beyond 48 degrees. Weight basis is not stated, so it is not ranked against skin or with-battery figures.")],
  mistakes=["Buying by blade diameter alone and finding the crosscut width short at 45 degrees.",
   "Assuming the arbor from another country's listing of the same model.",
   "Treating a laser or shadow line as a work light, or claiming an LED work light the maker does not state.",
   "Comparing weight figures with different bases, or nested crown, vertical base and flat crosscut capacities as if equal.",
   "Quoting cuts-per-charge without the battery and material conditions.",
   "Assuming a stand fits because both are called universal.",
   "Relying on the Bosch mitre range beyond 48 degrees without confirming the exact article number."],
  faqs=[("Which size suits trim work?","The 7-1/4 in. DEWALT class covers baseboard, crown and flooring within its stated capacities and is the easiest to carry, but it bevels left only."),
        ("Which suits wide boards?","The 254 mm Bosch and Milwaukee class, checking height x width at your working angle rather than blade diameter alone."),
        ("Is a shadow line better than a laser?","A shadow line follows the fitted blade and kerf and needs no calibration; lasers can be bright but need alignment checks after blade changes or knocks."),
        ("Do batteries come in the box?","For the exact suffixes above, no: LS002GZ, DCS361B, 2734-20 and the Bosch bare listing are tool only, with kit suffixes sold separately.")]),
 dict(slug="how-to-choose-cordless-table-saw", related=["best-circular-saws-construction", "best-dust-extractors-vacuums-construction"], cat="Site Tools", published="2026-12-24",
  title="How to Choose a Cordless Table Saw for Site Work",
  desc="Compare cordless table saws by rip capacity, cutting depth, blade size, fence system, battery platform and weight basis, checked 2026-12-24.",
  intro="A cordless table saw earns its place when repeatable rip cuts matter more than portability alone: sheet goods, flooring, trim and framing lumber all benefit from a fence that stays parallel. The four models below are not four equivalents. Three are dedicated jobsite table saws; the Makita LH001GZ is a mitre/table combination tool whose table mode is far more limited, and it is included only with that distinction stated plainly. Manufacturer figures were checked on 2026-12-24, with conflicting sources preserved rather than merged.",
  criteria=["Rip capacity and depth together: around 610-635 mm (24-25 in.) right of blade covers halving a 4x8 sheet with support; less means breaking sheets down another way first. Depth at 90 degrees decides stock thickness in one pass and depth at 45 degrees is always less, so a wide rip capacity with shallow depth still cannot cut thick stock.",
   "Fence, blade and bore: a rack-and-pinion fence that locks parallel at both ends is worth more than headline motor speed. Cordless blades are typically 210-216 mm (8-1/4 in. class), but bore differs by region (5/8 in., 25.4 mm or 30 mm), so blades are not automatically interchangeable between markets; check the exact article number.",
   "Combination tool warning: the Makita LH001GZ table mode maximum cutting capacity is 40 mm, enough for thin stock and trim, not sheet goods or thick framing lumber. It must not be read as dedicated table-saw capacity, and its mitre-mode figures are a different measure.",
   "Conflicting figures stay visible: DEWALT US page copy stating 5,150 rpm and a 6-1/2 in. blade conflicts with its manual and regional pages and is not used here; Milwaukee speed is stated as 5,800 rpm on the product page and 6,300 rpm in specification listings; weight sources conflict for Makita and DEWALT. The manual supplied with the exact regional SKU controls.",
   "Battery and runtime conditions: these saws draw heavily. Where a maker states cuts or linear feet per charge, keep the named battery, material and blade condition attached (Milwaukee up to 600 linear feet per charge must be read with its condition) and do not rank runtime across brands.",
   "LED and supply basis: only the Makita lists a built-in LED light illuminating the cutting line; LED work light is Not stated for the DEWALT, Milwaukee and Bosch on the official material opened. Bare, tool-only and kit suffixes differ, and Bosch supply is variant-specific, so the model name alone does not tell you what is in the box. Weight bases differ and are not ranked."],
  picks=[
   dict(name="Makita LH001GZ (40V Max XGT)",
    best="Mitre/table combination tool, not a dedicated table saw",
    specs="260 mm (10-1/4 in.) blade, 30 mm bore on page opened · table-mode maximum cutting capacity 40 mm; dedicated rip capacity Not stated · mitre mode up to 69 x 130 mm or 93 x 95 mm at 0 degrees, mitre 45 L / 52 R, bevel 45 L · 4,300 rpm · built-in LED light stated · equipment list includes rip fence, push stick, blade cover, hex wrench, ring set plate, vertical vise holder, dust bag; battery/charger inclusion Not stated in that list · weight conflicts: 12.5 kg tool only on one official page, 14.1 kg skin on regional sheet, 14.8-16.0 kg net incl. battery combinations in manual",
    body="The LH001GZ is a table-top mitre saw that also works in a limited table-saw mode using its top table and rip fence. Its 40 mm table-mode height suits thin stock and trim only; it is not a sheet-goods table saw and must not be compared as one. Weight figures conflict by source and basis and are not merged here, and battery/charger inclusion was not stated in the equipment list opened, so check the exact regional SKU before assuming a kit."),
   dict(name="DEWALT DCS7485 (FLEXVOLT 60V Max / 54V)",
    best="Dedicated 210 mm jobsite table saw example",
    specs="210 mm (8-1/4 in.) blade, bore region-specific (30 mm in European manual) · rip capacity 610 mm right, 318 mm left · depth 65 mm at 90 degrees, 45 mm at 45 degrees · 5,800 rpm in manual; conflicting US page copy (5,150 rpm, 6-1/2 in. blade) not used · bevel 0-50 degrees on US page · LED work light Not stated · DCS7485B tool only; DCS7485T1 kit with one FLEXVOLT battery and fast charger · weight conflicts: 20.6 kg without battery, 21.5 kg and 22 kg by manual edition/region",
    body="A dedicated jobsite table saw with 610 mm rip capacity right of blade and 65 mm depth at 90 degrees. The inconsistent US product-page copy is flagged and discarded in favour of the manual and regional pages. Weight also conflicts by edition and region, so no single figure is presented as the bare-tool weight. The B suffix is tool only; the T1 is the kit version."),
   dict(name="Milwaukee 2736-20 (M18 FUEL, ONE-KEY)",
    best="Dedicated 8-1/4 in. example with rack-and-pinion fence",
    specs="8-1/4 in. blade · 24-1/2 in. rip capacity for 4x8 plywood/OSB · rack-and-pinion fence, all-metal frame, on-board storage · speed conflict preserved: 5,800 rpm product page vs 6,300 rpm specification listings · depth 2-1/2 in. at 90 degrees, 1-3/4 in. at 45, 5/8 in. arbor, 47-degree max bevel and 41.6 lb are specification-listing figures, not product-page-confirmed · LED work light Not stated · tool only, kit suffix differs · up to 600 linear feet per charge claim keeps its battery/material condition",
    body="Milwaukee lists 24-1/2 in. rip capacity, a rack-and-pinion fence and on-board storage for guard, riving knife, push stick, fence and mitre gauge. Speed figures conflict between the product page and specification listings and are reported as a conflict. Depth, arbor, bevel and the 41.6 lb weight are labelled specification-listing figures because they were not in the extracted official product-page text opened. ONE-KEY tracking requires the app and does not change cutting capacity."),
   dict(name="Bosch GTS 18V-216 Professional (BITURBO, 18V)",
    best="Dedicated 216 mm example; 21.6 kg is EPTA range top, not bare weight",
    specs="216 mm blade, bore variant-specific (30 mm most article numbers, 25.4 mm on one) · table 658 x 553 mm · rip capacity right 635 mm · cutting height 70 mm, 45-degree depth Not stated in data sheet opened · 4,500 rpm · LED work light Not stated · supply variant-specific: bare listings exclude battery/charger, other article numbers are kits · weight 20.5-21.6 kg EPTA incl. battery combinations, so 21.6 kg is the range top not a bare-tool figure · not to be confused with GTS 18V-70",
    body="Bosch's data sheet lists 635 mm rip capacity right of blade and 70 mm cutting height on a 658 x 553 mm table. The manual weight range is 20.5-21.6 kg according to EPTA-Procedure 01:2014 depending on battery combination, so 21.6 kg must not be quoted as bare weight. Blade bore and kit contents are variant-specific by article number, and figures for the different GTS 18V-70 model are not used here.")],
  mistakes=["Treating the Makita combination tool's 40 mm table mode as dedicated table-saw or sheet-goods capacity.",
   "Buying by rip capacity without checking depth at 90 and 45 degrees, or by blade diameter without checking regional bore.",
   "Merging conflicting speed and weight figures from regional pages, manual editions and specification listings into one number.",
   "Assuming an LED work light, battery, charger or stand is included when the official material does not state it.",
   "Comparing runtime claims made with different batteries, materials and blades.",
   "Ranking these four by weight when bases conflict or include battery combinations."],
  faqs=[("Can a cordless table saw rip a 4x8 sheet?","The dedicated models here list 610-635 mm (24 to 24-1/2 in.) rip capacity right of blade, which covers halving a 4x8 sheet with support. The Makita combination tool's 40 mm table-mode height does not make it a sheet-goods table saw."),
        ("Is the Makita LH001GZ a substitute for a table saw?","No. It is a mitre saw with a limited table mode for thin stock. If sheet goods or thick stock are the job, choose a dedicated table saw."),
        ("Why do weight and speed figures conflict?","Regional pages, manual editions and specification listings use different bases. This guide reports conflicts instead of averaging them; the manual supplied with the exact SKU controls."),
        ("Do these saws have LED work lights?","Only the Makita lists a built-in LED light on the material opened. LED work light is Not stated for the DEWALT, Milwaukee and Bosch official material opened, so none is claimed for them here.")]),
 dict(slug="how-to-choose-cordless-plunge-saw", related=["best-circular-saws-construction", "best-spirit-levels-construction"], cat="Site Tools", published="2026-12-24",
  title="How to Choose a Cordless Plunge Saw for Site Work",
  desc="Compare cordless plunge and track saws by blade size, on-rail and off-rail cutting depth, bevel range, guide-rail supply and battery platform.",
  intro="A cordless plunge saw earns its place on sheet goods: it drops into the middle of a panel, follows a guide rail for a straight edge, and leaves a cleaner face than a general circular saw used freehand. The four models compared here are the Makita SP001GZ03 (40V Max XGT), DEWALT DCS520B (60V MAX FLEXVOLT), Milwaukee 2831-20 (M18 FUEL) and Bosch GKT 18V-52 GC (Professional 18V BITURBO). They are not four versions of the same saw: blade diameter, depth basis, rail system and what is in the box all differ, so read the depth figures with their basis attached. Manufacturer specifications were checked on 2026-12-24.",
  criteria=["Cutting depth basis first: a figure measured without a guide rail is larger than the same saw on a rail, because rail thickness sits between baseplate and workpiece. Bosch states both bases, DEWALT states on-track depth, and Makita and Milwaukee state maximum depth without labelling the basis on the pages opened, so never rank these four by a single depth number and never present an unlabelled maximum as an on-rail depth.",
   "Guide rails: compatibility is not inclusion. None of the four bare-tool listings opened includes a guide rail; Makita calls its rail system optional, DEWALT lists saw, blade and wrench only, Milwaukee's -20 is bare, and Bosch rail inclusion depends on the kit article number. Budget for a rail long enough for your longest cut, connectors and clamps, and confirm the saw fits the rail profile: systems are brand-specific and DEWALT tracks are dual-edged.",
   "Bevel and blade bore: Makita and Milwaukee bevel -1 to 48 degrees, Bosch -1 to 47 degrees, and DEWALT's bevel range is Not stated on the US page opened, so verify it on the exact SKU before relying on a 45-degree-plus cut. Bore is 20 mm on the Makita, Milwaukee and Bosch as listed; confirm bore and kerf against the manual because the riving knife and splinter strip assume a blade thickness range. Bosch uses a smaller 140 mm blade; the other three use 165 mm.",
   "LED and dust: an LED work light is Not stated for any of the four on the official pages and data sheet opened, so do not assume one from retailer photographs. DEWALT lists a universal 1-1/4 in. dust port and Makita lists AWS wireless compatibility (wireless unit a standard accessory on the Australian listing); extraction percentages in brand material are manufacturer claims under their conditions, not measurements for this guide.",
   "Battery platform and suffix: Makita 40V Max XGT, DEWALT 60V MAX FLEXVOLT (nominal 54V), Milwaukee M18 and Bosch Professional 18V batteries are not interchangeable. Bare, case-only and full-kit versions differ in battery, charger, case and rail contents by suffix and region, and runtime figures depend on material, blade and battery size. Weight bases also differ (skin, with named battery, excluding battery, not stated) and are not ranked."],
  picks=[
   dict(name="Makita SP001GZ03 (40V Max XGT)",
    best="165 mm example; maximum depth basis not labelled on page opened",
    specs="165 mm (6-1/2 in.) blade, 20 mm bore · maximum cutting capacity 56 mm at 0 degrees, 40 mm at 45, 38 mm at max bevel, on-rail/off-rail basis Not stated on opened page · bevel -1 to 48 degrees · 2,500-4,900 rpm · LED work light Not stated on opened page · standard accessories listed: blade, hex wrench, AWS wireless unit, connector case; no battery, charger or guide rail listed, rail optional · 3.7 kg skin, 4.7 kg with BL4040 battery",
    body="Makita Australia lists maximum capacities of 56 mm at 0 degrees and 40 mm at 45 degrees without stating whether they are on-rail or off-rail figures, so 56 mm must not be presented as an on-rail depth. Bevel is -1 to 48 degrees and speed 2,500-4,900 rpm. No battery, charger or guide rail is listed among standard accessories and the rail system is described as optional; an LED work light is not stated on the opened page."),
   dict(name="DEWALT DCS520B (60V MAX FLEXVOLT)",
    best="165 mm example with explicit on-track depth figures",
    specs="165 mm (6-1/2 in.) blade · on-track depth 54 mm (2-1/8 in.) at 90 degrees, 41 mm (1-5/8 in.) at 45 degrees; off-track depth Not stated on opened page · bevel range Not stated on opened page · no-load speed Not stated on opened page · LED work light Not stated · tool only, battery and charger sold separately; box lists saw, blade and blade wrench, no guide track included · weight Not stated on opened page · DEWALT tracks are dual-edged",
    body="DEWALT states the basis that matters for rail work: 54 mm on-track at 90 degrees and 41 mm at 45 degrees. The same US page does not state bevel range, no-load speed, weight or an LED work light, so those fields stay Not stated here rather than being filled from retailer listings that disagree with each other. It is tool only and no guide track is listed as included."),
   dict(name="Milwaukee 2831-20 (M18 FUEL)",
    best="165 mm example; manual maximum depth is not an on-rail figure",
    specs="165 mm (6-1/2 in.) blade, 20 mm arbor · manual maximum depth 59 mm (2-1/4 in.) at 0 degrees, 44 mm (1-5/8 in.) at 45 degrees, not to be presented as on-rail depth; depth-stop pointer has separate reference sides with/without rail · bevel -1 to 48 degrees · 2,500-5,600 rpm per manual · LED work light Not stated in manual material opened · -20 bare tool; battery, charger and guide rail separate, kits such as 2831-21 bundle differently · weight Not stated in manual material opened",
    body="Milwaukee's manual lists 59 mm maximum depth at 0 degrees and 44 mm at 45 degrees, with separate depth-stop reference sides for use with and without a guide rail, so the 59 mm maximum must not be quoted as an on-rail depth. Bevel is -1 to 48 degrees. Weight and an LED work light are not stated in the manual material opened, and the -20 is the bare tool with rail separate."),
   dict(name="Bosch GKT 18V-52 GC (Professional 18V BITURBO)",
    best="140 mm example with both depth bases stated cleanly",
    specs="140 mm blade, 20 mm bore · depth without guide rail 52 mm at 90 degrees, 32 mm at 45; with guide rail 46 mm at 90, 32 mm at 45 · bevel -1 to 47 degrees · 2,800-5,500 rpm · LED work light Not stated in data sheet opened · supply varies by SKU: bare versions include no battery, charger or rail, some kits bundle batteries, charger, case and FSN guide rail · 4.1 kg excluding battery",
    body="The smaller 140 mm blade is the point of the Bosch, and its data sheet separates the bases cleanly: 52 mm without a rail and 46 mm with a rail at 90 degrees, 32 mm at 45 degrees either way. That with-rail depth suits sheet goods and doors but not thick solid stock in one pass on a rail. Rail inclusion depends on the exact kit article number, so check the SKU rather than assuming a rail is in the box.")],
  mistakes=["Comparing headline depth figures without their on-rail, off-rail or unlabelled-maximum basis.",
   "Assuming a guide rail is included because the saw is rail-compatible, or that rail profiles interchange between brands.",
   "Assuming an LED work light, bevel range, speed or weight from retailer listings when the official page leaves it Not stated.",
   "Ignoring blade bore and kerf, which the riving knife and splinter strip assume.",
   "Comparing bare-tool, case-only and full-kit listings as if contents were equal, or ranking weight across different bases."],
  faqs=[("Can I compare the headline depth figures directly?","No. DEWALT's 54 mm is on-track, Bosch's 52 mm is without a rail (46 mm with), and Makita's 56 mm and Milwaukee's 59 mm are maximum figures whose basis is not labelled on the pages opened. Compare like basis with like, or allow for rail thickness."),
        ("Is a guide rail included?","Not in the bare-tool listings opened for any of the four. Some Bosch and Milwaukee kits bundle a rail; check the exact article number and box contents."),
        ("Does the Bosch cut less because its blade is smaller?","Its with-rail depth is 46 mm at 90 degrees, less than the 165 mm saws' figures, which suits sheet goods and doors but not thick solid stock in one pass on a rail."),
        ("Do these saws have LED work lights?","Not stated for any of the four on the official pages and data sheet opened for this guide; do not assume one from retailer photographs.")]),
 dict(slug="how-to-choose-cordless-impact-wrench", related=["best-cordless-drill-driver-site-diy", "how-to-choose-cordless-impact-driver"], cat="Site Tools", published="2026-12-24",
  title="How to Choose a Cordless Impact Wrench for Site Work",
  desc="Compare cordless impact wrenches by drive size, fastening and breakaway torque, speed modes, battery platform and bare-tool or kit supply.",
  intro="A cordless impact wrench drives nuts and bolts through a square anvil and impact-rated sockets. It is not an impact driver: there is no 1/4 in. hex bit holder, and the torque class is far higher. Choose by the fasteners you actually meet, not by the largest number on the box. This guide is publishable only with its conditions kept attached: fastening and breakaway figures stay separate in each maker's own units, battery-dependent maxima keep their battery condition, and unresolved page discrepancies stay visible. Manufacturer specifications were checked on 2026-12-24.",
  criteria=["Fastening versus breakaway torque: fastening (tightening) torque is the maker's maximum for driving a fastener on; breakaway (nut-busting) torque is the larger reverse figure for breaking a stuck fastener loose. Never swap them, never compare one maker's breakaway with another's fastening, and never treat either as a calibrated tightening specification: structural, wheel and pressure joints still need a torque wrench and the fastener maker's procedure.",
   "Units and test conditions: Makita lists newton metres while DEWALT, Milwaukee and Bosch list foot-pounds on the pages checked. Conversions are arithmetic only and do not make test conditions equal, so this guide keeps each maker's own unit and label and does not rank the four by converted torque.",
   "Drive, anvil and sockets: all four are 1/2 in. square drive for wheel lugs, anchors, flanges and structural bolts up to stated capacities. DEWALT, Milwaukee and Bosch use a friction (hog) ring; Makita lists a 12.7 mm square drive shank. Use impact-rated sockets only and check socket wall thickness against recessed nuts.",
   "Modes and battery condition: low modes limit output for smaller fasteners and run-down work, and auto-stop or bolt-release functions cut rotation once a loosened nut is free. Peak figures may depend on the battery fitted, explicitly so for Milwaukee, so a bare tool on a small existing pack may not reach headline torque. Mode numbers are not calibrated torque settings.",
   "Supply and weight basis: skin, bare-tool, tool-only and kit suffixes differ (Makita Z versus RTJ, Bosch CN bare versus CB14 kit) and regional contents vary. Weights as listed are not comparable (skin/with-battery, less-than figure, not stated, basis not stated) and are not ranked. Fields official pages do not state stay Not stated, with manual or press-material figures labelled by source."],
  picks=[
   dict(name="Makita DTW1002Z / DTW1002RTJ (18V LXT)",
    best="High-torque example; tightening discrepancy between pages preserved",
    specs="1/2 in. square drive, standard bolt M12-M30, high-tensile M10-M24 · fastening Hard 1,050 Nm on DTW1002Z skin page (Medium 600, Soft 300) versus Hard 1,000 Nm on DTW1002RTJ kit page, discrepancy unresolved · nut-busting 1,600 Nm · three stages Hard 0-1,800 rpm / 0-2,200 ipm, Medium 0-1,000 / 0-2,000, Soft 0-900 / 0-1,800 · twin LED job light with pre-glow/after-glow on kit page · Z skin tool; RTJ kit includes tool, two 5.0 Ah BL1850B, DC18RC charger and connector case (AU listing) · 3.0 kg skin, 3.6 kg with BL1860B",
    body="Makita lists 1,600 Nm nut-busting torque and three speed stages, but its own pages disagree on maximum tightening torque: Hard 1,050 Nm on the skin-tool page and Hard 1,000 Nm on the kit page for the same included tool. Both figures are preserved here rather than merged; quote the page for the exact SKU and treat the difference as unresolved. The Z is the skin tool and the RTJ is the Australian kit with two 5.0 Ah batteries, rapid charger and case; regional kits differ."),
   dict(name="DEWALT DCF891B (20V MAX XR, nominal 18V)",
    best="Mid-range example for wheel lugs, anchors and general bolting",
    specs="1/2 in. hog ring anvil · 600 ft-lbs maximum fastening torque · 800 ft-lbs maximum breakaway torque · four speed settings, Precision Wrench setting for overtightening/run-off control · LED work light · speed and impact rate Not stated on product page checked; official manual lists 0-2,000 rpm and 0-3,250 ipm · tool only, battery and charger sold separately · weight stated only as less than 4 lbs tool only, exact weight Not stated",
    body="DEWALT lists 600 ft-lbs maximum fastening and 800 ft-lbs maximum breakaway torque as separate figures, with four speed settings and a Precision Wrench setting. Speed and impact rate are not stated on the product page checked, so the 0-2,000 rpm and 0-3,250 ipm figures are labelled as manual figures. Weight is stated only as less than 4 lbs tool only; no exact weight is claimed. The B suffix is tool only."),
   dict(name="Milwaukee 2967-20 (M18 FUEL)",
    best="High-torque example; torque maxima are battery-dependent",
    specs="1/2 in. friction-ring anvil · Mode 3 fastening up to 1,100 ft-lbs with XC5.0 Ah battery or 1,200 ft-lbs with FORGE battery · nut-busting up to 1,500 ft-lbs (XC5.0) or 1,600 ft-lbs (FORGE), always quote with battery condition · 0-2,000 rpm, 0-2,400 ipm, four drive-control modes, Mode 4 forward limit up to 50 ft-lbs · LED per manual · bare tool, battery and charger not included · weight Not stated in official manual pages checked",
    body="Milwaukee's manual makes torque explicitly battery-dependent: Mode 3 maxima differ between XC5.0 and FORGE packs for both fastening and nut-busting, and values also depend on discharge state, impacting time and bolt size. Those conditions must travel with any quoted figure; an unconditional peak claim would misstate the tool. The manual also warns this is not a precision fastening tool. Weight is not stated in the manual pages checked, and the 2967-20 is the bare tool."),
   dict(name="Bosch GDS18V-740CB14 (PROFACTOR 18V)",
    best="High-torque kit example; impact rate is press-material sourced",
    specs="1/2 in. square drive with friction ring · up to 740 ft-lbs fastening torque · 1,180 ft-lbs maximum breakaway torque · three settings 0-800 / 0-1,300 / 0-1,750 rpm, Auto Bolt Release · LED light · impact rate Not stated on product page; Bosch press material lists 0-1,600 / 0-2,300 / 0-2,600 ipm · connected-ready CN bare version needs connectivity module sold separately, includes tool and joist hanger; CB14 is a kit version, confirm regional contents · 6.4 lbs, weight basis not stated",
    body="Bosch lists up to 740 ft-lbs fastening and 1,180 ft-lbs maximum breakaway torque on the connected-ready GDS18V-740CN page, with three speed settings and Auto Bolt Release. Impact rate is not stated on that product page, so the ipm figures are labelled as press-material figures. The CN bare version and CB14 kit must not be conflated: connectivity needs a separately sold module on the bare version and kit contents need regional confirmation. The 6.4 lbs weight basis is not stated, so it is not ranked.")],
  mistakes=["Comparing one maker's breakaway figure with another's fastening figure, or converting units and ranking as if test conditions were equal.",
   "Quoting Milwaukee peak torque without its XC5.0 or FORGE battery condition, or merging Makita's 1,050 Nm and 1,000 Nm page figures.",
   "Assuming a bare, skin or tool-only listing includes battery, charger, connectivity module or case.",
   "Expecting headline torque from a small or partly discharged pack.",
   "Treating mode numbers as calibrated torque settings, or using an impact wrench instead of a torque wrench on specified joints.",
   "Using chrome hand sockets under impact, or ranking weight across skin, less-than, not-stated and basis-not-stated figures."],
  faqs=[("Can an impact wrench replace a torque wrench?","No. Makers state these are not precision fastening tools; verify specified joints with a calibrated torque wrench and the fastener maker's procedure."),
        ("Why do two Makita pages give different tightening torque?","The DTW1002Z skin page lists Hard 1,050 Nm and the DTW1002RTJ kit page lists Hard 1,000 Nm for the same included tool. This guide preserves both figures rather than merging them; confirm with Makita for your region if the difference matters."),
        ("Does battery choice change torque?","It can. Milwaukee's manual gives different maxima for XC5.0 and FORGE packs, and other makers recommend high-output packs for maximum performance."),
        ("1/2 in. or 3/4 in. drive?","1/2 in. covers most site and workshop fasteners with a wide socket range. Move to 3/4 in. only when socket sizes and bolt capacities require it, accepting a heavier tool.")]),
 dict(slug="how-to-choose-cordless-oscillating-multi-tool", related=["best-utility-knives-construction", "best-dust-extractors-vacuums-construction"], cat="Site Tools", published="2026-12-24",
  title="How to Choose a Cordless Oscillating Multi-Tool for Site Work",
  desc="Compare cordless oscillating multi-tools by oscillation angle, OPM range, accessory interface, LED, kit contents and weight basis.",
  intro="An oscillating multi-tool earns its place on flush cuts, plunge cuts in confined spots, scraping, grout work and detail sanding. The buying decision is mostly interface, angle and speed control, not headline OPM alone. Angle and weight figures below keep the basis each maker states, manufacturer superlatives stay attributed to the manufacturer, and fields official pages do not state stay Not stated. Specifications were checked on 2026-12-24.",
  criteria=["Oscillation angle basis: Makita lists 1.8 degrees left/right, 3.6 degrees total; Bosch lists a 4-degree oscillating angle (European listings state 2 degrees left/right); DEWALT and Milwaukee each list 4.2 degrees without splitting left/right on the pages checked. Compare totals with totals and left/right with left/right; do not double or halve a figure to force a ranking.",
   "OPM range: all four reach 20,000 OPM at the top. Makita, Milwaukee and Bosch start at 10,000 OPM, while DEWALT's four speed caps run 0-8,000, 0-12,000, 0-16,000 and 0-20,000 OPM. A lower, controllable start matters for grout, sealant and delicate trim; dial tools suit set-and-hold work, a variable trigger with caps suits feathering into a cut.",
   "Accessory interface decides your blade drawer: Makita and Bosch use StarlockMax (Bosch states Starlock, StarlockPlus and StarlockMax compatibility; check the accessory class on each blade). DEWALT uses a Quick-Change clamp with removable pin stated to fit most blades; Milwaukee states tool-free blade change with the interface name Not stated on the official page checked. Do not label DEWALT or Milwaukee tools Starlock or OIS from retailer copy alone.",
   "LED and features: LED is confirmed for DEWALT (bright LED worklight) and Milwaukee (integrated 180-degree LED); for Makita and Bosch it is Not stated on the product pages checked (Makita's manual describes a front lamp, kept separate from the page claim). Milwaukee Auto-Load ramps up under load while Bosch Auto-Stop and Adaptive Speed stop at end of cut and soft-start; they solve different problems. Fastest-cut and lowest-vibration wording is each manufacturer's own claim under its test conditions.",
   "Kit contents and weight basis: suffixes change the box (DEWALT tool only with chip adapter included and chip separate, Milwaukee kit referencing XC5.0 with charger/accessories Not stated in extracted text, Bosch one blade and no battery/charger, Makita one plunge blade with battery/charger inclusion Not stated on the AU page). Weight bases differ or are not stated, so the four are not ranked by weight; budget blades, pads and dust attachment separately unless the exact SKU names them."],
  picks=[
   dict(name="Makita DTM52ZX3 (18V LXT)",
    best="StarlockMax example with split left/right angle and skin/with-battery weights",
    specs="StarlockMax mount, tool-less lever lock · 1.8 degrees left/right, 3.6 degrees total · 10,000-20,000 OPM, variable speed dial · Anti-Vibration Technology, Makita AU lists vibration 1.0 m/s2 · LED Not stated on AU page opened; manual describes a front lamp · standard accessory listed: one bow-shape plunge cut blade B-66329; battery/charger inclusion Not stated on that page · 1.4 kg skin, 2.0 kg with battery, 322 mm long",
    body="Makita states the angle on both bases, 1.8 degrees left/right and 3.6 degrees total, which must not be compared directly with unsplit 4.2-degree figures. The StarlockMax mount and lever lock define its blade system. An LED is not stated on the Australian page opened, although the manual describes a front lamp, so the two sources are kept separate. Battery and charger inclusion is not stated on that page; confirm the exact regional suffix and box contents."),
   dict(name="DEWALT DCS359B (20V MAX XR)",
    best="Quick-Change clamp example with lowest speed caps; tool only",
    specs="4.2-degree oscillating angle, left/right split Not stated · four speed caps 0-8,000 / 0-12,000 / 0-16,000 / 0-20,000 OPM per sell sheet, variable-speed trigger with lock-on · Quick-Change clamp with removable pin, stated to fit most blades tool-free; do not label Starlock or OIS · bright LED worklight confirmed · tool only, battery and charger sold separately; box lists tool and DCE044 chip adapter, chip sold separately, blades not listed · weight Not stated on official page or sell sheet checked",
    body="DEWALT's four caps down to 0-8,000 OPM give the lowest controllable start here for grout, sealant and delicate trim, and its Quick-Change clamp with removable pin is stated to fit most oscillating blades. It must not be labelled Starlock or OIS from retailer copy. The bright LED worklight is confirmed, weight is not stated on the official material checked, and the B suffix is tool only with blades, battery and charger separate. Vibration and cutting-speed comparisons are DEWALT's own claims."),
   dict(name="Milwaukee 2836-21 (M18 FUEL kit)",
    best="Kit example with Auto-Load and 180-degree LED; interface name not stated",
    specs="4.2-degree oscillation angle, left/right split Not stated · 10,000-20,000 OPM, 10-setting dial plus Auto-Load · tool-free blade change, interface name Not stated on official page checked; do not label Starlock or OIS · integrated 180-degree LED light confirmed · kit page references M18 REDLITHIUM XC5.0 battery; charger and accessory contents Not stated in extracted official text · 2.58 lb, weight basis not stated",
    body="Milwaukee combines a 10-setting dial with Auto-Load, which starts slowly for precise cuts and ramps up under load, plus an integrated 180-degree LED. Tool-free blade change is stated but the interface name is not stated on the official page checked, so no Starlock or OIS label is applied here. The kit references an XC5.0 battery while charger and accessory contents were not stated in the extracted text, and the 2.58 lb weight basis is not stated. Fastest-cut and lowest-vibration wording is Milwaukee's own claim."),
   dict(name="Bosch GOP18V-40N (18V, AMPShare)",
    best="StarlockMax snap-in example with Auto-Stop; one blade included",
    specs="4-degree oscillating angle (European listings 2 degrees left/right) · 10,000-20,000 OPM, six speed settings, slide switch · StarlockMax snap-in, compatible with Starlock, StarlockPlus and StarlockMax accessories · Auto-Stop at end of cut, Adaptive Speed Control soft start, vibration control · LED work light Not stated on official page checked · includes tool and one oscillating blade; battery and charger not in includes list · dust attachment OSC005 separate, sanding only with specified pads · 2.7 lb, weight basis not stated",
    body="Bosch's StarlockMax snap-in interface accepts the widest stated Starlock range, with Auto-Stop at end of cut and Adaptive Speed soft start. Its 4-degree angle must be read with the European 2-degrees-left/right basis, not doubled or halved against rivals. An LED work light is not stated on the official page checked, the includes list has one blade and no battery or charger, and the 2.7 lb weight basis is not stated, so it is not ranked by weight.")],
  mistakes=["Comparing a left/right angle with a total angle as if they were the same basis.",
   "Assuming every oscillating blade fits every tool, or labelling DEWALT and Milwaukee tools Starlock or OIS without official confirmation.",
   "Buying the bare tool and discovering blades, battery and charger were never in the box.",
   "Running full speed on grout, sealant or veneer, where a lower cap or dial setting gives control.",
   "Treating manufacturer fastest-cut or lowest-vibration claims as independent test results.",
   "Ranking by a single weight figure when bases differ or are not stated, or claiming an LED the official page does not state."],
  faqs=[("Is a bigger oscillation angle always better?","A wider arc generally removes material faster per pass, but control, blade life and finish matter more on detail work, and figures must share the same basis before comparison."),
        ("StarlockMax or Quick-Change?","StarlockMax (Makita, Bosch) gives a defined accessory class system; DEWALT Quick-Change with removable pin is stated to fit most blades. Choose around the blades you already own and can buy locally, and confirm Milwaukee blade fit because its interface name is not stated on the page checked."),
        ("Dial or trigger?","Dial for set-and-hold sanding and grout; variable trigger with caps for feathering cuts. Milwaukee Auto-Load and Bosch Auto-Stop solve different problems."),
        ("Do all four have LED work lights?","LED is confirmed for DEWALT and Milwaukee. For Makita and Bosch it is Not stated on the product pages checked, so do not assume one from retailer copy.")]),
 dict(slug="how-to-choose-cordless-jigsaw", related=["best-circular-saws-construction", "best-reciprocating-saws-demolition"], cat="Site Tools", published="2026-12-24",
  title="How to Choose a Cordless Jigsaw for Site Work",
  desc="Compare cordless jigsaws by stroke length, orbital settings, cutting capacity, bevel range, blade clamp and battery platform, using manufacturer specifications.",
  intro="A cordless jigsaw earns its place on site for curved cuts, sink and hob cut-outs, scribing to uneven walls, and trimming sheet goods where a circular saw cannot turn. This guide compares three current 18V-class models checked against official manufacturer pages on 2026-12-24: Makita DJV184Z, DEWALT DCS334B and Bosch GST18V-50N. Only three models are listed because those are the models checked for this guide; absence of another brand is not a judgement on it, and no fourth model has been added to fill the table.",
  criteria=["Stroke length and rate, with sources: Makita lists 23 mm stroke; DEWALT's manual lists 26 mm; Bosch lists 1 in. on its product page and 26 mm (1-1/32 in.) in its manual, kept as separate bases rather than merged. No-load rates are 0-3,000 spm Makita, 0-3,200 spm DEWALT per manual (US product page does not state spm) and 0-3,500 spm Bosch. No-load spm is not measured cutting speed in material.",
   "Orbital settings: Makita lists 3 orbital settings plus straight cutting. DEWALT lists 4-position orbital action and Bosch four orbital-action settings, and on those two the count includes the straight (zero) position as described by each maker, so do not read 4 as four orbital steps plus straight. Use straight cutting for metal, tight curves and fine finish; higher orbital settings for fast cuts in softwood and sheet goods.",
   "Cutting capacity is a maximum with a suitable blade, not a clean-cut promise: Makita 135 mm wood, 10 mm steel, 20 mm aluminium; DEWALT manual 135 mm wood, 25 mm aluminium, 10 mm steel (US page does not state capacities, so attribute them to the manual); Bosch 125 mm wood, with steel stated as 1/8 in. on the product page versus 10 mm mild steel and 20 mm aluminium in the manual, a discrepancy preserved rather than averaged.",
   "Bevel, clamp and blades: all three bevel to 45 degrees (Makita and Bosch 45 left/right; DEWALT keyless shoe detents at 0, 15 and 30 degrees with a positive stop at 45). DEWALT and Bosch use tool-free T-shank change; Makita lists tool-less change, so check the exact regional listing for shank compatibility before assuming a blade stock fits. Match tooth pitch and material rating to the workpiece.",
   "LED, dust, supply and weight: DEWALT and Bosch list LED light and dust blower; Makita's Australian page opened does not state an LED work light, so LED is Not stated for the DJV184Z on that page. All three checked forms are bare or tool-only listings with battery and charger separate. Weight bases differ (skin/with-battery, manual without battery, basis not stated) and are not ranked."],
  picks=[
   dict(name="Makita DJV184Z (18V LXT)",
    best="Three-model comparison: 23 mm stroke, LED not stated on AU page opened",
    specs="23 mm stroke · 0-3,000 spm no-load · 3 orbital settings plus straight cutting · capacity 135 mm wood, 10 mm steel, 20 mm aluminium · bevel 45 degrees left and right · tool-less blade change, check regional shank compatibility · LED work light Not stated on Australian official page opened · dust nozzle and dust cover among standard accessories listed · bare tool, Z denotes no battery or charger · 1.8 kg skin, 2.4 kg with battery (battery not specified on that page)",
    body="Makita lists a 23 mm stroke, 0-3,000 spm and 3 orbital settings plus straight cutting, with 135 mm wood capacity and 45-degree bevel both ways. Its Australian official page opened for this guide does not state an LED work light, so LED stays Not stated here rather than being copied from a retailer listing. The Z suffix denotes no battery or charger, and weight is stated as 1.8 kg skin and 2.4 kg with an unspecified battery."),
   dict(name="DEWALT DCS334B (20V MAX XR)",
    best="Three-model comparison: manual-sourced stroke, rate and capacity figures",
    specs="26 mm stroke per manual · 0-3,200 spm per manual, US product page does not state spm · 4-position orbital action including straight zero position · capacity per manual 135 mm wood, 25 mm aluminium, 10 mm steel; US page does not state capacities · keyless shoe bevel detents 0/15/30 degrees, positive stop at 45 · tool-free T-shank blade change · bright LED light and integrated dust blower · tool only, battery and charger sold separately, 20V MAX is maximum initial voltage, nominal 18V · 2.1 kg without battery pack per manual, US page does not state weight",
    body="DEWALT's stroke, spm, capacity and weight figures come from its manual because the US product page does not state them, and they are labelled that way here. Its 4-position orbital count includes the straight zero position, not four orbital steps plus straight. A bright LED and dust blower are listed, blade change is tool-free T-shank, and the B suffix is tool only."),
   dict(name="Bosch GST18V-50N (18V, AMPShare)",
    best="Three-model comparison: steel capacity discrepancy preserved",
    specs="Stroke 1 in. on product page, 26 mm (1-1/32 in.) in manual, bases kept separate · 0-3,500 spm no-load · four orbital-action settings including straight zero position · capacity 125 mm (4-59/64 in.) wood; steel 1/8 in. on product page versus 10 mm mild steel and 20 mm aluminium in manual, discrepancy preserved · bevel 45 degrees left and right · tool-free T-shank blade change · LED light and dust blower · bare tool, battery/charger not included · 4.4 lb, weight basis not stated on product page",
    body="Bosch lists the highest no-load rate here at 0-3,500 spm and 125 mm wood capacity, with LED light, dust blower and tool-free T-shank change. Stroke is stated as 1 in. on the product page and 26 mm in the manual, and steel capacity differs between page and manual; both discrepancies are preserved rather than averaged, so check the exact listing before relying on a steel capacity. It is a bare tool on the Bosch 18V / AMPShare system and its 4.4 lb weight basis is not stated.")],
  mistakes=["Comparing orbital counts without checking whether the straight zero position is included.",
   "Treating no-load spm as cutting speed, or maximum capacity as a finish guarantee.",
   "Copying LED, weight or capacity figures from retailer listings when the official page leaves them Not stated, or merging product-page and manual figures that disagree.",
   "Assuming every regional suffix includes the same battery, charger, case or accessories, or that blade shank stock fits without checking.",
   "Using a wood blade in steel or laminate and blaming the saw for the finish.",
   "Ranking the three by weight across skin, with-battery, manual and basis-not-stated figures."],
  faqs=[("Is a longer stroke always better?","No. Longer stroke can clear chips faster in thick wood, but blade, orbital setting and control matter more for curves and finish."),
        ("Top-handle or barrel grip?","All three models here are top-handle designs as listed; grip preference is personal and is not measured in this guide."),
        ("Can a jigsaw replace a circular saw?","For curves and cut-outs yes; for long straight sheet cuts a circular saw or track saw is usually straighter and faster. See the related circular saw and reciprocating saw guides."),
        ("Why are only three models listed?","Those are the models checked against official pages for this guide. Absence of another brand is not a judgement on it, and no unchecked model was added to fill the table.")]),
]

CSS = """*{box-sizing:border-box}
body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",sans-serif;color:#17202a;line-height:1.65;background:#f7f9fb}
header{background:#0f2a43;color:#fff;padding:16px 20px}
header .brand{color:#fff;text-decoration:none;font-weight:800;font-size:22px;letter-spacing:.2px}
header .tagline{color:#b9d2e8;font-size:13px;margin-top:2px}
nav{margin-top:10px;display:flex;flex-wrap:wrap;gap:6px 16px}
nav a{color:#cfe3f5;text-decoration:none;font-size:14px}
nav a:hover{text-decoration:underline}
main{max-width:920px;margin:0 auto;padding:28px 20px 64px;background:#fff;box-shadow:0 1px 4px rgba(15,42,67,.06)}
h1{font-size:32px;line-height:1.25;margin:.2em 0 .5em}
h2{margin-top:38px;font-size:23px;border-bottom:2px solid #e3ebf2;padding-bottom:6px}
h3{font-size:18px}
a{color:#0b5cad}
.card{border:1px solid #dde5ec;border-radius:12px;padding:16px 18px;margin:14px 0;background:#fbfcfe}
.card h3{margin:.25em 0}
.card:hover{border-color:#b9d2e8}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.grid .card{margin:0}
@media(max-width:640px){.grid{grid-template-columns:1fr}h1{font-size:26px}main{padding:20px 14px 48px}}
.specs{color:#44566a;font-size:14px}
.best{color:#0b6e4f;font-weight:700;margin:0}
.disclosure{background:#fff7e6;border:1px solid #f0d9a0;border-radius:8px;padding:12px 16px;font-size:14px;margin:16px 0}
.author{background:#eef4fa;border:1px solid #cfdfef;border-radius:8px;padding:12px 16px;font-size:14px;margin:18px 0}
.breadcrumb{font-size:13px;color:#667;margin-bottom:8px}
.breadcrumb a{color:#0b5cad;text-decoration:none}
.meta{color:#667;font-size:13px}
.tablewrap{overflow-x:auto}
table{border-collapse:collapse;width:100%;font-size:14px}
th{background:#0f2a43;color:#fff;text-align:left}
td,th{border:1px solid #dde5ec;padding:8px 10px;vertical-align:top}
tr:nth-child(even) td{background:#f4f8fb}
footer{background:#0f2a43;color:#cfe3f5;padding:24px 20px;text-align:center;font-size:13px;line-height:1.8}
footer a{color:#fff}
.hero{background:linear-gradient(135deg,#0f2a43,#17507e);color:#fff;border-radius:14px;padding:26px 24px;margin-bottom:8px}
.hero h1{color:#fff;margin-top:0}
.hero p{color:#d7e7f5}
.catband{background:#eef4fa;border-radius:10px;padding:14px 18px;margin:18px 0}
.heroimg{margin:14px 0}
.heroimg img{width:100%;height:auto;border-radius:12px;display:block}
.heroimg figcaption{color:#667;font-size:12px;margin-top:6px}
"""

# --- bk batch 2026-12-25: pressure washer, leaf blower, hedge trimmer (Outdoor) ---
ARTICLES += [{'slug': 'how-to-choose-cordless-pressure-washer', 'title': 'How to Choose a Cordless Pressure Washer for Outdoor and Site Cleaning', 'desc': 'Compare cordless pressure washers and power cleaners by working pressure, flow, water source, tank, nozzles and battery platform, using manufacturer specifications.', 'cat': 'Outdoor & Workwear', 'published': '2026-12-25', 'intro': 'A cordless pressure washer is best understood as a portable power cleaner, not a battery substitute for a mains or petrol pressure washer. The models in this guide work at far lower pressure than typical corded machines, and that is the point: they rinse mud from boots, tools, bikes, vehicles, outdoor furniture and light site equipment where a hose or socket is awkward. If you need to strip paint, blast ingrained concrete staining or clean large driveways quickly, hire or buy a corded or engine machine instead and treat these as rinse-and-wash tools.', 'intro_extra': ['This guide compares three current manufacturer ranges: Makita DHW080ZK / DHW080PT2, DEWALT DCPW550B / DCPW550P1 and Bosch Fontus 18V. No official Milwaukee cordless pressure washer was found in the manufacturer pages checked, so Milwaukee is not listed with an invented model.'], 'sections': [('Start with pressure and flow together', [('p', "Pressure alone does not clean; flow carries loosened dirt away. Keep the two figures paired and keep each brand's units and conditions attached. Makita states operating pressure of 5.5 MPa in Mode 2 and 3.0 MPa in Mode 1, with flow of 5.5 and 4.0 L/min respectively. DEWALT states 550 MAX PSI and 1.0 gpm, and its footnotes tie both figures to the 15-degree nozzle. Bosch states a maximum pressure of 20 bar across low, medium and turbo modes; flow is Not stated on the official product page opened, so do not fill it in from a retailer listing."), ('p', 'Do not convert one headline into a league table. A maximum, an operating pressure and a mode pressure are different claims, and nozzle choice changes both pressure and flow.')]), ('Water source decides where you can work', [('p', 'Check the water source before the pressure figure. The Bosch Fontus 18V carries an inbuilt 15 L tank and can also connect to a mains water supply, so it works away from a tap until the tank empties. The DEWALT DCPW550B has no tank: it draws from a fresh-water source through an included suction hose, or connects to a garden hose with the quick-connect adaptor. The Makita DHW080 is self-priming and its storage box can act as a cordless water source; the Australian product page opened does not state a tank capacity, so treat any capacity figure from another region as region-specific until you check the exact listing.'), ('p', 'A tank adds carried weight as it fills. A suction hose adds set-up and a bucket to manage. Neither is automatically better.')]), ('Makita DHW080ZK / DHW080PT2', [('p', 'The Makita is an 18V x2 brushless machine with two pressure modes. Makita Australia lists operating pressure of 5.5 MPa (Mode 2) and 3.0 MPa (Mode 1), flow of 5.5 and 4.0 L/min, a maximum flow rate of 380 L/h and a 5 m hose. Continuous rating input is listed as 15 minutes on high and 34 minutes on low with BL1860B batteries; runtime always depends on the batteries fitted and how continuously you spray.'), ('p', "Standard accessories on the page opened include a variable nozzle set, trigger gun set, 5 m high-pressure extension hose, absorption connector set, one-touch joint, self-suction hose set and cleaning pin. The DHW080ZK listing does not list a battery or charger among standard accessories; the DHW080PT2 is the kit version. Check the exact suffix before assuming what is in the box. Makita weight figures conflict by basis and region, so keep them separate rather than choosing one. The Australian specification table lists skin weight of 5.3 kg and weight with battery of 6.5 kg (BL1860B), while the same page's feature list says 7.7 kg with 2 x 6.0Ah batteries, and Makita manual material lists net weight of 7.1 to 7.7 kg depending on attachment and battery combination. None of those is a full-tank working weight. An LED work light is Not stated on the official page opened; battery-level indicators, where fitted, are not a work light.")]), ('DEWALT DCPW550B / DCPW550P1', [('p', 'DEWALT calls this a cordless power cleaner, which is the honest frame. It is rated at 550 MAX PSI and 1.0 gpm, both tied by footnote to the 15-degree nozzle, with two speeds for higher cleaning power or longer runtime. It draws from any fresh-water source through the included suction hose, or connects to a garden hose with the quick-connect adaptor. Included items on the official page are a long wand, turbo, 15-degree, 25-degree and 40-degree nozzles stored on the unit, a soap bottle, suction hose, adaptor and storage bag.'), ('p', 'The DCPW550B is tool only: battery and charger are sold separately. The DCPW550P1 is the kit version; confirm its battery and charger contents on the exact listing. Weight and an LED work light are Not stated on the official product page opened, so retailer weights should not be presented as DEWALT figures.')]), ('Bosch Fontus 18V', [('p', 'The Fontus is a low-pressure outdoor cleaner built around its 15 L inbuilt tank, with a mains water connection as the alternative. Bosch lists maximum pressure of 20 bar with low, medium and turbo modes, four spray patterns (pencil jet, 15-degree fan, 50-degree fan and shower), a SmartBrush, a 4 m PVC hose and a telescopic handle. Battery run time is listed as up to 60 minutes with a 2.5 Ah battery, and Bosch recommends a battery of at least 2.0 Ah. Flow rate and an LED work light are Not stated on the official product page opened.'), ('p', 'Weight is listed as 6.40 kg excluding battery, before water is added; a full 15 L tank adds roughly the weight of the water itself. The 06008B6102 version is without battery and charger and includes a water filter, spray gun, SmartBrush and 4 m hose. The Fontus belongs to the 18V POWER FOR ALL ALLIANCE, which is not the same battery system as Bosch Professional 18V; do not assume a Professional battery fits.')]), ('Comparison table', [('table', [['Model', 'Pressure as stated', 'Flow as stated', 'Water source', 'Nozzles / patterns', 'Supply basis'], ['Makita DHW080ZK / DHW080PT2', 'Operating 5.5 / 3.0 MPa by mode', '5.5 / 4.0 L/min by mode; max 380 L/h', 'Self-priming; storage box as source; capacity Not stated on page opened', 'Variable nozzle set, trigger gun', 'ZK accessories listed without battery/charger; PT2 kit'], ['DEWALT DCPW550B / DCPW550P1', '550 MAX PSI with 15-degree nozzle', '1.0 gpm with 15-degree nozzle', 'Suction hose from fresh water, or garden hose adaptor; no tank', 'Turbo, 15, 25, 40 degrees, soap bottle', 'B tool only; P1 kit, check contents'], ['Bosch Fontus 18V (06008B6102)', 'Max. 20 bar; low / medium / turbo', 'Not stated on official page opened', 'Inbuilt 15 L tank or mains supply', 'Pencil, 15-degree fan, 50-degree fan, shower, SmartBrush', 'Without battery/charger; POWER FOR ALL 18V']]), ('p', 'Weight, kept on its own basis and not ranked: Makita figures conflict by region and battery combination (skin 5.3 kg; with battery 6.5 kg in the specification table; 7.7 kg with 2 x 6.0Ah in the feature list; manual net weight 7.1 to 7.7 kg). DEWALT weight is Not stated on the official page opened. Bosch lists 6.40 kg excluding battery and before water. A full tank or a second battery changes what you actually carry, so compare working weight for your set-up, not a headline number.')]), ('Nozzles, detergent and battery platform', [('p', 'A narrow fan or pencil jet concentrates what pressure there is; a wide fan or shower rinses gently and is safer on paint, seals, timber and plants. A turbo nozzle trades coverage for impact. Start wide and far away, then move closer only if the surface tolerates it. Detergent handling differs by model: DEWALT includes a soap bottle, while the Bosch page opened lists a SmartBrush and does not state detergent use, so follow the manual for the exact model rather than adding chemicals to a tank on assumption.'), ('p', 'Battery platform is a buying decision in itself. Makita needs two 18V LXT batteries, DEWALT uses 20V MAX, and Bosch Fontus uses POWER FOR ALL 18V, not Bosch Professional 18V. A bare tool is only good value if you already own compatible batteries and a charger.')]), ('Safety', [('p', "Even low-pressure jets can injure eyes and skin and can drive water into bearings, electrics and damaged coatings. Wear eye protection, never point the lance at people or animals, and keep the jet away from electrical fittings, battery packs and chargers. Release pressure before disconnecting hoses, use clean fresh water only unless the manual says otherwise, and follow the manufacturer's limits for inlet temperature and suction height. Drain and store the machine as the manual directs so frost does not split the pump or tank, and never run a pump dry if the manual prohibits it.")]), ('Common mistakes', [('p', 'Comparing a maximum PSI figure with an operating MPa figure as if they were the same claim; quoting flow without its nozzle; assuming a tank model is light when full; assuming Bosch POWER FOR ALL and Bosch Professional batteries interchange; and expecting driveway-scale cleaning from a rinse tool.')]), ('FAQ', [('p', '**Can a cordless pressure washer clean a driveway?** It can rinse loose dirt and mud, but these models are power cleaners. Ingrained staining, algae in pores and large areas need a corded or engine machine with much higher pressure and flow.'), ('p', '**Tank or suction hose?** A tank such as the Fontus 15 L unit works away from a tap until it empties and is heavy when full. A suction hose such as the DEWALT set-up draws from a bucket or other fresh-water source and needs that source within hose reach.'), ('p', '**Why is there no Milwaukee model?** No official Milwaukee cordless pressure washer was found in the manufacturer pages checked for this guide, so none is listed rather than inventing a model.'), ('p', '**Does the Bosch Fontus use Bosch Professional batteries?** No. It belongs to the 18V POWER FOR ALL ALLIANCE, a different system from Bosch Professional 18V.')]), ('Official sources checked 2026-12-25', [('ul', ['Makita Australia DHW080ZK: https://makita.com.au/outdoor-power-equipment/lxt-18v-36v/high-pressure-washers/dhw080zk-18vx2-brushless-pressure-washer', 'DEWALT DCPW550B: https://www.dewalt.com/en-us/product/dcpw550b/20v-max-550-psi-cordless-power-cleaner-tool-only', 'Bosch DIY Fontus 18V 06008B6102: https://www.bosch-diy.com/nz/en/p/fontus-18v-06008b6102']), ('p', 'Specifications can differ by region and suffix; check the exact model listing before buying. Figures marked Not stated were not stated on the official page opened and have not been filled in from retailer listings.')])], 'related': ['best-dust-extractors-vacuums-construction', 'best-utility-knives-construction', 'best-jobsite-fans-ventilation', 'best-waterproof-work-boots'], 'faqs': [('Can a cordless pressure washer clean a driveway?', 'It can rinse loose dirt and mud, but these models are power cleaners. Ingrained staining, algae in pores and large areas need a corded or engine machine with much higher pressure and flow.'), ('Tank or suction hose?', 'A tank such as the Fontus 15 L unit works away from a tap until it empties and is heavy when full. A suction hose such as the DEWALT set-up draws from a bucket or other fresh-water source and needs that source within hose reach.'), ('Why is there no Milwaukee model?', 'No official Milwaukee cordless pressure washer was found in the manufacturer pages checked for this guide, so none is listed rather than inventing a model.'), ('Does the Bosch Fontus use Bosch Professional batteries?', 'No. It belongs to the 18V POWER FOR ALL ALLIANCE, a different system from Bosch Professional 18V.')], 'criteria': [], 'picks': [], 'mistakes': []}, {'slug': 'how-to-choose-cordless-leaf-blower', 'title': 'How to Choose a Cordless Leaf Blower for Site and Yard Work', 'desc': 'Compare cordless leaf blowers by air volume, air speed, nozzle conditions, battery platform and weight basis, with compact jobsite blowers kept separate from high-volume axial models.', 'cat': 'Outdoor & Workwear', 'published': '2026-12-25', 'intro': 'A cordless leaf blower clears leaves, grass clippings, sawdust and light site debris from paths, slabs, driveways and work areas without a cable or fuel. The buying decision is not the biggest number on the box. Air volume moves a pile, air speed loosens stuck debris, and the nozzle fitted for the rating changes both. Battery platform, weight with the battery you will actually carry, and noise limits on your site matter just as much.', 'intro_extra': ['This guide compares three high-volume axial handheld blowers with one compact jobsite blower. They are not the same class of tool, and the compact model is included so the difference is explicit, not to rank it against the axial models on volume.'], 'sections': [('Air volume and air speed are different ratings', [('p', 'Air volume, in CFM or m³/min, is how much air moves. Air speed, in mph or km/h, is how fast it leaves the nozzle. A narrow concentrator nozzle raises speed and focuses the stream; a wide open tube favours volume. Maximum volume and maximum speed are not always available at the same time or with the same nozzle, so keep each figure with its stated condition.'), ('p', 'Conversions in this guide are arithmetic only and are labelled as conversions: 1 m³/min is about 35.3 CFM, and 1 mph is about 1.61 km/h. A converted figure is not a second manufacturer rating.')]), ('The four models at a glance', [('table', [['Model', 'Class', 'Max. air volume', 'Max. air speed', 'Weight basis', 'Supply'], ['Makita DUB184Z / DUB184PT', 'Axial handheld', '13 m³/min (about 459 CFM, converted)', '187 km/h (about 116 mph, converted)', 'Skin 2.4 kg; 3.0 kg with BL1860B', 'Z skin tool; PT kit'], ['DEWALT DCBL722B / DCBL722P1', 'Axial handheld', 'Up to 450 CFM (about 12.7 m³/min, converted)', 'Up to 125 mph with concentrator nozzle (about 201 km/h, converted)', 'Not stated on the official US page opened', 'B tool only; P1 kit'], ['Milwaukee 2724-20', 'Axial handheld', '0–450 CFM per manual; high 450, low 295 CFM', '120 mph manufacturer product claim (about 193 km/h, converted)', 'Not stated in the official manual opened', 'Tool only; kit sold separately'], ['Bosch GBL 18V-120', 'Compact jobsite', '120 m³/h = 2.0 m³/min (about 71 CFM, converted)', '270 km/h / 75 m/s (about 168 mph, converted)', '1.1 kg excl. battery', 'Bare tool, accessories included']])]), ('Makita DUB184Z / DUB184PT', [('p', "Makita's Australian official page lists the DUB184Z at 13 m³/min maximum air volume, 187 km/h maximum air velocity, 10.9 N maximum blowing force, 0–18,000 rpm no-load speed and 96 dB noise. Skin weight is 2.4 kg and weight with a BL1860B battery is 3.0 kg; keep those two bases separate. Features listed include a variable-speed trigger with cruise control and XPT dust and moisture protection."), ('p', 'The Z suffix is the skin tool. DUB184PT is a kit version; check the exact regional listing for which batteries and charger are in the box before comparing it with a bare tool.')]), ('DEWALT DCBL722B / DCBL722P1', [('p', "DEWALT's official US page rates the DCBL722B at up to 450 CFM air volume and up to 125 mph with the concentrator nozzle. The concentrator condition belongs with the speed figure; do not quote 125 mph as the open-tube speed. The page lists an axial fan design, variable-speed trigger with speed lock, 62 dB(A) low-noise operation and one concentrator nozzle included."), ('p', 'DCBL722B is tool only, battery and charger sold separately. DCBL722P1 is the kit version. Weight is not stated on the official US page opened, so this guide leaves it Not stated rather than borrowing a retailer figure. 20V MAX is the maximum initial voltage; nominal voltage is 18 V.')]), ('Milwaukee 2724-20', [('p', "Milwaukee's official operator's manual for the 2724-20 lists 18 V DC, M18 battery type, 14,400 no-load rpm and air volume 0–450 CFM, with high speed at 450 CFM and low speed at 295 CFM, a variable-speed trigger, high/low speed control and a lock-on button. The manual does not state an mph figure or a weight, so weight is Not stated here."), ('p', 'Milwaukee product material claims 450 CFM and 120 mph output with a large High Output / High Demand battery fitted. Keep that battery condition with the headline figures: a smaller pack may not deliver the same output or runtime. The 2724-20 is tool only; kits with battery and charger are separate listings.')]), ('Bosch GBL 18V-120: a compact jobsite blower, not a leaf-clearing axial', [('p', "Bosch's official data for the GBL 18V-120 lists 120 m³/h maximum airflow, 270 km/h (75 m/s) maximum air speed, 17,000 rpm no-load speed and 1.1 kg weight excluding battery, with nozzle, extension tube, deep-hole nozzle and dust-collection tube in the scope of delivery on the pages opened."), ('p', "120 m³/h is 2.0 m³/min, about 71 CFM converted — roughly one sixth of the axial models' volume. Its high air speed suits tidying a bench, clearing drill holes and blowing dust from a small area. It is not a substitute for a 450 CFM-class blower for leaves across a yard or slab, and its speed figure must not be read as clearing power.")]), ('Controls, noise and LED', [('p', 'All three axial models list variable-speed control; Makita adds cruise control, DEWALT a speed lock, and Milwaukee high/low settings with lock-on. Low settings matter around mulch, gravel and loose site material that a full-power stream would scatter.'), ('p', 'Noise figures are not on one basis: Makita lists 96 dB, DEWALT lists 62 dB(A) for low-noise operation, and the Milwaukee manual opened does not state a decibel figure. Do not rank noise across different measurement bases; check local rules and site requirements, and wear hearing protection.'), ('p', 'No LED work light is stated for any of the four models on the official material opened. LED is therefore Not stated for all four; do not copy a retailer claim into the specification.')]), ('Battery platform and what is in the box', [('p', 'Buy into the battery platform you already own where possible: Makita 18V LXT, DEWALT 20V MAX (18 V nominal), Milwaukee M18 and Bosch Professional 18V batteries are not interchangeable between brands.'), ('p', 'Bare-tool suffixes matter. DUB184Z, DCBL722B and 2724-20 are tool-only listings, and the Bosch is supplied as a bare tool with accessories; batteries and chargers are separate unless the exact kit listing says otherwise. Runtime depends on battery capacity and speed setting, and none of the official pages opened gives a runtime figure on a common basis, so this guide does not rank runtime.')]), ('Safety', [('p', 'Wear eye and hearing protection and suitable respiratory protection in dust. Never point the nozzle at people, animals or windows, and check the area for stones, wire and other debris that the airstream can throw. Keep the intake clear of clothing and loose material, and do not operate the blower without its tube securely fitted where the manual requires it.'), ('p', "Work with the wind where possible, keep bystanders back, and stop to clear a blockage only with the battery removed. Follow local noise rules and the manufacturer's manual for your exact model and region.")]), ('Common mistakes', [('ul', ["Comparing mph without the nozzle: DEWALT's 125 mph needs the concentrator nozzle fitted.", "Reading Bosch's 270 km/h as leaf-clearing power: at about 71 CFM converted, volume is compact-jobsite class.", 'Mixing m³/h with m³/min: Bosch 120 m³/h is 2.0 m³/min, not 120 m³/min.', "Quoting Milwaukee's headline output without its large-battery condition.", 'Comparing skin weight with weight including a battery, or filling a Not stated weight from a retailer listing.', 'Assuming a bare tool includes a battery and charger because a kit with a similar name exists.'])]), ('FAQ', [('p', "**Which figure matters more, CFM or mph?** Volume moves piles of leaves and debris; speed loosens stuck material. For broad clearing, volume usually decides how fast the area clears, provided the speed figure's nozzle condition is understood."), ('p', '**Is the Bosch GBL 18V-120 a leaf blower?** It is a compact jobsite blower for tidying and drill-hole cleaning. At 120 m³/h it is not in the 450 CFM axial class.'), ('p', '**Does a bare tool include a battery?** No. Check the exact suffix and listing: skin and tool-only versions need a compatible battery and charger separately.'), ('p', '**Why is weight Not stated for two models?** The official pages opened did not state it on a clear basis, so this guide does not borrow retailer figures.')]), ('Official sources checked 2026-12-25', [('ul', ['Makita DUB184Z: https://makita.com.au/commercial-cleaning/by-category/blowers/dub184z-18v-brushless-blower', 'DEWALT DCBL722B: https://www.dewalt.com/en-us/product/dcbl722b/20v-max-xr-brushless-cordless-handheld-blower-tool-only', "Milwaukee 2724-20 operator's manual: https://documents.milwaukeetool.com/58-14-0088d1.pdf", 'Bosch GBL 18V-120 official data: https://www.bosch-professional.com/gb/en/cordless-blowers-2532947-ocs-c/'])])], 'related': ['best-jobsite-fans-ventilation', 'best-dust-extractors-vacuums-construction', 'best-hearing-protection-construction', 'best-safety-glasses-construction'], 'faqs': [('Which figure matters more, CFM or mph?', "Volume moves piles of leaves and debris; speed loosens stuck material. For broad clearing, volume usually decides how fast the area clears, provided the speed figure's nozzle condition is understood."), ('Is the Bosch GBL 18V-120 a leaf blower?', 'It is a compact jobsite blower for tidying and drill-hole cleaning. At 120 m³/h it is not in the 450 CFM axial class.'), ('Does a bare tool include a battery?', 'No. Check the exact suffix and listing: skin and tool-only versions need a compatible battery and charger separately.'), ('Why is weight Not stated for two models?', 'The official pages opened did not state it on a clear basis, so this guide does not borrow retailer figures.')], 'criteria': [], 'picks': [], 'mistakes': []}, {'slug': 'how-to-choose-cordless-hedge-trimmer', 'title': 'How to Choose a Cordless Hedge Trimmer for Outdoor Work', 'desc': 'Compare cordless hedge trimmers by blade length, branch diameter, stroke rate, battery platform and weight basis from manufacturer specifications.', 'cat': 'Outdoor & Workwear', 'published': '2026-12-25', 'intro': 'A hedge trimmer is chosen on numbers that are often confused: blade length, tooth opening or blade gap, maximum branch diameter, and strokes per minute (spm). They are not interchangeable. A wide blade gap does not prove the tool is rated to cut branches of that diameter, and a high stroke rate does not by itself prove a clean cut in thick, woody growth.', 'intro_extra': [], 'sections': [('The four models compared', [('ul', ['Makita DUH602Z (kit DUH602PT), 18V LXT, 600 mm blade.', 'DEWALT DCHT870B (kit DCHT870T1), 60V MAX, 26 in blade.', 'Milwaukee 2726-20, M18, 24 in blade.', 'Bosch GHE18V-60-2N, 18V, 24 in blade.']), ('p', 'Specifications below were checked on manufacturer pages and manuals on 2026-12-25. Regional listings differ; check the exact SKU in your market before ordering.')]), ('Blade length and branch diameter', [('p', 'Blade length sets how much hedge face you cover per pass: 600 mm / 24 in class tools suit most boundary hedges, while the DEWALT 26 in blade covers slightly more per sweep at the cost of a longer, heavier-feeling tool.'), ('p', "Maximum branch diameter is the rated cutting limit. Makita states 21.5 mm maximum branch diameter with a 35 mm tooth interval. Milwaukee's manual states 3/4 in (19 mm) cutting capacity. Bosch states branches up to 3/4 in thick for the US model, with a 23 mm tooth opening on the European data sheet. DEWALT states a 1-1/4 in blade gap; a maximum branch diameter is Not stated on the official page opened, so do not read the gap as a branch rating.")]), ('Stroke rate', [('p', 'Makita offers three speeds: 0-2,000 / 0-3,600 / 0-4,400 spm, useful for slowing down on delicate growth. DEWALT and Milwaukee state up to 3,400 spm. Bosch US states 2,800 spm single speed; the European GHE 18V-60 data sheet states 3,000 spm nominal. These are regional variants, kept separate rather than merged.'), ('p', 'Stroke rate is a no-load figure. It does not rank cutting quality on its own: tooth geometry, blade sharpness and how steadily you sweep matter as much in woody material.')]), ('Battery platform and what is in the box', [('p', 'Makita DUH602Z is the skin tool; the Australian DUH602PT kit includes one 5.0Ah BL1850B battery and a DC18RD dual-port rapid charger. DEWALT DCHT870B is tool only on the 60V MAX system (nominal 54V); battery and charger are sold separately, and kit contents for DCHT870T1 were Not stated on the official page opened. Milwaukee 2726-20 is the M18 tool-only catalogue number; battery and charger are separate. Bosch GHE18V-60-2N is the bare tool; kit suffixes add battery and charger, so check the exact suffix.'), ('p', 'Runtime claims depend on the battery fitted and hedge density. Compare them only with the battery named.')]), ('Weight, LED and handling', [('p', 'Weight bases differ and are not ranked here. Makita lists 3.9 kg skin weight and 4.5 kg with a BL1860B battery. Bosch US lists 6.6 lb with the basis not stated; the European data sheet lists 3 kg excluding battery. DEWALT and Milwaukee weight is Not stated on the official material opened; retailer figures were not used.'), ('p', 'No LED work light is stated for any of the four models on the official material opened, so LED is Not stated across the table. A battery charge indicator is not a work light.'), ('p', 'Check handle layout in person where possible: wrap-around and multi-position handles change how vertical faces feel over a long session.')]), ('Comparison table', [('table', [['Model', 'Blade', 'Max branch', 'Stroke rate', 'Weight basis', 'LED'], ['Makita DUH602Z', '600 mm', '21.5 mm', '0-2,000/3,600/4,400 spm', '3.9 kg skin; 4.5 kg with BL1860B', 'Not stated'], ['DEWALT DCHT870B', '26 in', 'Not stated (1-1/4 in blade gap)', 'up to 3,400 spm', 'Not stated', 'Not stated'], ['Milwaukee 2726-20', '24 in', '3/4 in (19 mm)', '3,400 spm', 'Not stated', 'Not stated'], ['Bosch GHE18V-60-2N', '24 in', 'up to 3/4 in', '2,800 spm (US)', '6.6 lb, basis not stated', 'Not stated']]), ('p', 'European Bosch data (3,000 spm, 23 mm tooth opening, 3 kg excl. battery) is a regional variant, not merged into the US row.')]), ('Which suits which hedge', [('p', "For mixed boundary hedges with some woody growth, start from the stated branch rating, not the tooth opening: Makita's 21.5 mm rating and three speeds suit varied material. For long straight faces where coverage per pass matters and you already own 60V MAX batteries, the DEWALT 26 in blade is the coverage option, noting its branch rating is Not stated. M18 owners get a straightforward 24 in / 3/4 in specification from Milwaukee's manual. Bosch adds anti-blocking technology aimed at jams in branches up to 3/4 in."), ('p', 'If most stems exceed the rated diameter, use loppers or a pruning saw first; forcing a trimmer through oversize wood dulls teeth and stalls the drive.')]), ('Safety', [('p', 'Wear eye protection, hearing protection and gloves; check for hidden wire, fencing and nesting wildlife before cutting. Keep both hands on the handles, keep the blade away from your body and legs, and never reach across a moving blade to clear clippings. Remove the battery before clearing a jam, cleaning, or fitting the blade cover. Work from stable footing rather than overreaching from a ladder, and keep other people and animals clear of falling cuttings. Let the blade stop fully before setting the tool down; blades can coast after switch-off.')]), ('Common mistakes', [('ul', ['Reading blade gap or tooth opening as a branch-diameter rating. They describe the opening between teeth, not the rated cut.', 'Comparing weights across different bases: skin weight, weight with a named battery, and basis-not-stated figures are not the same measurement.', 'Assuming a kit suffix means the same contents in every region. Battery count, capacity and charger vary by market.', 'Comparing runtime without the battery named, or stroke rate as if it were measured cutting speed in wood.', 'Buying a second battery platform for one tool when a same-platform model meets the branch rating.'])]), ('FAQ', [('p', '**Is a 24 in blade enough?** For most domestic and boundary hedges, yes; longer blades help on wide tops but add length to control on vertical faces.'), ('p', "**Can it cut branches as thick as the blade gap?** Only up to the manufacturer's stated maximum branch diameter. Where that figure is Not stated, do not substitute the gap."), ('p', '**Do these models have an LED work light?** Not stated for any of the four on the official material opened.'), ('p', '**Bare tool or kit?** Bare tool suits existing platform owners; a kit only makes sense if the included battery capacity and charger match your other tools. Check the exact suffix.')]), ('Official sources (checked 2026-12-25)', [('ul', ['Makita DUH602Z: https://makita.com.au/outdoor-power-equipment/lxt-18v-36v/hedge-trimmers/duh602z-18v-brushless-hedge-trimmer-600mm', 'Makita DUH602PT kit: https://makita.com.au/cordless/combos-kits/18v-single-tool-kits/hedge-trimmers/duh602pt-18v-brushless-hedge-trimmer-600mm-kit', 'DEWALT DCHT870B: https://www.dewalt.com/en-us/product/dcht870b/60v-max-26-brushless-cordless-hedge-trimmer-tool-only', 'Milwaukee 2726-20 manual: https://documents.milwaukeetool.com/58-14-0054d3.pdf', 'Bosch GHE18V-60-2N18X: https://www.boschtools.com/us/en/products/ghe18v-60-2n18x-06008C9111'])]), ('Before you order', [('p', "Before ordering, recheck the exact SKU, kit contents and regional specification on the manufacturer's page. Figures marked Not stated were not stated on the official material opened for this guide and should not be filled in from retailer listings.")])], 'related': ['best-utility-knives-construction', 'best-work-gloves-rebar-concrete', 'best-safety-glasses-construction', 'best-hearing-protection-construction'], 'faqs': [('Is a 24 in blade enough?', 'For most domestic and boundary hedges, yes; longer blades help on wide tops but add length to control on vertical faces.'), ('Can it cut branches as thick as the blade gap?', "Only up to the manufacturer's stated maximum branch diameter. Where that figure is Not stated, do not substitute the gap."), ('Do these models have an LED work light?', 'Not stated for any of the four on the official material opened.'), ('Bare tool or kit?', 'Bare tool suits existing platform owners; a kit only makes sense if the included battery capacity and charger match your other tools. Check the exact suffix.')], 'criteria': [], 'picks': [], 'mistakes': []}]

# --- bk batch9 2026-12-25: string trimmer, chainsaw, welding helmet, fire extinguisher, gas detector, SRL ---
# --- bk batch9 2026-12-25: string trimmer, chainsaw (Outdoor); welding helmet, fire extinguisher, four-gas detector, SRL (Safety) ---
ARTICLES += [{'slug': 'how-to-choose-cordless-string-trimmer', 'title': 'How to Choose a Cordless String Trimmer for Site and Yard Work', 'desc': 'Compare cordless string trimmers by swath, line diameter, speed, head type and battery platform using manufacturer specifications.', 'cat': 'Outdoor & Workwear', 'published': '2026-12-25', 'intro': 'A string trimmer is for edges a mower cannot reach: fence lines, kerbs, posts, slopes and overgrown corners. Headline numbers only help with their conditions. This guide compares four models from manufacturer specifications checked 2026-12-25, not hands-on testing.', 'intro_extra': [], 'sections': [('The four models at a glance', [('p', 'Makita GRU07T (40V max XGT kit): 18 in swath, 0–5,700 RPM, .105 in line pre-loaded, dual-rotation rapid-load bump-and-feed head, loop handle. Kit includes two 5.0Ah batteries and charger. DEWALT DCST975B (60V MAX*, tool only): 16.5 in swath, .095 and .105 in line capability, 3 speed settings with LED dashboard. Battery and charger sold separately; RPM and weight not stated on the official product page opened. Milwaukee 2825-21ST (M18 FUEL kit): 14–16 in swath, 0–4,900 / 0–6,200 RPM, .080/.095 in line, QUIK-LOK split-boom power head. Kit includes XC8.0 battery and rapid charger. Bosch GRT 18V-33 (18V, bare variant): 33 cm (about 13 in) cutting diameter, 2.4 mm line, Pro Tap head, 3.5 kg excluding battery. A smaller, lighter class than the other three — compare it as such, not as a like-for-like rival.')]), ('Comparison table (manufacturer specs, checked 2026-12-25)', [('table', [['Model', 'Swath', 'Line', 'Speed', 'Head/feed', 'Supply'], ['Makita GRU07T', '18 in', '.105 in pre-loaded', '0–5,700 RPM', 'Rapid-load bump & feed, dual rotation', 'Kit, 2×5.0Ah + charger'], ['DEWALT DCST975B', '16.5 in', '.095/.105 in', '3 settings; RPM not stated', 'Not stated on page opened', 'Tool only'], ['Milwaukee 2825-21ST', '14–16 in', '.080/.095 in', '0–4,900/0–6,200 RPM', 'Easy Load, QUIK-LOK attachment', 'Kit, XC8.0 + charger'], ['Bosch GRT 18V-33', '33 cm', '2.4 mm', '4,500–6,400 RPM (data sheet)', 'Pro Tap', 'Bare variant; plant protector, spool, strap'], ["Weight: Makita 13.5 lb with battery / 10.6 lb without; Bosch 3.5 kg excl. battery; DEWALT and Milwaukee weight not stated on the official pages opened, so no weight ranking is made. LED work light: not stated for any of the four; DEWALT's LED dashboard shows speed setting and state of charge — it is not a work light."]])]), ('Cutting swath: wider is faster, not always better', [('p', "Swath is the diameter of the cutting circle. Makita's 18 in and DEWALT's 16.5 in clear fence lines and open edges in fewer passes, but a wider circle is harder to thread between plants, posts and kerb stones, and it draws more power in dense growth. Milwaukee's 14–16 in range lets you run the narrower setting for control and runtime, then open it up for open ground. Bosch's 33 cm (about 13 in) suits medium gardens and tidy edges; on long overgrown boundaries it will simply take more passes. Match swath to the tightest work you do weekly, not the largest area you might clear once. Where a maker gives a range, check whether the guard, line length or a setting changes it before comparing with a fixed figure.")]), ('Line diameter and head type', [('p', "Thicker line (.095–.105 in, or 2.4 mm) survives fence wire, kerbs and woody stems longer, but needs more power to keep speed and can leave a rougher finish on fine grass. Thinner line (.080 in) cuts cleanly and sips power, yet breaks faster on hard edges. DEWALT and Milwaukee accept two diameters, so you can swap by task; Makita ships .105 in pre-loaded; Bosch specifies 2.4 mm. Only use diameters the manual lists — oversize line overloads the motor and guard. Head design decides downtime. Bump-and-feed (Makita rapid load) and Pro Tap (Bosch) advance line when tapped; Milwaukee's Easy Load head is built for fast reloading. Check how line is wound, whether the spool opens without tools, and whether replacement heads are listed as accessories before you buy.")]), ('Speed, torque claims and runtime conditions', [('p', "RPM is no-load head speed unless stated otherwise. Milwaukee quotes two ranges (0–4,900 / 0–6,200) for its speed settings; Makita 0–5,700 variable; Bosch 4,500–6,400 on its data sheet; DEWALT gives 3 settings without an RPM figure on the page opened, so do not rank it by RPM. Higher RPM with a wide swath gives higher line tip speed, but dense growth needs torque to hold speed — makers express this differently (Makita: power of a 35cc gas trimmer; DEWALT: up to 30% more power and 67% more max torque vs a 28.4cc gas trimmer, conditions in its footnotes). Those comparisons use different reference machines and cannot be ranked against each other. Runtime claims likewise carry battery and mode conditions — DEWALT's up to 69 min is no-load, ECO mode, with a DCB612 battery sold separately. Always read the footnote before comparing minutes.")]), ('Battery platform and kit contents', [('p', 'These four sit on four different platforms: Makita 40V max XGT, DEWALT 60V MAX* (54V nominal), Milwaukee M18, Bosch Professional 18V (also AMPShare). Batteries do not interchange between them, so the platform you already own often decides the shortlist. Then check exactly what the SKU includes. GRU07T is a kit with two 5.0Ah batteries, charger, trimmer head and shoulder strap listed. 2825-21ST includes power head, trimmer attachment, XC8.0 battery and rapid charger. DCST975B is tool only — battery and charger are separate purchases, and its runtime figure assumes a specific large battery. The Bosch variant checked includes plant protector, spool assembly and strap, with battery recommendation ≥4.0Ah; confirm whether a battery is in the box for the exact variant you order. Suffixes matter: the same base model in kit and bare form is a different purchase.')]), ('Weight, balance and handles', [('p', "Compare weights only on the same basis. Makita states 13.5 lb with battery and 10.6 lb without; Bosch states 3.5 kg excluding battery; DEWALT and Milwaukee did not state weight on the official pages opened, so this guide does not rank all four by weight. A rear-motor layout (Milwaukee) or a shoulder strap (Makita kit, Bosch variant) changes how weight feels over an hour more than a small spec difference. Loop handles suit edging and slopes; bike handles suit long straight runs but none of these four is specified with one on the pages checked. If you will carry the tool between plots, check overall length and whether the shaft splits — Milwaukee's QUIK-LOK power head separates from the attachment and also drives edger, hedge trimmer and pole saw attachments, which can replace separate tools.")]), ('Which one for which work', [('p', 'Large sites, long boundaries, thick overgrowth: Makita GRU07T — widest swath here, .105 in line, dual rotation to throw clippings away from paths, and two batteries in the kit for rotation. DEWALT DCST975B fits the same heavy work if you already run 60V MAX* batteries; budget separately for battery and charger, and note its RPM and weight are not stated on the page checked. Mixed grounds work on an existing M18 fleet: Milwaukee 2825-21ST — adjustable swath, two line diameters, and a power head that takes other attachments. Medium gardens, tidy edges, noise-sensitive areas: Bosch GRT 18V-33 — lightest stated bare weight, plant protector for edges near trunks and walls, smaller swath. It is not the tool for clearing long overgrown boundaries quickly. In every case, confirm regional variant, plug/charger type and warranty terms for your country before ordering.')]), ('Safety', [('p', "A spinning line throws stones, wire and glass at eye height. Wear sealed eye protection, long trousers, closed boots and gloves; use hearing protection where the manual or site rules require it. Keep people and animals outside the distance the manual specifies, and stop the head fully before clearing tangled line — remove the battery first. Never fit metal blades, wire or chain heads unless the manufacturer lists them for that exact model; a string trimmer guard is not rated for blade use. Check the area for hidden wire, irrigation pipe and cable before cutting, keep the guard fitted, and do not trim in standing water or heavy rain unless the tool's ingress rating and manual allow it (Makita states IPX4; the others did not state a rating on the pages checked). Store batteries dry, and inspect line, head and guard before each use.")]), ('Common mistakes', [('p', '1. Comparing a bare-tool weight with a with-battery weight, or a kit price with a tool-only price. Always match the basis and SKU suffix. 2. Treating an LED dashboard or charge indicator as an LED work light. None of these four states a work light on the pages checked. 3. Ranking gas-equivalency claims against each other. 35cc-equivalent and “30% more than 28.4cc” use different references and test conditions. 4. Fitting thicker line than specified to stop breakage. It slows the head, heats the motor and can void warranty; fix technique and guard position first. 5. Buying the widest swath for a small, planted garden. Control and finish suffer, and line consumption rises. 6. Assuming runtime minutes are under load. No-load, ECO-mode figures with a named large battery are best-case, not a working-day promise.')]), ('FAQ', [('p', "Can a string trimmer replace a brush cutter? For grass and light weeds, yes. For woody stems and saplings, use a brush cutter with a rated blade — do not improvise blades on a trimmer head. What line diameter should I start with? The diameter the maker pre-loads or lists first (.105 in Makita, .095 in DEWALT/Milwaukee, 2.4 mm Bosch), then adjust only within the manual's list. Is 18V enough? For medium areas, a modern 18V model like the Bosch is designed for exactly that; large overgrown sites favour the higher-voltage, wider-swath models and spare batteries. Do I need a spare battery? If your trimming runs longer than one charge in your conditions, yes — and a second battery in a kit (Makita) can be worth more than a small spec advantage. Runtime varies with grass density, line length and speed setting, so treat maker minutes as conditional.")]), ('Before you buy: checklist', [('ul', ['Platform: which batteries and chargers do you already own, and are they the same voltage family?', 'SKU: kit or tool only? Exactly which battery, charger, head, strap and guard are in the box?', 'Swath and line: does the cutting width suit your tightest edges, and is replacement line in the specified diameter easy to source?', 'Weight basis: bare or with battery — and is a strap included?', 'Attachments: if split-boom, which attachments are listed for that power head in your region?', "Support: spare heads, spools and guards listed as accessories? Warranty length and service route in your country? Specifications change by region and production run. Re-check the exact SKU on the manufacturer's page before ordering, and keep the manual's line, guard and PPE requirements as the final word."])]), ('Sources (official pages checked 2026-12-25)', [('p', 'Makita GRU07T: https://makitatools.com/products/details/GRU07T DEWALT DCST975B: https://www.dewalt.com/en-us/product/dcst975b/60v-max-16-12-in-brushless-cordless-string-trimmer-tool-only Milwaukee 2825-21ST: https://www.milwaukeetool.com/2825-21st Bosch GRT 18V-33: https://www.bosch-pt.com.sg/sg/en/products/grt-18v-33-06008D0000 (speed range from Bosch product data sheet) Fields marked not stated were not stated on the official pages opened; they may appear in manuals or other regional pages.')])], 'related': ['how-to-choose-cordless-hedge-trimmer', 'how-to-choose-cordless-leaf-blower', 'how-to-choose-cordless-pressure-washer'], 'faqs': [('Can a string trimmer replace a brush cutter?', 'For grass and light weeds, yes. For woody stems and saplings, use a brush cutter with a rated blade — do not improvise blades on a trimmer head.'), ('What line diameter should I start with?', "The diameter the maker pre-loads or lists first (.105 in Makita, .095 in DEWALT/Milwaukee, 2.4 mm Bosch), then adjust only within the manual's list."), ('Is 18V enough?', 'For medium areas, a modern 18V model like the Bosch is designed for exactly that; large overgrown sites favour the higher-voltage, wider-swath models and spare batteries.'), ('Do I need a spare battery?', 'If your trimming runs longer than one charge in your conditions, yes — and a second battery in a kit (Makita) can be worth more than a small spec advantage. Runtime varies with grass density, line length and speed setting, so treat maker minutes as conditional.')], 'criteria': [], 'picks': [], 'mistakes': []}, {'slug': 'how-to-choose-cordless-chainsaw', 'title': 'How to Choose a Cordless Chainsaw for Site and Grounds Work', 'desc': 'Compare cordless chainsaws by bar length, chain pitch and gauge, chain speed, brake and oiling systems, battery platform and weight basis, using manufacturer specifications.', 'cat': 'Outdoor & Workwear', 'published': '2026-12-25', 'intro': 'This guide compares four rear-handle models from manufacturer specifications checked on 2026-12-25: Makita DUC355Z / DUC355PT2, DEWALT DCCS670B / DCCS670X1, Milwaukee 2727-20 and Bosch GKE 18V-40. It is not hands-on testing, and no model is ranked. Where an official page does not state a figure, this guide says Not stated rather than borrowing a retailer number.', 'intro_extra': [], 'sections': [('Start with the work, not the bar', [('p', 'For storm clearance, sleepers, fence posts, firewood and occasional small-tree work on the ground, a 14–16 in rear-handle saw is the usual class. A longer bar does not make a saw more powerful: it adds reach and weight, needs more chain to tension and oil, and puts more of the bar where kickback can start. Match the bar to the largest diameter you cut regularly, not the largest you can imagine.')]), ('Bar length, pitch, gauge and drive links', [('p', "Bar length alone does not identify a replacement chain. You need pitch (distance between drive links), gauge (drive-link thickness) and drive-link count together, plus the bar mount. The four saws here illustrate why: Makita lists a 350 mm bar with a 3/8 in / 0.043 in standard chain; Milwaukee's manual lists 3/8 in pitch and 56 chain teeth for the 16 in setup; Bosch's Professional page lists 0.325 in pitch and 1.1 mm gauge for the 40 cm bar, while a Bosch product data sheet lists 3/8 in pitch — that conflict is preserved in the table below, so confirm pitch against the exact article number before ordering chain. DEWALT's US product page does not state pitch, gauge or drive links: Not stated.")]), ('Chain speed and power claims', [('p', "Chain speed is a no-load specification, not a cutting-rate promise. Makita states 20 m/s (1,200 m/min) for the twin-18V DUC355. Milwaukee's manual states 2,440 ft/min (12.4 m/s). Bosch states 12.4 m/s. DEWALT's US product page does not state chain speed: Not stated, and retailer figures are not used here. Petrol-equivalent claims (Makita lists 30 cc equivalent performance) are manufacturer framing, not a measured equivalence, and cuts-per-charge claims only mean something with their wood size and battery stated — DEWALT's up-to-70-cuts claim is tied to a 6x6 in pressure-treated pine beam; read any such claim with its conditions attached.")]), ('Brakes, oiling and tensioning', [('p', 'Every saw here has a chain brake: Makita lists a kickback brake, DEWALT a chain brake for kickback protection, Bosch an electronic motor brake plus kickback brake on the US listing, and Milwaukee a chain brake in its manual. A brake reduces harm; it does not prevent kickback. Automatic oiling is standard across the four, with Makita listing adjustable oiling and a 200 ml tank, Milwaukee a 6.7 oz (200 ml) tank, and Bosch a translucent tank. Tensioning differs: DEWALT is tool-free, Makita uses captive bar nuts, Bosch and Milwaukee use a scrench. Check oil level and tension before every session; a dry or slack chain wears the bar and raises kickback risk.')]), ('Battery platform and kit contents', [('p', 'Suffixes decide what is in the box. Makita DUC355Z is the skin tool; DUC355PT2 adds two 5.0Ah batteries and a dual-port rapid charger, and the saw needs two 18V packs together. DEWALT DCCS670B is tool only on the FLEXVOLT platform (60V MAX is maximum initial voltage; nominal 54V); DCCS670X1 is the kit with battery and charger. Milwaukee 2727-20 is tool only on M18. Bosch GKE 18V-40 variants include chain cover and scrench; battery recommendation is 5.5Ah or above, and US kit suffixes differ from the Professional bare variant — confirm the exact article number. Bar oil is a separate consumable unless a listing states otherwise.')]), ('Weight basis and LED', [('p', "Weights are not on one basis, so this guide does not rank by weight. Makita lists 4.2 kg skin weight; its manual gives a net-weight range depending on battery combination. DEWALT's US page does not state weight: Not stated. Milwaukee's opened manual extract does not state a usable weight figure here: Not stated. Bosch's Professional page does not state weight; a US kit listing shows 8.1 lb with the basis not stated. Compare only like with like: skin, with battery, or with bar, chain and oil. None of the four official pages opened states an LED work light: LED Not stated for all four. Do not plan low-light cutting around a light the manufacturer does not list. A chainsaw is a cutting tool with a responsibility attached: decide first whether the work is ground-based limbing, bucking and timber cutting, or climbing work that needs a top-handle saw and training.")]), ('Comparison table (manufacturer specifications)', [('table', [['Model', 'Bar', 'Chain pitch / gauge', 'Chain speed', 'Supply basis'], ['Makita DUC355Z / PT2', '350 mm', '3/8 in / 0.043 in', '20 m/s', 'Z skin; PT2 kit 2x5.0Ah + dual charger'], ['DEWALT DCCS670B / X1', '16 in low-kickback', 'Not stated on US page', 'Not stated on US page', 'B tool only; X1 kit'], ['Milwaukee 2727-20', '16 in', '3/8 in / gauge Not stated in manual extract; 56 teeth', '12.4 m/s', 'Tool only'], ['Bosch GKE 18V-40', '40 cm', '0.325 in / 1.1 mm (data sheet lists 3/8 in — conflict)', '12.4 m/s', 'Variant-dependent; cover + scrench'], ['Model', 'Brake / oiling / tensioning', 'Weight basis', 'LED'], ['Makita DUC355', 'Kickback brake; adjustable oiling, 200 ml; captive bar nuts', '4.2 kg skin', 'Not stated'], ['DEWALT DCCS670', 'Chain brake; auto-oiling; tool-free tensioning', 'Not stated on US page', 'Not stated'], ['Milwaukee 2727-20', 'Chain brake; auto oiler, 200 ml; scrench tensioning', 'Not stated here', 'Not stated'], ['Bosch GKE 18V-40', 'Motor brake + kickback brake (US listing); auto oiling; scrench', 'Professional page Not stated; US kit 8.1 lb basis not stated', 'Not stated']]), ('p', 'Read the table as a specification check, not a ranking. Chain speed, weight and cuts-per-charge are measured on different bases, and two cells are explicit conflicts or gaps to resolve against the exact SKU before buying chain, bar or batteries.')]), ('Safety essentials', [('p', "Treat every start as a live chain. Wear chainsaw-rated leg protection or chaps, cut-resistant gloves, eye protection, hearing protection and boots with grip and toe protection; see our guides to work gloves, hearing protection, safety glasses and waterproof work boots. Keep two hands on the saw, thumbs wrapped, body to the side of the bar line, and footing secure. Kickback happens when the bar tip contacts wood or is pinched: keep the tip clear, never cut with the upper tip quadrant, and let the chain reach speed before contact. Engage the chain brake when moving between cuts, remove the battery before tensioning, clearing a jam or changing chain, and fit the bar cover for transport and storage. Plan the cut before starting: support the log so the kerf opens rather than pinches, keep bystanders and animals well clear, and never cut overhead, from a ladder, or one-handed with a rear-handle saw. Stop and reassess on hung-up trees, tensioned limbs, nails or wire in timber, and any cut you cannot finish with stable footing. A dull chain is a safety fault, not an inconvenience: it forces pressure, heats the bar and increases kickback. Sharpen or replace on schedule, keep depth gauges to the chain maker's setting, and never lower them for faster cutting.")]), ('Common mistakes', [('ul', ['Buying by bar length alone, then discovering replacement chain needs pitch, gauge and drive-link count you never recorded.', 'Comparing skin weight with with-battery weight, or a US kit weight whose basis is not stated.', 'Reading 60V MAX as nominal voltage; DEWALT states nominal 54V.', 'Assuming a bare-tool suffix includes battery, charger or bar oil.', 'Treating cuts-per-charge or petrol-equivalent claims as measured results without their stated conditions.', 'Using a rear-handle ground saw in a tree, overhead or one-handed.', 'Skipping oil and tension checks because the saw is battery powered and quiet.'])]), ('FAQ', [('p', '**14 in or 16 in bar?** Choose for the diameter you cut regularly. A 14 in saw is lighter to handle for limbing; 16 in suits larger logs and sleepers. Neither makes the motor stronger.'), ('p', '**Can I fit a longer bar later?** Only a bar and chain combination the manufacturer lists for that exact model, with pitch, gauge, drive links and oiler capacity matched. Bar length alone is not compatibility.'), ('p', "**Is tool-only cheaper?** Only if you already own the platform's batteries and charger in the capacity the saw needs. Twin-pack and high-capacity requirements change the arithmetic; this guide states no prices."), ('p', '**Does a chain brake make kickback safe?** No. It helps stop the chain after reaction starts. Tip awareness, stance, sharp chain and correct tension are the prevention.')]), ('Official sources checked 2026-12-25', [('ul', ['Makita Australia DUC355PT2 kit page (tool DUC355Z): makita.com.au', 'DEWALT US DCCS670B product page: dewalt.com', 'Milwaukee 2727-20 operator manual: documents.milwaukeetool.com/58-14-2727D4.pdf', 'Bosch Professional GKE 18V-40 page: bosch-professional.com; Bosch US GKE18V-40N18X listing: boschtools.com Specifications may differ by country and variant; confirm the exact SKU before ordering.'])])], 'related': ['best-work-gloves-rebar-concrete', 'best-hearing-protection-construction', 'best-safety-glasses-construction', 'best-waterproof-work-boots', 'how-to-choose-cordless-hedge-trimmer', 'how-to-choose-cordless-leaf-blower'], 'faqs': [('14 in or 16 in bar?', 'Choose for the diameter you cut regularly. A 14 in saw is lighter to handle for limbing; 16 in suits larger logs and sleepers. Neither makes the motor stronger.'), ('Can I fit a longer bar later?', 'Only a bar and chain combination the manufacturer lists for that exact model, with pitch, gauge, drive links and oiler capacity matched. Bar length alone is not compatibility.'), ('Is tool-only cheaper?', "Only if you already own the platform's batteries and charger in the capacity the saw needs. Twin-pack and high-capacity requirements change the arithmetic; this guide states no prices."), ('Does a chain brake make kickback safe?', 'No. It helps stop the chain after reaction starts. Tip awareness, stance, sharp chain and correct tension are the prevention.')], 'criteria': [], 'picks': [], 'mistakes': []}, {'slug': 'how-to-choose-auto-darkening-welding-helmet', 'title': 'How to Choose an Auto-Darkening Welding Helmet for Site Work', 'desc': 'Compare auto-darkening welding helmets by shade range, switching speed, arc sensors, optical class, grind mode and battery, using manufacturer specifications.', 'cat': 'Safety Gear', 'published': '2026-12-25', 'intro': 'An auto-darkening welding helmet is eye and face protection first and a viewing window second. The filter darkens when the arc strikes, but the shell, cover lenses and standards marking are what make it protective equipment. This guide compares four current manufacturer models on published specifications only. It is not hands-on testing, and it does not rank a winner.', 'intro_extra': [], 'sections': [('The four helmets at a glance', [('p', '3M Speedglas 9100 series: dark shades 5 and 8-13, light state shade 3, three arc sensors, switching 0.1 ms at +23 C, grind, tack and lock-in modes, two CR2032 batteries. Filter sizes differ: 9100V 45 x 93 mm, 9100X 54 x 107 mm, 9100XX 72 x 107 mm, so check which filter a listing actually contains. Lincoln Electric VIKING 3350: variable shade 5-13, light state shade 3.5, four arc sensors, switching 1/25,000 second, external grind control, one CR2450 battery with solar assist, viewing area 95 x 85 mm, weight 595 g in black.'), ('p', 'Miller Digital Elite (current ClearLight 4x version): weld shade 8-13, cut shade 5-8, grind shade 2.5, X-Mode 8-13, light state 2.5, four sensors, switching 1/25,000 second, viewing area 9.2 sq in, weight 495 g. Older Digital Elite sheets list light state 3.0 and 510 g, so match the stock number and sheet date before comparing. ESAB Sentinel A60: shade 5-13 in 0.5 increments, passive shade 3, four arc sensors, external grind button, nine memory settings, two CR2450 batteries with solar backup, viewing area 118 x 71 mm, weight 644 g. ESAB material has shown both 0.04 ms and 1/25,000 second (0.04 ms is the same figure expressed differently; older sheets showing 0.08 ms should not be mixed with the current page).')]), ('Shade range and light state', [('p', 'Dark shade is chosen for the process and current, following the helmet manual and your welding procedure, not by preference alone. A wider stated range is useful only if the modes are real: Miller separates weld, cut and grind shades, while Lincoln and ESAB state a continuous 5-13 range. Light state shade affects how well you see the joint before striking: 2.5 or 3 is brighter than 3.5, but a brighter light state is not extra protection. Permanent UV/IR protection is stated separately by manufacturers and should not be confused with the visible shade number.')]), ('Switching speed and sensors', [('p', 'Switching figures here are manufacturer ratings at stated conditions, for example 3M states 0.1 ms at +23 C. Do not convert every brand figure into a league table: test conditions and rounding differ, and all four are far faster than a blink. Sensor count matters in awkward positions where one sensor can be shadowed by the workpiece. Three sensors on the Speedglas 9100 and four on the other three is a layout difference, not proof that one helmet will never miss an arc. Sensitivity and delay controls help with low-amp TIG, tack welding and bright surroundings; check the stated TIG rating, such as Lincoln at 2 amps and above and Miller at 5 amps and below, against your actual work.')]), ('Optical class: EN 379 is not ANSI Z87.1', [('p', 'The four-number optical class, for example 1/1/1/1 or 1/1/1/2, is an EN 379 classification covering optical class, diffusion of light, variation in luminous transmittance and angle dependence. ANSI Z87.1 is a separate eye-protection standard with its own marking. A helmet can carry both, one, or regional equivalents such as CSA Z94.3. Keep them separate in any comparison: 3M technical data lists EN 379 class 1/1/1/2 for 9100 filters and ANSI Z87.1 approvals; Lincoln lists 1/1/1/1 with ANSI Z87.1 and CSA Z94.3; Miller lists 1/1/1/2 with ANSI Z87.1+ and CSA on the current sheet; ESAB lists 1/1/1/1 with EN 175, EN 379, EN 166, ANSI Z87.1 and CSA Z94.3. Buy the marking your site and country require, and verify it on the exact SKU.')]), ('Grind mode', [('p', 'Grind mode holds the filter light for grinding and inspection. Check how it is switched and how you know it is active: external buttons on the Lincoln and ESAB, a dedicated grind shade on the Miller, and grind mode among the Speedglas special modes. The risk is forgetting to leave grind mode before welding. A clear indicator and a control you can operate with gloves matter more than the feature name. Grind mode is not a substitute for safety glasses under the helmet where your risk assessment requires them.')]), ('Battery, cover lenses and running costs', [('p', 'All four use replaceable lithium coin cells, some with solar assist: 3M two CR2032, Lincoln one CR2450, Miller CR2450, ESAB two CR2450. Solar assist is not a reason to ignore a low-battery warning. Budget for outside and inside cover lenses from day one, confirm the exact part numbers, and never weld with cracked or missing cover lenses. Battery life hours, where stated, depend on use and settings; treat them as manufacturer figures, not a guarantee.')]), ('Weight and headgear', [('p', 'Stated weights differ by configuration: Miller 495 g on the current sheet, 3M complete assembly about 510-545 g depending on filter, Lincoln 595 g, ESAB 644 g. Do not rank comfort by grams alone. Headgear adjustment, balance, hard-hat compatibility and whether the helmet stays up when raised decide all-day comfort. If you wear a hard hat, check the exact adapter for the exact shell instead of assuming universal fit.')]), ('Comparison table', [('p', 'Model | Dark shade | Light state | Sensors | Switching (manufacturer) | Optical class | Battery | Weight 3M Speedglas 9100 | 5, 8-13 | 3 | 3 | 0.1 ms at +23 C | EN 379 1/1/1/2 | 2 x CR2032 | 510-545 g by filter Lincoln VIKING 3350 | 5-13 | 3.5 | 4 | 1/25,000 s | 1/1/1/1 | 1 x CR2450 + solar | 595 g Miller Digital Elite | Weld 8-13, Cut 5-8 | 2.5 | 4 | 1/25,000 s | EN 379 1/1/1/2 | CR2450 | 495 g ESAB Sentinel A60 | 5-13 in 0.5 steps | 3 | 4 | 0.04 ms | EN 1/1/1/1 | 2 x CR2450 + solar | 644 g'), ('p', 'Fields not stated on the official pages opened are left as Not stated in our notes rather than filled from retailer listings. Confirm the exact SKU, filter size and included cover lenses before ordering.')]), ('Safety essentials', [('p', 'Follow the helmet manual, your welding procedure and site rules. Inspect the shell, filter, cover lenses, headgear and sensors before use; replace damaged parts with manufacturer parts. Auto-darkening helmets in this guide are not for laser welding, and shade requirements above the stated range need different protection. Keep bystanders screened from the arc, control fume with ventilation or respiratory protection as assessed, and remember hot metal and spatter injure skin that the helmet does not cover. If the filter flickers, darkens unevenly or fails to darken, stop and fix the cause instead of welding through it.')]), ('Common mistakes', [('p', 'Buying by viewing area alone and ignoring shade modes and standards marking. Treating EN 379 optical class as an ANSI rating, or the reverse. Leaving grind mode on. Running flat batteries because solar assist is fitted. Comparing switching speeds across brands as if measured identically. Assuming every listing in a series contains the largest filter. Skipping spare cover lenses until the fitted one is pitted and the view is already poor.')]), ('FAQ', [('p', 'Is 1/1/1/1 always better than 1/1/1/2? It is a better EN 379 classification on the fourth criterion, angle dependence, but fit, shade control and condition of cover lenses still decide the view you get.'), ('p', 'How many arc sensors do I need? More sensors reduce shadowed-sensor blind spots in awkward positions, but sensitivity setting and sensor cleanliness matter too. Can I grind with the helmet down? Only in the manufacturer grind mode and within your risk assessment; wear safety glasses underneath where required.'), ('p', 'What shade should I use? The shade in the helmet manual and welding procedure for your process and current. This guide does not set your shade.')]), ('Official sources checked 2026-12-25', [('p', '3M Speedglas technical data: https://multimedia.3m.com/mws/media/1398702O/speedglas-welding-tech-data.pdf Lincoln Electric VIKING 3350 series specification sheet: https://josefgases.com/product_ref//spec-sheets/K3616-4.pdf Miller Digital Elite series sheet, issued Aug 2025: https://files.cyberweld.com/specs/8636376940771.pdf ESAB Sentinel A60 official product page: https://shopus.esab.com/sentinel-a60')])], 'related': ['best-safety-glasses-construction', 'best-work-gloves-rebar-concrete', 'best-arc-flash-clothing-ppe', 'how-to-choose-cordless-angle-grinder'], 'faqs': [('Is 1/1/1/1 always better than 1/1/1/2?', 'It is a better EN 379 classification on the fourth criterion, angle dependence, but fit, shade control and condition of cover lenses still decide the view you get.'), ('How many arc sensors do I need?', 'More sensors reduce shadowed-sensor blind spots in awkward positions, but sensitivity setting and sensor cleanliness matter too.'), ('Can I grind with the helmet down?', 'Only in the manufacturer grind mode and within your risk assessment; wear safety glasses underneath where required.'), ('What shade should I use?', 'The shade in the helmet manual and welding procedure for your process and current. This guide does not set your shade.')], 'criteria': [], 'picks': [], 'mistakes': []}, {'slug': 'how-to-choose-fire-extinguisher', 'title': 'How to Choose a Fire Extinguisher for Site and Workshop', 'desc': 'Compare ABC dry-chemical and CO2 extinguishers by UL rating, agent, discharge time and range, gauge checks and rechargeable versus disposable service life.', 'cat': 'Safety Gear', 'published': '2026-12-25', 'intro': 'This guide is general information only. It does not replace fire code, your authority having jurisdiction, insurer requirements, or a competent fire-safety assessment for your premises.', 'intro_extra': [], 'sections': [('Start with the fire class, not the cylinder size', [('p', 'North American labels use classes A, B, C, D and K. Class A is ordinary combustibles such as wood, paper and textiles. Class B is flammable liquids and gases. Class C means the agent is electrically non-conductive for energised equipment; it is not a separate fuel. Class D is combustible metals and Class K is cooking oils and fats. An ABC extinguisher is not rated for D or K unless the label expressly says so.'), ('p', 'Europe uses EN 2 classes A, B, C, D and F. There, C is flammable gas and F is cooking oils and fats; electrical suitability is shown separately, not by the North American C letter. Do not translate a label letter-for-letter between regions.')]), ('Reading a UL rating', [('p', 'A rating such as 3-A:40-B:C comes from standard test fires. The number before A is relative Class A capacity; the number before B is relative Class B capacity; C has no number. Bigger numbers mean a larger test fire was extinguished, not that the cylinder holds that many pounds or covers that many square metres in every real fire.'), ('p', 'Agent weight alone does not set the rating. Nozzle design, discharge rate and agent formulation matter, which is why two 5 lb ABC units can carry different ratings and why a 5 lb CO2 unit rated 5-B:C is not interchangeable with a 5 lb ABC unit rated 3-A:40-B:C.')]), ('ABC dry chemical versus CO2', [('p', 'ABC units use monoammonium phosphate powder. They cover A, B and C, are the general-purpose workshop choice, and leave corrosive, hard-to-clean residue that can damage electronics and machinery. CO2 discharges as a white cloud, leaves no residue and suits electrical and liquid fires, but has no Class A rating in the model below, a short 3–8 ft range, and can displace oxygen in confined spaces. CO2 also has no pressure gauge; fullness is checked by weight.'), ('p', 'For mixed site risks, ABC is normally the primary unit. CO2 is a supplement near switchgear or sensitive equipment, not a like-for-like replacement.')]), ('Models checked against manufacturer sources', [('p', "Kidde PRO 340 (PRO-5MP-1) is a rechargeable ABC unit rated 3-A:40-B:C, with 5.5 lb agent, about 9.5 lb unit weight, 14-second discharge and 12–18 ft range on Kidde's data sheet. It has a pressure gauge and aluminium cylinder and valve."), ('p', "First Alert PRO5 (FE3A40GR) is also rated 3-A:40-B:C and rechargeable by a certified professional, with heavy-duty metal head and wall bracket; First Alert lists 10.2 lb product weight and 16.2 in height. Discharge time and range are Not stated on the official product page opened, so do not borrow Kidde's figures for it. Amerex B402 is a rechargeable ABC unit rated 3A:40B:C with 5 lb capacity, 14-second discharge and 12–18 ft initial range in the Amerex catalogue table, at 195 psig nominal operating pressure. Amerex states its ABC line is manufactured and tested to UL standards and complies with NFPA 10."), ('p', 'Amerex 322 is a 5 lb CO2 unit rated 5B:C, with 3–8 ft range and 9-second discharge in the current catalogue table (older Amerex sheets list 10 seconds; the difference is retained, not averaged). It is clean and non-conductive, has no Class A rating, and must be weighed to check charge because CO2 units have no gauge.')]), ('Comparison table', [('table', [['Model', 'Agent', 'UL rating', 'Agent capacity', 'Discharge', 'Range', 'Service'], ['---', '---', '---', '---:', '---:', '---', '---'], ['Kidde PRO 340', 'ABC powder', '3-A:40-B:C', '5.5 lb', '14 s', '12–18 ft', 'Rechargeable, gauge'], ['First Alert PRO5', 'ABC powder', '3-A:40-B:C', 'Not stated on page opened', 'Not stated', 'Not stated', 'Rechargeable, metal head'], ['Amerex B402', 'ABC powder', '3A:40B:C', '5 lb', '14 s', '12–18 ft', 'Rechargeable'], ['Amerex 322', 'CO2', '5B:C', '5 lb', '9 s (older sheet 10 s)', '3–8 ft', 'Rechargeable, weigh to check']]), ('p', 'Unit weights differ by basis (agent, unit, shipping); do not rank these four by weight.')]), ('UL/NFPA and EN 3 are different systems', [('p', 'In North America, UL 711 covers rating and fire testing, UL 299 dry-chemical construction, UL 154 CO2 construction, and NFPA 10 covers selection, placement, inspection and maintenance. In Europe, EN 3 covers portable extinguishers and ratings look like 34A 183B or 43A 233B, with C for gas and F for cooking fats. A 34A EN rating is not 34-A UL, and there is no safe arithmetic conversion between them. Buy the marking your local code and insurer recognise, and keep the service label as the record.'), ('p', 'Placement, travel distance and number of units are code and risk-assessment decisions, not shopping choices.')]), ('Rechargeable versus disposable', [('p', 'Rechargeable metal-valve units can be serviced, recharged after any discharge, internally examined and hydrostatically tested, so they stay in service while they pass. Disposable non-rechargeable units cannot be refilled: after any use, a low gauge or damage, replace the whole unit, and remove it from service 12 years after manufacture under NFPA 10 even if the gauge still reads green. Never test-discharge either type to see if it works; even a momentary discharge can cause leakage and failure later.'), ('p', 'A green gauge shows pressure, not that powder has not compacted or that the unit is in date. Check the label and manufacture date too.')]), ('Inspection and maintenance intervals', [('p', 'NFPA 10 pattern: visual inspection at installation and at intervals not exceeding 31 days (in place, visible, accessible, gauge in range or CO2 weight checked, pin and seal intact, no damage or corrosion), recorded with month, year and inspector. Annual maintenance by a certified person. Stored-pressure dry chemical is emptied and internally examined every 6 years. Hydrostatic testing is every 12 years for stored-pressure dry chemical and every 5 years for CO2. Disposable units get the monthly and annual checks but no 6-year or hydrostatic service; they leave service at 12 years.'), ('p', 'Which edition applies is set by your jurisdiction.')]), ('Using one: PASS, and knowing when not to', [('p', 'Raise the alarm and call emergency services first. Only tackle a small, contained fire with a clear exit behind you. Pull the pin, Aim at the base of the fire, Squeeze the handle, Sweep side to side. Start at the distance on the label, keep your back to the exit, and stop and leave if the fire grows, smoke fills the space, or the extinguisher empties without control. Never use water on electrical or cooking-oil fires, and never hold a CO2 horn with bare hands; it gets extremely cold.'), ('p', 'After any discharge, remove the unit from service for recharge or replacement, even if it looks full.')]), ('Common mistakes', [('p', 'Buying by pounds instead of rating; assuming ABC covers metal or cooking-oil fires; putting CO2 as the only unit where wood and paper dominate; mounting where the unit is blocked or too high to lift safely; keeping a disposable past 12 years because the gauge is green; test-firing; and importing a UL unit where EN 3 marking is required, or the reverse.')]), ('FAQ', [('p', 'Is 3-A:40-B:C enough for a workshop? It is a common general-purpose rating, but required rating, count and travel distance come from code and your risk assessment, not this guide. Can I recharge it myself? No; recharge and internal work are for certified service. Why no gauge on CO2? CO2 pressure does not show remaining charge reliably, so it is weighed. Does powder damage equipment? ABC residue is corrosive and difficult to clean; that is the trade-off for broad class coverage. When must I replace a disposable? After any use, low gauge, damage, or 12 years from manufacture, whichever comes first.')]), ('Official sources', [('p', 'Kidde PRO 340 data sheet (brand.kidde.com); First Alert PRO5 product page (firstalert.com); Amerex ABC and CO2 catalogue tables (amerex-fire.com documents); NFPA 10 inspection and maintenance pattern as summarised from the standard; EN 3-7 rating tables. Specifications are manufacturer-stated; we did not discharge or lab-test any unit.')])], 'related': ['best-first-aid-kits-construction-site', 'best-arc-flash-clothing-ppe', 'best-hard-hats-construction-ansi-en397'], 'faqs': [('Is 3-A:40-B:C enough for a workshop?', 'It is a common general-purpose rating, but required rating, count and travel distance come from code and your risk assessment, not this guide.'), ('Can I recharge it myself?', 'No; recharge and internal work are for certified service.'), ('Why no gauge on CO2?', 'CO2 pressure does not show remaining charge reliably, so it is weighed.'), ('Does powder damage equipment?', 'ABC residue is corrosive and difficult to clean; that is the trade-off for broad class coverage.'), ('When must I replace a disposable?', 'After any use, low gauge, damage, or 12 years from manufacture, whichever comes first.')], 'criteria': [], 'picks': [], 'mistakes': []}, {'slug': 'how-to-choose-four-gas-detector', 'title': 'How to Choose a Four-Gas Detector (LEL, O2, CO, H2S) for Site Work', 'desc': 'Compare four-gas detectors by range, resolution, response time, bump test, alarms, IP rating and runtime, using manufacturer specifications.', 'cat': 'Safety Gear', 'published': '2026-12-25', 'intro': 'A four-gas detector continuously monitors combustible gas (%LEL), oxygen (O2), carbon monoxide (CO) and hydrogen sulfide (H2S). It is PPE, not a substitute for a confined-space entry programme, permit, ventilation, attendant, rescue arrangements or training. Where procedures require atmospheric testing before and during entry, the detector is one part of that system, and its bump-test and calibration records are part of the evidence.', 'intro_extra': [], 'sections': [('The four channels, and what each one guards against', [('p', '%LEL is how close the atmosphere is to the lower explosive limit; 100% LEL is the ignition threshold, not a working limit. O2 guards against both deficiency and enrichment. CO and H2S are toxic gases measured in ppm; H2S also deadens the sense of smell, so odour is never a test. A standard four-gas unit does not measure VOCs, CO2, SO2 or NO2 unless a different sensor is fitted — check the exact configuration, not the family name.')]), ('Comparison table (manufacturer specifications, checked 2026-12-25)', [('table', [['Model', 'LEL', 'O2', 'CO', 'H2S', 'Runtime', 'IP'], ['MSA ALTAIR 4XR', '0–100% LEL, 1%', '0–30 vol%, 0.1%', '0–1,999 ppm, 1 ppm', '0–200 ppm, 1 ppm', '24 h, <4 h charge', 'IP68'], ['Honeywell BW MicroClip XL', '0–100% LEL, 1%', '0–30.0%, 0.1%', '0–500 ppm, 1 ppm', '0–100 ppm, 1 ppm', '18 h; ≥12 h at −20°C', 'IP68'], ['Dräger X-am 2500', '0–100% LEL', '0–25 vol%, 0.1%', '0–2,000 ppm, 2 ppm', '0–100 ppm', '>12 h (>13 h NiMH HC)', 'IP67'], ['RKI GX-3R', '0–100% LEL, 1%', '0–25.0 vol% (service to 40.0), 0.1%', '0–500 ppm (service to 2,000), 1 ppm', '0–100.0 ppm (service to 200.0), 0.1 ppm', 'approx. 25 h, approx. 3 h charge', 'IP66/68']]), ('p', 'Ranges are not interchangeable: a wider CO range is not more accuracy at low ppm, and RKI service range is not the normal detection range.')]), ('Response time: read the basis, not just the seconds', [('p', "MSA states typical t90 under 15 seconds for combustible (pentane), under 10 seconds for methane, CO and H2S under 15 seconds, in the normal temperature range; its manual editions differ slightly on O2 (under 10 vs 16 seconds), so quote the manual supplied with your unit. Dräger sensor data lists O2 t90 about 10 seconds and CO about 15 seconds. Honeywell's product page opened for this guide does not state response times — Not stated there; do not borrow a retailer's figure. RKI response time is likewise Not stated in the official specification opened. A pump and sample hose add transport time on top of sensor t90; allow for the hose length your procedure specifies.")]), ('Bump test and calibration are the purchase, not an accessory', [('p', "Budget for test gas, a regulator, and either a docking/test station or a documented manual routine before you choose the instrument. A bump (functional) test exposes the sensors to known gas and checks the alarms respond; calibration adjusts the reading. They are not the same job. Dräger quotes quick bump tests of 8–15 seconds with standard sensors; MSA, Honeywell and RKI each offer automated test/calibration stations in their ecosystems. Set the interval from the manufacturer's instructions and your site procedure and local rules — this guide does not set it. A detector that fails a bump test comes out of service until it passes calibration or is repaired.")]), ('Alarms: factory settings are not your site thresholds', [('p', "All four models provide audible, visual and vibrating alarms; Honeywell states 95 dB. Preset alarm points differ by maker and region — for example RKI lists first alarms of 10% LEL, 19.5 vol% O2 (low), 25 ppm CO and 5.0 ppm H2S, user-adjustable. Do not copy another site's numbers: set alarms from your risk assessment, the manufacturer's instructions and applicable occupational exposure limits, and record who set them. Treat any alarm as the procedure's stop/evacuate signal, not as a prompt to finish the task. TWA/STEL alarms, where fitted, supplement instant alarms; they do not replace them.")]), ('Runtime, temperature and sealing — with their conditions', [('p', "Headline runtime assumes a healthy battery and stated conditions. Honeywell's 18 hours is at normal temperatures, with at least 12 hours guaranteed down to −20°C; its operating range is −20 to +50°C. MSA states 24-hour runtime and a −40 to +60°C range, with IP68 immersion to 2 m for 1 hour. Dräger states over 12 hours with alkaline or NiMH (over 13 with the high-capacity pack), IP67, −20 to +50°C. RKI states approx. 25 hours at 25°C, fully charged, no alarm and no lighting (approx. 40 hours in long-life mode), IP66/68 equivalent (2 m, 1 h). Alarms, pumps, backlight and cold all shorten real runtime.")]), ('Sensor life and warranty are different clocks', [('p', 'MSA offers a 4-year instrument and sensor warranty on the ALTAIR 4XR; expected sensor life is stated as four years in one MSA document and five in another — keep both figures with their sources, and plan replacement from the end-of-life warning, not the brochure. Dräger states expected service life over 5 years for its O2, CO and H2S sensors. Honeywell states a 2-year warranty for the MicroClip XL (3 years for the X3); sensor life is Not stated on the page opened. RKI sensor life is Not stated in the specification opened, though its O2 sensor is described elsewhere in RKI material as 3–5 years. Warranty never extends a failed bump test.')]), ('Diffusion or pumped sampling?', [('p', "A diffusion unit worn in the breathing zone monitors the wearer's atmosphere. Pre-entry and remote sampling of a tank, pit or shaft needs a pump and hose, or an external pump accessory: Dräger and RKI offer pump options, and MSA offers a pump probe. Check hose length limits and added response time in the manual, and whether the pump is approved for the hazardous area. Catalytic LEL sensors need oxygen present for accurate readings — MSA warns readings need more than 10% O2 and the channel can lock after overrange, requiring fresh-air reset. In oxygen-depleted or inerted spaces, catalytic LEL readings are not reliable; use the method your procedure specifies.")]), ('Which model fits which job', [('ul', ['Long shifts and harsh conditions: MSA ALTAIR 4XR — 24-hour runtime, IP68, wide CO/H2S ranges, 4-year warranty.', 'Simple fleet issue: Honeywell BW MicroClip XL — one-button operation, 190 g, IP68, cold-weather runtime guarantee; narrower CO range (0–500 ppm).', 'European sensor ecosystem and long sensor life: Dräger X-am 2500 — IP67, alkaline or NiMH power, sensors stated over 5 years; check which of the 1–4 gas configurations you are buying, as sensors cannot be added later.', 'Smallest and lightest: RKI GX-3R — approx. 100 g, approx. 25-hour runtime, 0.1 ppm H2S resolution; confirm normal vs service range with the supplier.']), ('p', 'Confirm hazardous-area approval (ATEX/IECEx or North American) for your zone and region before purchase; approvals are configuration-specific.')]), ('Safety notes that override any buying decision', [('ul', ['Zero/fresh-air setup only in clean air, exactly as the manual describes.', 'Silicone, lead, sulfur compounds and high gas exposure can poison or degrade catalytic sensors; after a known high exposure, bump test and recalibrate before reuse.', 'Cross-sensitivity exists: for example hydrogen can affect some CO sensors; hydrogen-compensated CO options exist where H2 is expected.', 'Do not use a detector with a blocked inlet, damaged filter, expired calibration or low battery as entry evidence.', 'Keep charging and calibration gas handling to the manual and your COSHH/chemical risk assessment.', 'A reading of zero is only as good as the last bump test.'])]), ('Common mistakes', [('p', "1. Buying the instrument without test gas, regulator or docking station, then skipping bump tests. 2. Comparing headline runtime without temperature, alarm and pump conditions. 3. Reading RKI service range or MSA 30 vol% O2 display range as the certified measuring range. 4. Assuming every X-am 2500 or MicroClip variant has all four sensors fitted. 5. Setting alarm points from a forum post instead of the risk assessment and exposure limits. 6. Using a diffusion unit for pre-entry remote sampling without a pump. 7. Treating IP68 as permission to keep working after immersion without the manual's checks. 8. Confusing resolution (smallest displayed step) with accuracy.")]), ('FAQ', [('p', "**How often should I bump test and calibrate?** Follow the manufacturer's instructions, your site procedure and local rules; many programmes bump test before each day's use and calibrate at the maker-stated interval or after a failed bump test. This guide does not set your interval."), ('p', '**Can one detector cover a whole team?** Personal monitoring is per wearer in the breathing zone; area or pre-entry testing is a separate function, usually pumped. Your procedure decides.'), ('p', '**Does a four-gas detector measure VOCs or CO2?** Not in standard LEL/O2/CO/H2S configuration. Choose a PID or additional-sensor instrument if the risk assessment requires it. **What does %LEL mean in practice?** 10% LEL is one-tenth of the concentration needed to ignite; alarms are set far below 100% LEL precisely so work stops early.'), ('p', '**Why do CO ranges differ (500 vs 2,000 ppm)?** Different sensor designs and intended uses. Low-ppm resolution and alarm behaviour matter more for personal exposure than the top of the range.'), ('p', '**Is IP67 enough?** It is dust-tight and immersion-resistant under test conditions; IP68 units here state 2 m for 1 hour. Neither rating removes the need for post-immersion checks in the manual.')]), ('Official sources (checked 2026-12-25)', [('ul', ['MSA ALTAIR 4XR performance specification and safety manual: docs.msasafety.com (ALTAIR 4XR OPM 10175896); MSA data sheet 0816-102-MC / 03.2023 (public repost of MSA bulletin).', 'Honeywell BW MicroClip Series product page: automation.honeywell.com — ranges, resolution, 18 h runtime, IP68, 95 dB, warranty.', 'Dräger X-am 2500 data sheet (Dräger PDF, public repost): sensor table, IP67, >12 h, bump test 8–15 s, sensor life >5 years.', 'RKI/Riken Keiki GX-3R specification PC0E-1001: ranges incl. service range, IP66/68, approx. 25/40 h runtime conditions, preset alarms.']), ('p', 'Where an official page did not state a field, this guide says Not stated rather than estimating it. Prices, stock and hands-on test results are not covered.')]), ('Bottom line', [('p', 'Choose the ecosystem you will actually maintain: test gas, docking or manual bump-test routine, calibration records, spare sensors and chargers. On specifications alone, the ALTAIR 4XR leads on runtime and warranty, the MicroClip XL on simplicity and cold-weather guarantee, the X-am 2500 on stated sensor life and power flexibility, and the GX-3R on size, weight and H2S resolution. None of them replaces your confined-space procedure.')])], 'related': ['best-respirator-concrete-dust-silica', 'best-first-aid-kits-construction-site', 'best-insulated-tools-electrical-work'], 'faqs': [('How often should I bump test and calibrate?', "Follow the manufacturer's instructions, your site procedure and local rules; many programmes bump test before each day's use and calibrate at the maker-stated interval or after a failed bump test. This guide does not set your interval."), ('Can one detector cover a whole team?', 'Personal monitoring is per wearer in the breathing zone; area or pre-entry testing is a separate function, usually pumped. Your procedure decides.'), ('Does a four-gas detector measure VOCs or CO2?', 'Not in standard LEL/O2/CO/H2S configuration. Choose a PID or additional-sensor instrument if the risk assessment requires it. **What does %LEL mean in practice?** 10% LEL is one-tenth of the concentration needed to ignite; alarms are set far below 100% LEL precisely so work stops early.'), ('Why do CO ranges differ (500 vs 2,000 ppm)?', 'Different sensor designs and intended uses. Low-ppm resolution and alarm behaviour matter more for personal exposure than the top of the range.'), ('Is IP67 enough?', 'It is dust-tight and immersion-resistant under test conditions; IP68 units here state 2 m for 1 hour. Neither rating removes the need for post-immersion checks in the manual.')], 'criteria': [], 'picks': [], 'mistakes': []}, {'slug': 'how-to-choose-self-retracting-lifeline', 'title': 'How to Choose a Self-Retracting Lifeline (SRL) for Construction', 'desc': 'Compare self-retracting lifelines by ANSI Z359.14 class, length, capacity, arrest force, connectors and leading-edge rating.', 'cat': 'Safety Gear', 'published': '2026-12-25', 'intro': 'A self-retracting lifeline pays out and retracts as you move, then locks in a fall. It is one component of a personal fall arrest system, not protection on its own: harness, anchorage, connectors, clearance and rescue planning all have to match.', 'intro_extra': [], 'sections': [('Start with the ANSI class, not the length', [('p', 'Under ANSI/ASSP Z359.14-2021, Class 1 SRLs are for anchorage at or above the dorsal D-ring. Class 2 SRLs are tested for foot-level tie-off and leading-edge contact. That distinction decides where you may anchor: a Class 1 unit tied at foot level, or run over a sharp edge, is being used outside its rating even if the lifeline is long enough.'), ('p', "Older labels may say Class A, Class B or SRL-LE. Do not translate them by guesswork. Read the exact model's label and manual for its current class, permitted anchor position, edge conditions and setback. If work can take the line over an edge, specify a Class 2 / leading-edge model from the start.")]), ('Length, working length and capacity', [('p', 'Headline length is not all usable travel. Manufacturers may also state a shorter working length once connectors and housing are accounted for; 3M lists some 6 ft Nano-Lok models with 4 ft working length. Check both figures for the exact SKU.'), ('p', 'Capacity includes the worker plus clothing, tools and carried equipment. Ratings differ by standard: several models below allow 310 lb under ANSI and 420 lb under OSHA. Use the limit that governs your site and the exact label, not the largest number in marketing copy. Minimum user weight matters too where stated, commonly 130 lb. One SRL protects one person unless the manufacturer explicitly rates otherwise.')]), ('Arrest force and fall clearance', [('p', 'Average and maximum arrest force are different figures, and both can change with user weight and test standard. Keep the basis attached to every number; do not rank models by mixing an ANSI average from one sheet with an OSHA maximum from another.'), ('p', "Clearance must be calculated for the actual anchor height and position using the manufacturer's chart. Allow for free fall, arrest distance, harness stretch and D-ring shift, worker height below the D-ring, swing fall and a safety margin. Foot-level Class 2 tie-off needs materially more clearance than overhead Class 1 use. If the chart does not cover your geometry, stop and get a competent-person assessment rather than estimating.")]), ('Connectors, harness and anchorage', [('p', 'Match both ends: housing connector, lifeline-end hook or carabiner, gate type and opening, and whether the unit is single-leg, twin-leg for 100% tie-off, or a tie-back design. A rebar hook, snap hook and captive-eye carabiner are not interchangeable just because they fit.'), ('p', 'Use a full-body harness with a dorsal D-ring rated for fall arrest, fitted and inspected, and connect only as the SRL manual directs; some personal SRLs mount at the back, others hang from the anchor. Anchorage strength and compatibility must follow the system design and local rules. This guide does not replace manufacturer instructions, site fall-protection planning or training.')]), ('Lifeline material and inspection', [('p', 'Web is light and common on personal units but is vulnerable to cuts, abrasion, heat and chemicals unless the model is edge-rated. Galvanized or stainless cable suits many leading-edge and dirty environments, while synthetic rope variants exist; material alone does not confer an edge rating.'), ('p', "Inspect before each use: housing, label, lifeline, stitching or cable condition, connector gates and swivels, retraction and locking action, and any fall indicator. Follow the manufacturer's periodic inspection and service requirements. Remove from service after a fall arrest, visible damage, failed function check or deployed indicator, and do not attempt repair unless the manufacturer authorizes it.")]), ('Comparison table', [('table', [['Model', 'Class / length', 'Capacity', 'Arrest force', 'Connectors / notes'], ['3M DBI-SALA Nano-Lok 3100535', 'ANSI Class 1; 6 ft (1.8 m) web; working length 4 ft', '420 lb (190 kg)', 'Avg 1,125 lbf; max 1,800 lbf (ANSI)', 'Steel swivel snap hook; overhead use, not leading-edge'], ['3M DBI-SALA Nano-Lok Edge', 'ANSI Class 2; 6–9 ft family', '420 lb (190 kg)', 'Avg 900 lbf; max 1,350–1,425 lbf ANSI by variant', 'Foot-level and leading-edge family; exact SKU controls']]), ('p', "Figures are manufacturer-stated for the named model or family and checked 2026-12-25. Where a family spans variants, the table says so rather than borrowing one SKU's numbers. | MSA V-TEC Personal Fall Limiter | ANSI Z359.14-2021 Class 1; 6 ft and 10 ft web/cable variants | ANSI/CSA 130–310 lb; OSHA tested 100–400 lb | Not stated on the official sheet opened | Aluminium top carabiner options; clear case for inspection; overhead/grey vs leading-edge/green variants must not be mixed | | Honeywell Miller TurboLite+ Edge MTL-LEP1-61/6FT | ANSI Class 2; 6 ft galvanized cable | ANSI/CSA 310 lb; OSHA 420 lb; min 130 lb | Avg 1,350 lb; max peak 900 lb at 310 lb user, 1,800 lb up to 420 lb (ANSI method as stated) | Steel locking snap hook; unit weight 4.0 lb; max arrest distance 24 in to ANSI |"), ('p', 'Not stated means the official page or sheet opened for this guide did not state the figure; it is not a claim that the product lacks the feature.')]), ('Which type fits which job', [('p', 'Overhead anchor always available: a Class 1 personal SRL such as the 6 ft Nano-Lok 3100535 or MSA V-TEC PFL keeps the system short and light. Confirm working length, not just headline length, covers the task without pulling the worker into a swing path.'), ('p', "Foot-level tie-off or edge exposure: choose a Class 2 model such as Nano-Lok Edge or TurboLite+ Edge, then verify edge type, setback, lifeline material and clearance from that model's manual. Twin-leg versions support 100% tie-off while moving between anchors, at extra weight and with both legs managed to avoid entanglement.")]), ('Buying checklist', [('p', '1. Anchor position and edge exposure first: Class 1 overhead or Class 2 foot-level/leading-edge. 2. Exact SKU, length and working length; single or twin leg; tie-back only if rated. 3. Total user weight including tools against ANSI and OSHA limits on the label. 4. Clearance chart for your anchor geometry, including swing fall. 5. Connector types at both ends and harness D-ring compatibility. 6. Lifeline material for abrasion, heat, chemicals and edge contact. 7. Inspection access, fall indicator, service/recertification route and manual availability. 8. Rescue plan: an arrested worker still needs prompt retrieval.')]), ('Safety essentials', [('p', 'Never use an SRL as a lifting, positioning or restraint device unless the exact model is rated and rigged for that use. Keep the lifeline from sharp, abrasive, hot or chemical contact outside its rating, avoid uncontrolled retraction, and do not let the line wrap around the body or structure.'), ('p', 'Do not share one SRL between two workers, clip to an unrated point, or extend the lifeline with improvised connectors. After any fall, remove the SRL and harness from service for manufacturer-directed inspection. Suspension trauma is time-critical: the rescue plan must exist before work starts, not after an arrest.')]), ('Common mistakes', [('ul', ['Buying by length alone and discovering the anchor is below the D-ring: that is a Class 2 job.', 'Treating a cable lifeline as automatically leading-edge rated.', 'Using the OSHA 420 lb figure where the site standard or label applies the ANSI 310 lb limit.', 'Forgetting tools in total weight, or ignoring a stated minimum user weight.', "Calculating clearance from lifeline length instead of the manufacturer's chart.", 'Assuming twin-leg means two workers; it means one worker maintaining tie-off while moving.'])]), ('FAQ', [('p', '**Can a Class 1 SRL be tied at foot level if clearance is enough?** No. Clearance does not change the class rating; use a Class 2 model rated for that anchor position.'), ('p', '**Is a longer SRL always safer?** No. Extra length can increase swing, edge contact and clearance demand. Match working length to the task.'), ('p', '**Does an SRL replace a shock-absorbing lanyard in every system?** Only where the fall-protection plan, anchor position, clearance and manufacturer instructions allow the substitution.'), ('p', '**What after a fall?** Remove the SRL and harness from service and follow manufacturer inspection instructions; do not reuse on visual check alone.')]), ('Official sources checked 2026-12-25', [('ul', ['3M Nano-Lok 3100535: https://www.3m.com/3M/en_US/p/dc/v101553962/', '3M Nano-Lok Edge: https://www.3m.com/3M/en_US/p/d/b5005129000/', 'MSA V-TEC PFL sheet: https://levac.assets-ascend-prod.roccommercecloud.com/assets%2FProduction%2F9d048475630803bb8fec8ff588bc8bf5/MSA_VTOHW_011_DE_A_Catalog.pdf', 'Honeywell Miller TurboLite+ Edge datasheet: https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/his/en-us/products/fall-protection/documents/hon-ia-ppe-fall-turbolite-edge-datasheet.pdf?download=false'])])], 'related': ['best-fall-arrest-harness-construction', 'best-hard-hats-construction-ansi-en397'], 'faqs': [('Can a Class 1 SRL be tied at foot level if clearance is enough?', 'No. Clearance does not change the class rating; use a Class 2 model rated for that anchor position.'), ('Is a longer SRL always safer?', 'No. Extra length can increase swing, edge contact and clearance demand. Match working length to the task.'), ('Does an SRL replace a shock-absorbing lanyard in every system?', 'Only where the fall-protection plan, anchor position, clearance and manufacturer instructions allow the substitution.'), ('What after a fall?', 'Remove the SRL and harness from service and follow manufacturer inspection instructions; do not reuse on visual check alone.')], 'criteria': [], 'picks': [], 'mistakes': []}]

# --- bk batch9 backlinks (2026-12-25 audit): old guides link to batch8 outdoor tools ---
for _a in ARTICLES:
    _add = {
        'best-dust-extractors-vacuums-construction': 'how-to-choose-cordless-pressure-washer',
        'best-jobsite-fans-ventilation': 'how-to-choose-cordless-leaf-blower',
        'best-utility-knives-construction': 'how-to-choose-cordless-hedge-trimmer',
        'best-work-gloves-rebar-concrete': 'how-to-choose-cordless-hedge-trimmer',
    }.get(_a['slug'])
    if _add:
        _r = _a.get('related') or []
        if _add not in _r:
            _r = _r + [_add]
        _a['related'] = _r

CAT_SLUGS = {
    "Measuring Tools": "measuring-tools",
    "Safety Gear": "safety-gear",
    "Outdoor & Workwear": "outdoor-workwear",
    "Site Tools": "site-tools",
}
CAT_INTRO = {
    "Measuring Tools": "Laser distance measurers, laser levels, tape measures, angle finders, spirit levels, wall scanners, moisture meters, measuring wheels, thermal cameras, rebar locators and sound level meters — the instruments site engineers use daily, compared on range, accuracy, sealing and daylight visibility from manufacturer datasheets.",
    "Safety Gear": "Eye, hearing, respiratory, hand and knee protection, hard hats, fall arrest harnesses, first aid kits, insulated tools and arc flash clothing compared against ANSI/ISEA, OSHA and EN standards, so the rating on the box matches the hazard on your site.",
    "Outdoor & Workwear": "Waterproof boots, rain gear, headlamps, winter gloves, heated and cooling clothing, work pants, base layers and packs — gear for crews who work outdoors in bad weather, reviewed from a site engineer's perspective with the same standards outdoor retailers use, and cordless outdoor power tools for site cleanup and grounds work (pressure washers, leaf blowers, hedge trimmers, string trimmers and chainsaws).",
    "Site Tools": "Tool belts, carry systems, tripod work lights, rolling tool storage, utility knives, circular and reciprocating saws, nail guns, dust extractors, jobsite fans and the daily measuring kit — what a site engineer actually carries, and in what order to buy it.",
}
NAV = [("Home", ""), ("Outdoor & Workwear", "category-outdoor-workwear.html"),
       ("Measuring Tools", "category-measuring-tools.html"), ("Safety Gear", "category-safety-gear.html"),
       ("About", "about.html"), ("Editorial Policy", "editorial-policy.html"),
       ("Partner With Us", "partner-with-us.html"),
       ("Construction AI Tools", "construction-ai/"), ("Claude Skills", "claude-skills/"),
       ("Contact", "contact.html"), ("Affiliate Disclosure", "affiliate-disclosure.html")]

# Real stock hero photos (collected 2026-12-24, credits in hero-images-stock/credits.md).
# slug -> (image file, alt text, credit html or "" when attribution not required)
HERO_IMAGES = {
 "how-to-choose-cordless-impact-driver": ("impact-driver.jpg", "Cordless impact driver driving a screw into timber", ""),
 "how-to-choose-cordless-angle-grinder": ("angle-grinder.jpg", "Angle grinder cutting square steel tube with sparks", ""),
 "how-to-choose-cordless-sds-plus-rotary-hammer": ("rotary-hammer.jpg", "SDS rotary hammer drilling into concrete", ""),
 "how-to-choose-cordless-framing-nailer": ("framing-nailer.jpg", "Pneumatic framing nailer fixing wall studs", ""),
 "best-nail-guns-framing-finishing": ("framing-nailer.jpg", "Pneumatic framing nailer fixing wall studs", ""),
 "how-to-choose-cordless-brad-nailer": ("brad-nailer.jpg", "Pin nailer fixing wood panelling trim",
   'Photo: <a href="https://commons.wikimedia.org/wiki/File:Pinner_PT635N.jpg" rel="noopener">Lynxswoi</a>, <a href="https://creativecommons.org/licenses/by-sa/3.0/" rel="noopener">CC BY-SA 3.0</a>, via Wikimedia Commons'),
 "how-to-choose-cordless-finish-nailer": ("finish-nailer.jpg", "Angled-magazine finish nailer with a strip of finish nails",
   'Photo: <a href="https://commons.wikimedia.org/wiki/File:Nail_gun_008.jpg" rel="noopener">Boatbuilder</a>, <a href="https://creativecommons.org/licenses/by-sa/3.0/" rel="noopener">CC BY-SA 3.0</a>, via Wikimedia Commons'),
 "how-to-choose-cordless-mitre-saw": ("mitre-saw.jpg", "Operator cutting timber on a mitre saw", ""),
 "how-to-choose-cordless-table-saw": ("table-saw.jpg", "Feeding timber through a table saw", ""),
 "how-to-choose-cordless-plunge-saw": ("track-saw.jpg", "Plunge saw mounted on a guide rail with dust extraction hose",
   'Photo: <a href="https://commons.wikimedia.org/wiki/File:Track_saw.jpeg" rel="noopener">Blind cyclist</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/" rel="noopener">CC BY-SA 4.0</a>, via Wikimedia Commons'),
 "how-to-choose-cordless-impact-wrench": ("impact-wrench.jpg", "Cordless impact wrench on race car wheel lug nuts", ""),
 "how-to-choose-cordless-oscillating-multi-tool": ("oscillating-tool.jpg", "Oscillating multi-tool with plunge blade on a workbench",
   'Photo: <a href="https://commons.wikimedia.org/wiki/File:Craftsman_Oscillating_Multi-Tool_(5073775654).jpg" rel="noopener">Charles &amp; Hudson</a>, <a href="https://creativecommons.org/licenses/by-sa/2.0/" rel="noopener">CC BY-SA 2.0</a>, via Wikimedia Commons'),
 "how-to-choose-cordless-jigsaw": ("jigsaw.jpg", "Jigsaw cutting a board, workpiece steadied by hand", ""),
 "best-circular-saws-construction": ("circular-saw.jpg", "Cordless circular saw cutting boards outdoors", ""),
 "best-reciprocating-saws-demolition": ("reciprocating-saw.jpg", "Reciprocating saw on a workbench",
   'Photo: <a href="https://commons.wikimedia.org/wiki/File:DeWalt_Reciprocating_Saw_(5073128275).jpg" rel="noopener">Charles &amp; Hudson</a>, <a href="https://creativecommons.org/licenses/by-sa/2.0/" rel="noopener">CC BY-SA 2.0</a>, via Wikimedia Commons'),
 "best-cordless-drill-driver-site-diy": ("cordless-drill.jpg", "Cordless drill driver boring into a timber board", ""),
 "how-to-choose-cordless-pressure-washer": ("pressure-washer.jpg", "Cordless pressure washer foam cannon rinsing a car on a driveway", ""),
 "how-to-choose-cordless-leaf-blower": ("leaf-blower.jpg", "Corded handheld leaf blower clearing leaves in a yard", ""),
 "how-to-choose-cordless-hedge-trimmer": ("hedge-trimmer.jpg", "Electric hedge trimmer cutting a garden hedge", ""),
 "how-to-choose-cordless-string-trimmer": ("string-trimmer.jpg", "Electric string trimmer with guard and loop handle on paving",
   'Photo: <a href="https://commons.wikimedia.org/wiki/File:Electric_scythe_in_home_use.jpg" rel="noopener">Shalom 226</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/" rel="noopener">CC BY-SA 4.0</a>, via Wikimedia Commons (cropped)'),
 "how-to-choose-cordless-chainsaw": ("chainsaw.jpg", "Chainsaw cutting a birch log outdoors with sawdust flying", ""),
 "how-to-choose-auto-darkening-welding-helmet": ("welding-helmet.jpg", "Welder wearing an auto-darkening welding helmet amid arc sparks", ""),
 "how-to-choose-fire-extinguisher": ("fire-extinguisher.jpg", "Wall-mounted red carbon dioxide fire extinguisher with hose and instruction label",
   'Photo: <a href="https://commons.wikimedia.org/wiki/File:A_Fire_Extinguisher.jpg" rel="noopener">Paul The Writer</a>, <a href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener">CC0</a>, via Wikimedia Commons (cropped)'),
 "how-to-choose-four-gas-detector": ("gas-detector.jpg", "Handheld portable multi-gas detector showing four gas readings on its screen",
   'Photo: <a href="https://commons.wikimedia.org/wiki/File:KP836_Portable_Multi-gas_Detector.jpg" rel="noopener">SabirovaNigora</a>, <a href="https://creativecommons.org/licenses/by/4.0/" rel="noopener">CC BY 4.0</a>, via Wikimedia Commons (cropped)'),
 "how-to-choose-self-retracting-lifeline": ("self-retracting-lifeline.jpg", "Framing worker in a harness connected to an overhead self-retracting lifeline",
   'Photo: <a href="https://commons.wikimedia.org/wiki/File:Residential_fall_protection_(9256420116).jpg" rel="noopener">NIOSH</a>, public domain, via Wikimedia Commons'),
}

def hero_html(a):
    item = HERO_IMAGES.get(a["slug"])
    if not item:
        return ""
    fname, alt, credit = item
    cap = f"<figcaption>{credit}</figcaption>" if credit else ""
    return (f'<figure class="heroimg"><img src="{BASE}/images/{fname}" alt="{html.escape(alt)}" '
            f'width="1600" height="1067" fetchpriority="high">{cap}</figure>')


def page(title, desc, path, body, schema=None, og_type="article", og_image=None):
    canon = f"{BASE}/{path}" if path else f"{BASE}/"
    ld = ""
    if schema:
        items = schema if isinstance(schema, list) else [schema]
        ld = "".join(f'<script type="application/ld+json">{json.dumps(s)}</script>' for s in items)
    nav = "".join(f'<a href="{BASE}/{p}">{html.escape(t)}</a>' if p else f'<a href="{BASE}/">{html.escape(t)}</a>' for t, p in NAV)
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} | {SITE}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="{og_type}"><meta property="og:url" content="{canon}"><meta property="og:site_name" content="{SITE}">
{f'<meta property="og:image" content="{og_image}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{og_image}">' if og_image else '<meta name="twitter:card" content="summary">'}<meta name="robots" content="index,follow"><meta name="msvalidate.01" content="5FA2BAF957CDC9B54AD197EFB39D8137" />
<link rel="stylesheet" href="{BASE}/style.css">{ld}<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-9358198500312097" crossorigin="anonymous"></script></head><body>
<header><a class="brand" href="{BASE}/">{SITE}</a><div class="tagline">{TAG}</div><nav>{nav}</nav></header>
<main>{body}</main>
<footer>{SITE} — {TAG}.<br>Operated by Adrian He, Chongqing, China · <a href="mailto:yundianmiao@outlook.com">yundianmiao@outlook.com</a><br>
<a href="{BASE}/about.html">About</a> · <a href="{BASE}/editorial-policy.html">Editorial Policy</a> · <a href="{BASE}/partner-with-us.html">Partner With Us</a> · <a href="{BASE}/contact.html">Contact</a> · <a href="{BASE}/affiliate-disclosure.html">Affiliate Disclosure</a> · <a href="{BASE}/privacy.html">Privacy</a><br>
Also from SiteToolGuide: <a href="{BASE}/construction-ai/">Construction AI Tools Directory</a> · <a href="{BASE}/claude-skills/">Claude Skills Directory</a><br>
Prices and specs change; verify with the retailer/manufacturer before buying.</footer>
</body></html>"""

def card(a):
    return (f'<div class="card"><p class="meta">{html.escape(a["cat"])} · Updated {TODAY}</p>'
            f'<h3><a href="{BASE}/{a["slug"]}.html">{html.escape(a["title"])}</a></h3>'
            f'<p>{html.escape(a["desc"])}</p></div>')

def breadcrumb(items):
    parts = []
    for label, path in items:
        if path is None:
            parts.append(html.escape(label))
        elif path == "":
            parts.append(f'<a href="{BASE}/">{html.escape(label)}</a>')
        else:
            parts.append(f'<a href="{BASE}/{path}">{html.escape(label)}</a>')
    return f'<p class="breadcrumb">{" &rsaquo; ".join(parts)}</p>'

AUTHOR_BOX = f"""<div class="author"><strong>By Adrian He, civil site engineer.</strong>
Six years on highway, bridge and building sites in China (site engineering, planning &amp; scheduling,
construction documentation), now writing buyer's guides from manufacturer specifications and published
standards. <a href="{BASE}/about.html">About the author</a> ·
<a href="{BASE}/editorial-policy.html">How we review</a></div>"""


def _inline(text):
    out = html.escape(text)
    out = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", out)
    out = re.sub(r"(https://[^\s<]+)", lambda m: f'<a href="{m.group(1).rstrip(".,")}" rel="nofollow sponsored noopener" target="_blank">{m.group(1).rstrip(".,")}</a>' + ("." if m.group(1).endswith(".") else ""), out)
    return out

def _render_sections(sections):
    parts = []
    for heading, blocks in sections:
        parts.append(f"<h2>{html.escape(heading)}</h2>")
        for kind, val in blocks:
            if kind == "p":
                parts.append(f"<p>{_inline(val)}</p>")
            elif kind == "ul":
                parts.append("<ul>" + "".join(f"<li>{_inline(i)}</li>" for i in val) + "</ul>")
            elif kind == "table" and val:
                head = "".join(f"<th>{_inline(c)}</th>" for c in val[0])
                rows = "".join("<tr>" + "".join(f"<td>{_inline(c)}</td>" for c in r) + "</tr>" for r in val[1:])
                parts.append(f'<div class="tablewrap"><table><tr>{head}</tr>{rows}</table></div>')
    return "".join(parts)

def article_html(a):
    picks = "".join(f"""<div class="card"><p class="best">{html.escape(p['best'])}</p><h3>{html.escape(p['name'])}</h3>
<p class="specs">{html.escape(p['specs'])}</p><p>{html.escape(p['body'])}</p></div>""" for p in a["picks"])
    crit = "".join(f"<li>{html.escape(c)}</li>" for c in a["criteria"])
    mist = "".join(f"<li>{html.escape(m)}</li>" for m in a["mistakes"])
    faq = "".join(f"<h3>{html.escape(q)}</h3><p>{html.escape(ans)}</p>" for q, ans in a["faqs"])
    rows = "".join(f"<tr><td>{html.escape(p['name'])}</td><td>{html.escape(p['best'])}</td><td>{html.escape(p['specs'])}</td></tr>" for p in a["picks"])
    same_cat = [x for x in ARTICLES if x["cat"] == a["cat"] and x["slug"] != a["slug"]]
    by_slug = {x["slug"]: x for x in ARTICLES}
    related = [by_slug[s] for s in a.get("related", []) if s in by_slug and s != a["slug"]]
    for x in list(reversed(same_cat))[:2] + same_cat[:2]:
        if x not in related:
            related.append(x)
    related = related[:4]
    if len(related) < 4:
        related += [x for x in ARTICLES if x["cat"] != a["cat"] and x["slug"] != a["slug"]][:4 - len(related)]
    rel_cards = "".join(card(x) for x in related)
    outbound = "".join(
        f'<li><a href="{u}" rel="nofollow sponsored noopener" target="_blank">{html.escape(label)}</a> — {html.escape(note)}</li>'
        for label, u, note in OUTBOUND.get(a["slug"], []))
    cat_path = f"category-{CAT_SLUGS[a['cat']]}.html"
    if a.get("sections"):
        main_content = f"<p>{html.escape(a['intro'])}</p>" + "".join(f"<p>{html.escape(p)}</p>" for p in a.get("intro_extra", [])) + _render_sections(a["sections"])
        if outbound:
            main_content += f"<h2>Where to check current models</h2><ul>{outbound}</ul>"
    else:
        main_content = f"""<p>{html.escape(a['intro'])}</p>
<h2>Quick comparison</h2><div class="tablewrap"><table><tr><th>Pick</th><th>Best for</th><th>Key specs</th></tr>{rows}</table></div>
<h2>How to choose</h2><ul>{crit}</ul>
<h2>Our picks in detail</h2>{picks}
<h2>Where to check current models</h2>
<p>Outbound links below go to the retailer or brand pages for the product classes above, so you can verify current models, specifications and availability before buying. We do not set prices; check the retailer page for today's price and stock.</p>
<ul>{outbound}</ul>
<h2>Common mistakes</h2><ul>{mist}</ul>
<h2>FAQ</h2>{faq}"""
    body = f"""{breadcrumb([("Home", ""), (a["cat"], cat_path), (a["title"], None)])}
<p class="meta">{html.escape(a['cat'])} · Updated {TODAY} · By Adrian He, civil site engineer (6 years highway, bridge &amp; building sites)</p>
<h1>{html.escape(a['title'])}</h1>
{hero_html(a)}
<div class="disclosure"><strong>Affiliate disclosure:</strong> Outbound links on this page go to retailer and brand product/category pages so you can check current models and specifications. Our affiliate accounts are not yet approved, so these links currently earn us nothing. Recommendations are based on manufacturer specs, published standards and site experience, not paid placement. See <a href="{BASE}/affiliate-disclosure.html">full disclosure</a> and our <a href="{BASE}/editorial-policy.html">editorial policy</a>.</div>
{main_content}
{AUTHOR_BOX}
<p class="meta">Method: manufacturer datasheets and published standards (ANSI/ISEA, ASTM, EN/ISO, OSHA, NIOSH) checked {TODAY}; no hands-on lab testing claimed. Verify specs and prices before buying. Questions or corrections: <a href="mailto:yundianmiao@outlook.com">yundianmiao@outlook.com</a>.</p>
<h2>Related guides</h2><div class="grid">{rel_cards}</div>"""
    schema = [
        {"@context": "https://schema.org", "@type": "Article", "headline": a["title"],
         "description": a["desc"], "datePublished": a.get("published", "2026-12-15"), "dateModified": TODAY,
         "author": {"@type": "Person", "name": "Adrian He", "jobTitle": "Civil site engineer",
                    "url": f"{BASE}/about.html"},
         "publisher": {"@type": "Organization", "name": SITE, "url": f"{BASE}/"},
         "mainEntityOfPage": f"{BASE}/{a['slug']}.html",
         **({"image": f"{BASE}/images/{HERO_IMAGES[a['slug']][0]}"} if a["slug"] in HERO_IMAGES else {})},
        {"@context": "https://schema.org", "@type": "FAQPage",
         "mainEntity": [{"@type": "Question", "name": q,
                         "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in a["faqs"]]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList",
         "itemListElement": [
             {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{BASE}/"},
             {"@type": "ListItem", "position": 2, "name": a["cat"], "item": f"{BASE}/{cat_path}"},
             {"@type": "ListItem", "position": 3, "name": a["title"]}]},
    ]
    og_img = f"{BASE}/images/{HERO_IMAGES[a['slug']][0]}" if a["slug"] in HERO_IMAGES else None
    return page(a["title"], a["desc"], a["slug"] + ".html", body, schema, og_image=og_img)

def category_html(cat):
    arts = [a for a in ARTICLES if a["cat"] == cat]
    cards = "".join(card(a) for a in arts)
    body = f"""{breadcrumb([("Home", ""), (cat, None)])}
<h1>{html.escape(cat)} Guides</h1>
<div class="catband"><p>{html.escape(CAT_INTRO.get(cat, ''))}</p>
<p class="meta">{len(arts)} guides · Updated {TODAY} · By Adrian He, civil site engineer</p></div>
<div class="grid">{cards}</div>
{AUTHOR_BOX}"""
    schema = {"@context": "https://schema.org", "@type": "CollectionPage",
              "name": f"{cat} Guides", "description": CAT_INTRO.get(cat, ""),
              "url": f"{BASE}/category-{CAT_SLUGS[cat]}.html"}
    return page(f"{cat} Guides", CAT_INTRO.get(cat, ""), f"category-{CAT_SLUGS[cat]}.html", body, schema, og_type="website")

def main():
    os.makedirs(OUT, exist_ok=True)
    import shutil
    img_src = os.path.join(os.path.dirname(__file__), "hero-images-stock")
    img_dst = os.path.join(OUT, "images")
    os.makedirs(img_dst, exist_ok=True)
    for fname in {v[0] for v in HERO_IMAGES.values()}:
        shutil.copy(os.path.join(img_src, fname), os.path.join(img_dst, fname))
    with open(os.path.join(OUT, "style.css"), "w") as f:
        f.write(CSS)
    cats = []
    for a in ARTICLES:
        if a["cat"] not in cats:
            cats.append(a["cat"])
    # Outdoor first on the homepage: it is the category that matches outdoor/workwear merchants.
    order = ["Outdoor & Workwear", "Measuring Tools", "Safety Gear", "Site Tools"]
    cats.sort(key=lambda c: order.index(c) if c in order else 99)
    sections = ""
    for c in cats:
        cards = "".join(card(a) for a in ARTICLES if a["cat"] == c)
        sections += (f'<h2><a href="{BASE}/category-{CAT_SLUGS[c]}.html">{html.escape(c)}</a></h2>'
                     f'<p>{html.escape(CAT_INTRO.get(c, ""))}</p><div class="grid">{cards}</div>')
    home_body = f"""<div class="hero"><h1>Construction measuring tools, safety gear &amp; outdoor workwear, chosen on site — not in a lab</h1>
<p>{TAG}. Every guide states its method, checks manufacturer specs and published standards, and discloses affiliate status. No paid placements, no invented test results. Updated {TODAY} · {len(ARTICLES)} guides.</p></div>
<p>Our <a href="{BASE}/category-outdoor-workwear.html">outdoor &amp; workwear guides</a> cover the gear crews actually wear in bad weather — waterproof work boots, rain gear, headlamps, winter gloves and layering systems — the same categories outdoor and workwear retailers stock, reviewed from a working site engineer's perspective. Measuring-tool and safety-gear guides apply the same method to instruments and PPE.</p>
{sections}
<h2>Our directories</h2>
<p>SiteToolGuide also maintains two searchable directories, curated by the same operator: the <a href="{BASE}/construction-ai/">Construction AI Tools Directory</a> (394 construction software and AI tools with plain-English summaries and official links) and the <a href="{BASE}/claude-skills/">Claude Skills Directory</a> (Claude Skills from official and community GitHub repositories, with install guides and source links). Directory listings are not endorsements; see our <a href="{BASE}/editorial-policy.html">editorial policy</a>.</p>
{AUTHOR_BOX}"""
    home = page("Construction Measuring Tools, Safety Gear & Outdoor Workwear Guides",
        "Buyer's guides for laser measures, laser levels, construction safety gear and outdoor workwear (waterproof boots, rain gear, headlamps, winter layering), written from 6 years of site engineering experience.",
        "", home_body,
        {"@context": "https://schema.org", "@type": "WebSite", "name": SITE, "url": f"{BASE}/",
         "author": {"@type": "Person", "name": "Adrian He"}},
        og_type="website")
    open(os.path.join(OUT, "index.html"), "w").write(home)
    for a in ARTICLES:
        open(os.path.join(OUT, a["slug"] + ".html"), "w").write(article_html(a))
    for c in cats:
        open(os.path.join(OUT, f"category-{CAT_SLUGS[c]}.html"), "w").write(category_html(c))
    disc = page("Affiliate Disclosure", "How SiteToolGuide earns money and how recommendations are made.", "affiliate-disclosure.html",
      f"""{breadcrumb([("Home", ""), ("Affiliate Disclosure", None)])}
<h1>Affiliate Disclosure</h1><p>SiteToolGuide is a buyer's guide that may become reader-supported in future. We plan to apply to affiliate networks and programs (for example PartnerStack, AvantLink, CJ Affiliate, Awin and the Amazon Associates Program); we are not currently approved by or earning through any of them. If a program approves us in future, we may earn a commission when you buy through qualifying links on this site, at no extra cost to you, and this page will be updated before such links go live.</p>
<p><strong>Current status ({TODAY}):</strong> affiliate accounts are not yet approved. Outbound links go to retailer and brand pages for specification checking and currently earn nothing; if a program approves us, qualifying links may earn a commission at no extra cost to you.</p>
<p>This disclosure also covers our directories — the <a href="{BASE}/construction-ai/">Construction AI Tools Directory</a> and the <a href="{BASE}/claude-skills/">Claude Skills Directory</a>. Directory listings are not endorsements and are never pay-to-rank; outbound links there currently earn nothing.</p>
<p>Recommendations are based on manufacturer specifications, published standards (ANSI/ISEA, ASTM, EN/ISO, OSHA, NIOSH) and the editor's construction site experience. We do not accept payment for placement or ranking, and we do not claim hands-on lab testing we have not performed. See our <a href="{BASE}/editorial-policy.html">editorial policy</a>.</p>""")
    open(os.path.join(OUT, "affiliate-disclosure.html"), "w").write(disc)
    priv = page("Privacy Policy", "What data SiteToolGuide collects (almost none).", "privacy.html",
      f"""{breadcrumb([("Home", ""), ("Privacy Policy", None)])}
<h1>Privacy Policy</h1>
<p class="meta">Last updated 2026-12-23 · Applies to SiteToolGuide and its directories (Construction AI Tools, Claude Skills)</p>
<h2>Who operates this site</h2>
<p>SiteToolGuide is operated by <strong>Adrian He (Jiangling He)</strong>, based in Chongqing, China. Contact: <a href="mailto:yundianmiao@outlook.com">yundianmiao@outlook.com</a>. This page describes what actually happens on the site today — nothing planned is described as already live.</p>
<h2>What we collect directly</h2>
<p>Almost nothing. This is a static website: we run no accounts, no comments and no contact forms, and we do not sell personal data. If you email us, we use your email address and message only to reply and to handle corrections or enquiries, and we keep the thread in our mailbox.</p>
<h2>Hosting logs</h2>
<p>The site is hosted on GitHub Pages. GitHub may log standard server data (IP address, browser type, pages visited, timestamps) for security and operations, under GitHub's own privacy statement. We do not receive or process those logs ourselves.</p>
<h2>Advertising</h2>
<p>Pages on the main SiteToolGuide site load the Google AdSense script. Google and its partners may use cookies or similar technologies to serve and measure ads, including personalised ads based on your visits to this and other sites. You can review and control this in <a href="https://myadcenter.google.com/" rel="noopener">Google My Ad Center</a> and at <a href="https://policies.google.com/technologies/ads" rel="noopener">Google's advertising policies</a>. The two directories do not load the AdSense script.</p>
<h2>Affiliate links</h2>
<p>Our affiliate accounts are <strong>not yet approved</strong>, so outbound retailer, brand and directory links currently earn us nothing and set no affiliate attribution cookies through us. If a program approves us in future, qualifying links may earn a commission and the network may set cookies to attribute purchases; this page and our <a href="{BASE}/affiliate-disclosure.html">affiliate disclosure</a> will be updated before such links go live.</p>
<h2>Analytics and newsletters</h2>
<p>We do not currently run web analytics or a newsletter on these sites, so there is no analytics tracking or mailing-list data to describe. If that changes, this page will be updated before the tool goes live, naming the provider and what it collects.</p>
<h2>Outbound links</h2>
<p>Guides and directory listings link to retailer, brand, vendor and GitHub pages. Those sites have their own privacy policies; we are not responsible for their data practices.</p>
<h2>Your choices and questions</h2>
<p>You can block or delete cookies in your browser settings; the site works without them. For any privacy question, or to ask what email correspondence we hold about you, contact <a href="mailto:yundianmiao@outlook.com">yundianmiao@outlook.com</a>.</p>""")
    open(os.path.join(OUT, "privacy.html"), "w").write(priv)
    about = page("About", "SiteToolGuide is operated by Adrian He (Jiangling He), a civil site engineer in Chongqing, China: buyer's guides for measuring tools, safety gear and outdoor workwear.", "about.html",
      f"""{breadcrumb([("Home", ""), ("About", None)])}
<h1>About SiteToolGuide</h1>
<p><strong>SiteToolGuide is operated by Jiangling He, based in Chongqing, China.</strong></p>
<h2>Who writes this site</h2>
<p>Jiangling He is a civil site engineer with six years of site experience in China: residential construction in Lanzhou (2020–2022), then highway and high-speed-rail projects with China Railway Fourth Bureau (2022–2026) across Weifang, Liangshan and Wuhan, progressing from site technician to engineering supervisor and planning &amp; scheduling supervisor. The work covered setting-out and measurement, construction documentation, progress planning, and coordination with owners and supervisors — the daily reality behind every guide on this site.</p>
<p>He also operates e-commerce stores (Amazon US/Japan and a Xianyu shop in China), so product and retail coverage comes from day-to-day selling as well as site work, not from press releases.</p>
<h2>What we publish</h2>
<p>English buyer's guides in four categories: <a href="{BASE}/category-outdoor-workwear.html">outdoor &amp; workwear</a> (waterproof boots, rain gear, headlamps, winter layering), <a href="{BASE}/category-measuring-tools.html">measuring tools</a>, <a href="{BASE}/category-safety-gear.html">safety gear</a> and site tools — {len(ARTICLES)} guides and growing, each date-stamped and reviewed against manufacturer specifications and published standards.</p>
<p>We also maintain two directories: the <a href="{BASE}/construction-ai/">Construction AI Tools Directory</a> (394 tools) and the <a href="{BASE}/claude-skills/">Claude Skills Directory</a>. Listings there are curated indexes with official/source links, not endorsements.</p>
<h2>How we work</h2>
<p>Method: manufacturer datasheets, published standards and vendor documentation checked at publication; clear disclosure of affiliate status; and no invented hands-on test claims. Full detail in our <a href="{BASE}/editorial-policy.html">editorial policy</a>.</p>
<p class="meta">Page last updated: {TODAY}. Content guides are reviewed and date-stamped on each page.</p>
<h2>Contact</h2>
<p>Operator: Adrian He (Jiangling He), Chongqing, China<br>
Email: <a href="mailto:yundianmiao@outlook.com">yundianmiao@outlook.com</a><br>
LinkedIn: <a href="https://www.linkedin.com/in/jiangling-he-a23117440">linkedin.com/in/jiangling-he-a23117440</a></p>
<h2>Affiliate disclosure</h2>
<p>Some links on this site may become affiliate links once our accounts are approved. If you buy through them, we may earn a commission at no extra cost to you. Recommendations are based on documented specifications, standards and operating experience, not paid placement. See our full <a href="{BASE}/affiliate-disclosure.html">affiliate disclosure</a>.</p>""")
    open(os.path.join(OUT, "about.html"), "w").write(about)
    policy = page("Editorial Policy", "How SiteToolGuide researches, writes and updates buyer's guides: sources, standards, affiliate rules and corrections.", "editorial-policy.html",
      f"""{breadcrumb([("Home", ""), ("Editorial Policy", None)])}
<h1>Editorial Policy — How We Review</h1>
<p class="meta">Last updated 2026-12-23 · Applies to every guide on SiteToolGuide and to listings in our Construction AI Tools and Claude Skills directories</p>
<h2>What kind of publisher we are</h2>
<p>SiteToolGuide is a content and product-comparison publisher. We write buyer's guides for readers actively choosing measuring tools, safety gear and outdoor workwear. We do not run coupon, cashback, toolbar, incentivised-traffic or brand-term paid-search models.</p>
<h2>Sources</h2>
<ul>
<li>Manufacturer datasheets and official product documentation for specifications.</li>
<li>Published standards where they govern the category: ANSI/ISEA and ASTM (US), EN/ISO (EU), OSHA and NIOSH guidance for workplace hazards.</li>
<li>The editor's six years of civil site engineering experience for use-case judgement: what breaks, what gets left in the cabin, what site rules actually require.</li>
</ul>
<h2>What we do not claim</h2>
<p>We do not claim hands-on laboratory testing we have not performed, and we do not invent prices, sales figures, ratings or test results. Where a figure is manufacturer-rated (for example headlamp lumens or waterproof ratings), we say so and explain how to verify it. Product classes and example model lines are named so readers can check current specifications with the retailer or manufacturer before buying.</p>
<h2>Affiliate links and independence</h2>
<p>We plan to apply to affiliate networks such as PartnerStack, AvantLink, CJ Affiliate, Awin and Amazon Associates; we are not currently approved by any of them. If approved in future, some links may earn a commission at no extra cost to the reader. Until then, outbound retailer/brand links earn nothing. Commission never determines inclusion or ranking; we do not accept paid placement. Every guide carries a disclosure, and the full position is on our <a href="{BASE}/affiliate-disclosure.html">affiliate disclosure</a> page.</p>
<h2>Updates and corrections</h2>
<p>Guides are date-stamped and reviewed when standards, model lines or specifications change. If you spot an error — a wrong standard, an outdated specification, a broken link — email <a href="mailto:yundianmiao@outlook.com">yundianmiao@outlook.com</a> and we will check the source and correct the page.</p>
<h2>Directory listings</h2>
<p>The <a href="{BASE}/construction-ai/">Construction AI Tools Directory</a> lists real construction software and AI tools, each checked for a working official website before listing, summarised in our own words from the vendor's public documentation and the editor's site experience. The <a href="{BASE}/claude-skills/">Claude Skills Directory</a> indexes Claude Skills from public GitHub repositories, showing public metadata (name, description, category, source) and linking back to the original project; we do not copy skill body text.</p>
<ul>
<li><strong>Fit:</strong> a tool or skill is listed because it is real, publicly reachable and relevant to its directory — never because anyone paid. Listings are not endorsements, certifications or safety approvals.</li>
<li><strong>Price:</strong> we do not publish prices we cannot verify from the official source at listing time; check the official site for current pricing and terms.</li>
<li><strong>Data:</strong> counts and categories are maintained from the listing data itself. Where a total cannot be verified against deduplicated source data, we do not publish the total.</li>
<li><strong>Export/source:</strong> every listing links to the official website or original repository so readers can verify claims at the source.</li>
<li><strong>Support:</strong> we do not provide support for listed products. Corrections, removal requests and listing submissions go to <a href="mailto:yundianmiao@outlook.com">yundianmiao@outlook.com</a>; verified errors are corrected and stale listings removed.</li>
<li><strong>Categories:</strong> each listing has one primary category, used for counts, and at most one secondary tag, which is never double-counted. Near-duplicate or related products (for example a product and its parent company) are kept as separate listings only where each has its own official presence, with a cross-note explaining the relationship.</li>
</ul>
<h2>Author</h2>
<p>Guides are written by Adrian He (Jiangling He), civil site engineer. Background on the <a href="{BASE}/about.html">About page</a>.</p>""")
    open(os.path.join(OUT, "editorial-policy.html"), "w").write(policy)
    contact = page("Contact", "Contact SiteToolGuide: operator Adrian He (Jiangling He), Chongqing, China. Email yundianmiao@outlook.com.", "contact.html",
      f"""{breadcrumb([("Home", ""), ("Contact", None)])}
<h1>Contact SiteToolGuide</h1>
<p>SiteToolGuide is operated by <strong>Adrian He (Jiangling He)</strong>, a civil site engineer based in Chongqing, China.</p>
<div class="card"><h3>Email</h3><p><a href="mailto:yundianmiao@outlook.com">yundianmiao@outlook.com</a></p>
<p>For corrections to guides, affiliate program questions, and merchant or network enquiries. We read every message; replies come from the operator directly.</p></div>
<div class="card"><h3>Professional profile</h3><p>LinkedIn: <a href="https://www.linkedin.com/in/jiangling-he-a23117440">linkedin.com/in/jiangling-he-a23117440</a></p></div>
<div class="card"><h3>Anti-fraud note</h3><p>We only contact people from <strong>yundianmiao@outlook.com</strong> and this website. We will never ask you for identity documents, bank cards, passwords, verification codes, or any payment to be listed, reviewed or "approved". Anyone asking for those in our name is not us — do not send anything, and please forward the message to the email above so we can warn others.</p></div>
<p>Before writing, you may find the answer in our <a href="{BASE}/editorial-policy.html">editorial policy</a> (how we review), <a href="{BASE}/affiliate-disclosure.html">affiliate disclosure</a> (how we earn), or <a href="{BASE}/about.html">About page</a> (who we are).</p>
<p class="meta">Page last updated: {TODAY}.</p>""")
    open(os.path.join(OUT, "contact.html"), "w").write(contact)
    partner = page("Partner With Us", "SiteToolGuide business model, audience, content categories and promotion strategy for affiliate networks and merchants: content/comparison publishing, SEO, Pinterest, Quora and short video, with full disclosure and no coupon, cashback or brand-term bidding.", "partner-with-us.html",
      f"""{breadcrumb([("Home", ""), ("Partner With Us", None)])}
<h1>Partner With Us — Business &amp; Promotion Strategy</h1>
<p class="meta">Last updated {TODAY} · Operator: Adrian He (Jiangling He), Chongqing, China · Contact: <a href="mailto:yundianmiao@outlook.com">yundianmiao@outlook.com</a></p>
<h2>What SiteToolGuide is</h2>
<p>SiteToolGuide is an English-language <strong>content and product-comparison publisher</strong> for people choosing construction measuring tools, safety gear and outdoor workwear. It is operated by Adrian He (Jiangling He), a civil site engineer with six years on residential, highway and high-speed-rail sites in China (Lanzhou, Weifang, Liangshan and Wuhan), progressing from site technician to engineering supervisor and planning &amp; scheduling supervisor. He also operates e-commerce stores, so coverage is informed by both site practice and day-to-day retail operations.</p>
<p>The site currently publishes <strong>{len(ARTICLES)} buyer's guides</strong> across four categories: <a href="{BASE}/category-outdoor-workwear.html">outdoor &amp; workwear</a> (waterproof work boots, rain gear, headlamps, winter gloves, thermal base layers, work pants, packs and layering systems), <a href="{BASE}/category-measuring-tools.html">measuring tools</a> (laser distance measurers, laser levels, tape measures, angle finders), <a href="{BASE}/category-safety-gear.html">safety gear</a> (eye, hearing, respiratory, hand and knee protection) and site tools. Every guide is date-stamped, states its method, compares documented specifications, explains the governing standards (ANSI/ISEA, ASTM, EN/ISO, OSHA, NIOSH where relevant), lists common buying mistakes and answers reader FAQs.</p>
<p>Alongside the guides, SiteToolGuide operates two directories under the same operator and disclosure rules: the <a href="{BASE}/construction-ai/">Construction AI Tools Directory</a> (394 tools) and the <a href="{BASE}/claude-skills/">Claude Skills Directory</a>. Directory listings are not endorsements and are never pay-to-rank.</p>
<h2>Business model</h2>
<ul>
<li><strong>Affiliate content/comparison:</strong> once approved by a network or merchant, relevant guides link to the merchant's product or category pages. We may earn a commission at no extra cost to the reader. Until approval, outbound retailer/brand links earn nothing.</li>
<li><strong>Reader-first ranking:</strong> inclusion and ranking are based on documented specifications, standards fit and site use cases. We do not accept paid placement, and commission does not buy a higher ranking.</li>
<li><strong>What we do not do:</strong> no coupon or voucher aggregation, no cashback, no toolbar or browser-extension traffic, no incentivised clicks, no pop-unders, no brand-term paid search, no trademark bidding, no doorway pages, no copied merchant copy, and no invented hands-on test results, prices, ratings or sales figures.</li>
<li><strong>Disclosure:</strong> every guide carries an affiliate disclosure, with the full position on our <a href="{BASE}/affiliate-disclosure.html">affiliate disclosure</a> page and method on our <a href="{BASE}/editorial-policy.html">editorial policy</a> page. Social and video posts that contain affiliate links will disclose the relationship in the post itself.</li>
</ul>
<h2>Audience and merchant fit</h2>
<p>Our target readers are site engineers, foremen, tradespeople, outdoor crews and serious DIY buyers who search with purchase intent — “best waterproof work boots”, “composite toe vs steel toe”, “how to choose a laser level” — and need standards explained in plain language before they buy. That makes the site a natural fit for:</p>
<ul>
<li>Outdoor and workwear retailers (boots, rain gear, headlamps, gloves, base layers, packs);</li>
<li>Tool and measuring-instrument brands and retailers;</li>
<li>PPE and safety-equipment merchants;</li>
<li>Construction and field-service software that site teams genuinely use — scheduling, documentation, measurement and inspection tools — covered only where we can explain the workflow from site experience and link it honestly to a guide.</li>
</ul>
<p>We would rather start with a small number of well-matched programs, place links only where the product genuinely belongs in the comparison, and prove quality before expanding. If a merchant's range does not fit a guide, we will not force it in.</p>
<h2>Promotion strategy</h2>
<h3>1. Search (primary channel)</h3>
<p>Each guide targets a real buying question, with a comparison table, selection criteria, standards explanation, mistakes to avoid and FAQs. Category pages and related-guide internal links keep readers moving between the shortlist and the detail. The three sitemaps (guides and both directories) were submitted to Google Search Console and Bing Webmaster Tools in December 2026, and we plan to push new and updated URLs via IndexNow; pages already carry canonical URLs, Open Graph/Twitter metadata and Article/FAQ/Breadcrumb structured data. The next content phase adds problem-led long-tail guides (for example what IP ratings mean, composite vs steel toe trade-offs, and winter layering checklists) that link back into the main comparison guides.</p>
<h3>2. Pinterest</h3>
<p>Outdoor workwear is a visual, searchable category on Pinterest, and we plan to build a presence there: vertical Pins for the workwear and gear guides (boots, rain gear, headlamps, layering), organised into Outdoor Workwear and Site Tools boards, each linking to the full guide with affiliate disclosure where a link is monetised. We do not claim an established Pinterest audience today; posting will be manual and paced — quality over volume, no automated spam.</p>
<h3>3. Quora and community answers</h3>
<p>We plan to answer genuine buying questions (for example which boot toe type suits cold sites) with self-contained, useful answers based on standards and site experience, linking to the full guide only where it adds detail and disclosing any affiliate relationship. This channel is planned, not an established presence we claim today. In forums such as construction and tools communities, we will participate as a practitioner first and follow each community's self-promotion rules — no link dropping.</p>
<h3>4. Short video</h3>
<p>Planned 60-second explainers turn one standard per video into plain language — IP65, safety-toe classes, headlamp lumens, rain-gear waterproof ratings, winter layering — with the description linking to the matching guide and disclosing affiliate links. Video is a discovery channel; the guide remains the comparison and conversion page.</p>
<h3>5. Professional profile</h3>
<p>The operator's LinkedIn profile (<a href="https://www.linkedin.com/in/jiangling-he-a23117440">linkedin.com/in/jiangling-he-a23117440</a>) identifies him as the site operator, so networks and merchants can verify a real person with a relevant professional background behind the site.</p>
<h2>Honest status and 90-day plan</h2>
<p>SiteToolGuide launched in December 2026 and is a new site: traffic is currently minimal and we do not claim otherwise. The first 90 days are for indexing, content depth and channel setup — Search Console and Bing sitemap submission was completed in December 2026 (indexing is still ramping up and we claim no traffic figures), IndexNow submission is planned, and the content plan above is being executed guide by guide. We review search impressions and clicks at day 30, 60 and 90; if a channel produces nothing, we fix indexing and content first rather than buying traffic. We do not buy traffic, links or engagement at any stage.</p>
<h2>What we ask of partners</h2>
<p>A fair trial with a small set of well-matched programs, clear brand and linking rules, and feedback if a placement or claim needs correcting — we correct pages promptly when a specification or standard changes. In return we offer relevant, disclosed, standards-based content written by a practitioner, no brand-term bidding, no coupon or cashback cannibalisation, and a named operator who answers email directly.</p>
<p><strong>Contact:</strong> Adrian He (Jiangling He) · <a href="mailto:yundianmiao@outlook.com">yundianmiao@outlook.com</a> · Chongqing, China · <a href="https://www.linkedin.com/in/jiangling-he-a23117440">LinkedIn</a></p>""")
    open(os.path.join(OUT, "partner-with-us.html"), "w").write(partner)
    urls = ([f"{BASE}/"] + [f"{BASE}/category-{CAT_SLUGS[c]}.html" for c in cats]
            + [f"{BASE}/{a['slug']}.html" for a in ARTICLES]
            + [f"{BASE}/construction-ai/", f"{BASE}/claude-skills/", f"{BASE}/about.html", f"{BASE}/editorial-policy.html", f"{BASE}/partner-with-us.html", f"{BASE}/contact.html",
               f"{BASE}/affiliate-disclosure.html", f"{BASE}/privacy.html"])
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
         "".join(f"<url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    open(os.path.join(OUT, "sitemap.xml"), "w").write(sm)
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\nSitemap: {BASE}/construction-ai/sitemap.xml\nSitemap: {BASE}/claude-skills/sitemap.xml\n")
    print(f"built {len(ARTICLES)} articles, {len(cats)} categories, {len(urls)} urls -> {OUT}")

if __name__ == "__main__":
    main()
