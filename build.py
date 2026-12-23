#!/usr/bin/env python3
"""Zero-dependency static site generator for SiteToolGuide.
Template evaluation (2026-12-15): AstroWind (arthelokyo/astrowind, ~6,190 stars, MIT,
Astro+Tailwind, sitemap/RSS/OG) and ScrewFast (mearashadowfax/ScrewFast, ~1,455 stars,
MIT) were evaluated first per GitHub-first rule. Both are good but pull a full Node
toolchain for what is, at validation stage, 12 static articles. Output HTML/SEO is
equivalent with zero dependencies, faster to deploy and audit; migrate to AstroWind
if the 90-day test passes and content volume grows.
"""
import html, json, os, datetime

BASE = "https://kkvlove.github.io/sitetoolguide"
OUT = os.path.join(os.path.dirname(__file__), "site")
TODAY = "2026-12-23"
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
 "best-laser-distance-measurer-construction": [
  ("Bosch Tools (official site)", "https://www.boschtools.com/", "GLM laser measure range and datasheets"),
  ("Leica Geosystems (official site)", "https://www.leica-geosystems.com/", "DISTO laser distance meters"),
  ("Grainger safety & tools catalogue", "https://www.grainger.com/category/safety", "US industrial retailer listings")],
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
  ("Grainger safety catalogue", "https://www.grainger.com/category/safety", "earplugs and earmuffs with NRR ratings"),
  ("Uline (official site)", "https://www.uline.com/", "hearing protection listings"),
  ("Ergodyne (official site)", "https://www.ergodyne.com/", "hearing protection range")],
 "best-respirator-concrete-dust-silica": [
  ("MSA Safety (official site)", "https://www.msasafety.com/", "half-mask respirators and filters"),
  ("Sundstrom Safety (official site)", "https://www.sundstromsafety.com/", "half-mask respirator systems"),
  ("GVS (official site)", "https://www.gvs.com/", "respiratory protection range")],
 "best-knee-pads-concrete-work": [
  ("Ergodyne (official site)", "https://www.ergodyne.com/", "ProFlex knee pad range"),
  ("Grainger safety catalogue", "https://www.grainger.com/category/safety", "knee pad listings"),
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
  ("Grainger safety catalogue", "https://www.grainger.com/category/safety", "NRR-rated plugs and muffs"),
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
 dict(slug="best-cordless-drill-driver-site-diy", cat="Site Tools", published="2026-12-23",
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
"""

CAT_SLUGS = {
    "Measuring Tools": "measuring-tools",
    "Safety Gear": "safety-gear",
    "Outdoor & Workwear": "outdoor-workwear",
    "Site Tools": "site-tools",
}
CAT_INTRO = {
    "Measuring Tools": "Laser distance measurers, laser levels, tape measures and angle finders — the instruments site engineers use daily, compared on range, accuracy, sealing and daylight visibility from manufacturer datasheets.",
    "Safety Gear": "Eye, hearing, respiratory, hand and knee protection compared against ANSI/ISEA, OSHA and EN standards, so the rating on the box matches the hazard on your site.",
    "Outdoor & Workwear": "Waterproof boots, rain gear, headlamps, winter gloves, work pants, base layers and packs — gear for crews who work outdoors in bad weather, reviewed from a site engineer's perspective with the same standards outdoor retailers use.",
    "Site Tools": "Tool belts, carry systems and the daily measuring kit — what a site engineer actually carries, and in what order to buy it.",
}
NAV = [("Home", ""), ("Outdoor & Workwear", "category-outdoor-workwear.html"),
       ("Measuring Tools", "category-measuring-tools.html"), ("Safety Gear", "category-safety-gear.html"),
       ("About", "about.html"), ("Editorial Policy", "editorial-policy.html"),
       ("Partner With Us", "partner-with-us.html"),
       ("Construction AI Tools", "construction-ai/"), ("Claude Skills", "claude-skills/"),
       ("Contact", "contact.html"), ("Affiliate Disclosure", "affiliate-disclosure.html")]

def page(title, desc, path, body, schema=None, og_type="article"):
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
<meta name="twitter:card" content="summary"><meta name="robots" content="index,follow"><meta name="msvalidate.01" content="5FA2BAF957CDC9B54AD197EFB39D8137" />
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

def article_html(a):
    picks = "".join(f"""<div class="card"><p class="best">{html.escape(p['best'])}</p><h3>{html.escape(p['name'])}</h3>
<p class="specs">{html.escape(p['specs'])}</p><p>{html.escape(p['body'])}</p></div>""" for p in a["picks"])
    crit = "".join(f"<li>{html.escape(c)}</li>" for c in a["criteria"])
    mist = "".join(f"<li>{html.escape(m)}</li>" for m in a["mistakes"])
    faq = "".join(f"<h3>{html.escape(q)}</h3><p>{html.escape(ans)}</p>" for q, ans in a["faqs"])
    rows = "".join(f"<tr><td>{html.escape(p['name'])}</td><td>{html.escape(p['best'])}</td><td>{html.escape(p['specs'])}</td></tr>" for p in a["picks"])
    related = [x for x in ARTICLES if x["cat"] == a["cat"] and x["slug"] != a["slug"]][:4]
    if len(related) < 4:
        related += [x for x in ARTICLES if x["cat"] != a["cat"] and x["slug"] != a["slug"]][:4 - len(related)]
    rel_cards = "".join(card(x) for x in related)
    outbound = "".join(
        f'<li><a href="{u}" rel="nofollow sponsored noopener" target="_blank">{html.escape(label)}</a> — {html.escape(note)}</li>'
        for label, u, note in OUTBOUND.get(a["slug"], []))
    cat_path = f"category-{CAT_SLUGS[a['cat']]}.html"
    body = f"""{breadcrumb([("Home", ""), (a["cat"], cat_path), (a["title"], None)])}
<p class="meta">{html.escape(a['cat'])} · Updated {TODAY} · By Adrian He, civil site engineer (6 years highway, bridge &amp; building sites)</p>
<h1>{html.escape(a['title'])}</h1>
<div class="disclosure"><strong>Affiliate disclosure:</strong> Outbound links on this page go to retailer and brand product/category pages so you can check current models and specifications. If our affiliate accounts are approved, some of those links may earn us a commission at no extra cost to you; until approval they earn nothing. Recommendations are based on manufacturer specs, published standards and site experience, not paid placement. See <a href="{BASE}/affiliate-disclosure.html">full disclosure</a> and our <a href="{BASE}/editorial-policy.html">editorial policy</a>.</div>
<p>{html.escape(a['intro'])}</p>
<h2>Quick comparison</h2><div class="tablewrap"><table><tr><th>Pick</th><th>Best for</th><th>Key specs</th></tr>{rows}</table></div>
<h2>How to choose</h2><ul>{crit}</ul>
<h2>Our picks in detail</h2>{picks}
<h2>Where to check current models</h2>
<p>Outbound links below go to the retailer or brand pages for the product classes above, so you can verify current models, specifications and availability before buying. We do not set prices; check the retailer page for today's price and stock.</p>
<ul>{outbound}</ul>
<h2>Common mistakes</h2><ul>{mist}</ul>
<h2>FAQ</h2>{faq}
{AUTHOR_BOX}
<p class="meta">Method: manufacturer datasheets and published standards (ANSI/ISEA, ASTM, EN/ISO, OSHA, NIOSH) checked {TODAY}; no hands-on lab testing claimed. Verify specs and prices before buying. Questions or corrections: <a href="mailto:yundianmiao@outlook.com">yundianmiao@outlook.com</a>.</p>
<h2>Related guides</h2><div class="grid">{rel_cards}</div>"""
    schema = [
        {"@context": "https://schema.org", "@type": "Article", "headline": a["title"],
         "description": a["desc"], "datePublished": a.get("published", "2026-12-15"), "dateModified": TODAY,
         "author": {"@type": "Person", "name": "Adrian He", "jobTitle": "Civil site engineer",
                    "url": f"{BASE}/about.html"},
         "publisher": {"@type": "Organization", "name": SITE, "url": f"{BASE}/"},
         "mainEntityOfPage": f"{BASE}/{a['slug']}.html"},
        {"@context": "https://schema.org", "@type": "FAQPage",
         "mainEntity": [{"@type": "Question", "name": q,
                         "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in a["faqs"]]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList",
         "itemListElement": [
             {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{BASE}/"},
             {"@type": "ListItem", "position": 2, "name": a["cat"], "item": f"{BASE}/{cat_path}"},
             {"@type": "ListItem", "position": 3, "name": a["title"]}]},
    ]
    return page(a["title"], a["desc"], a["slug"] + ".html", body, schema)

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
<h1>Affiliate Disclosure</h1><p>SiteToolGuide is a reader-supported buyer's guide. Once approved, we may earn a commission through PartnerStack, AvantLink, CJ Affiliate, Awin and the Amazon Associates Program when you buy through links on this site, at no extra cost to you.</p>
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
<p>Once approved, some links may earn a commission through affiliate networks such as PartnerStack, AvantLink, CJ Affiliate, Awin and Amazon Associates, at no extra cost to the reader. Until approval, outbound retailer/brand links earn nothing. Commission never determines inclusion or ranking; we do not accept paid placement. Every guide carries a disclosure, and the full position is on our <a href="{BASE}/affiliate-disclosure.html">affiliate disclosure</a> page.</p>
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
<p>Each guide targets a real buying question, with a comparison table, selection criteria, standards explanation, mistakes to avoid and FAQs. Category pages and related-guide internal links keep readers moving between the shortlist and the detail. We plan to submit the three sitemaps (guides and both directories) to Google Search Console and Bing Webmaster Tools and to push new and updated URLs via IndexNow; pages already carry canonical URLs, Open Graph/Twitter metadata and Article/FAQ/Breadcrumb structured data. The next content phase adds problem-led long-tail guides (for example what IP ratings mean, composite vs steel toe trade-offs, and winter layering checklists) that link back into the main comparison guides.</p>
<h3>2. Pinterest</h3>
<p>Outdoor workwear is a visual, searchable category on Pinterest. We publish vertical Pins for the workwear and gear guides (boots, rain gear, headlamps, layering), organised into Outdoor Workwear and Site Tools boards, each linking to the full guide with affiliate disclosure where a link is monetised. Posting is manual and paced — quality over volume, no automated spam.</p>
<h3>3. Quora and community answers</h3>
<p>We answer genuine buying questions (for example which boot toe type suits cold sites) with a self-contained, useful answer based on standards and site experience, linking to the full guide only where it adds detail and disclosing any affiliate relationship. In forums such as construction and tools communities, we participate as a practitioner first and follow each community's self-promotion rules — no link dropping.</p>
<h3>4. Short video</h3>
<p>Planned 60-second explainers turn one standard per video into plain language — IP65, safety-toe classes, headlamp lumens, rain-gear waterproof ratings, winter layering — with the description linking to the matching guide and disclosing affiliate links. Video is a discovery channel; the guide remains the comparison and conversion page.</p>
<h3>5. Professional profile</h3>
<p>The operator's LinkedIn profile (<a href="https://www.linkedin.com/in/jiangling-he-a23117440">linkedin.com/in/jiangling-he-a23117440</a>) identifies him as the site operator, so networks and merchants can verify a real person with a relevant professional background behind the site.</p>
<h2>Honest status and 90-day plan</h2>
<p>SiteToolGuide launched in December 2026 and is a new site: traffic is currently minimal and we do not claim otherwise. The first 90 days are for indexing, content depth and channel setup — Search Console and Bing verification and sitemap submission are planned next steps, IndexNow submission is planned once the sitemaps are registered, and the content plan above is being executed guide by guide. We review search impressions and clicks at day 30, 60 and 90; if a channel produces nothing, we fix indexing and content first rather than buying traffic. We do not buy traffic, links or engagement at any stage.</p>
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
