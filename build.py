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
TODAY = "2026-12-18"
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
]

CSS = """*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:#17202a;line-height:1.65;background:#fff}
header{background:#0f2a43;color:#fff;padding:14px 20px}header a{color:#fff;text-decoration:none;font-weight:700;font-size:20px}
nav a{color:#cfe3f5;margin-right:16px;font-size:14px;font-weight:400}
main{max-width:860px;margin:0 auto;padding:24px 20px 60px}h1{font-size:32px;line-height:1.25}h2{margin-top:36px}
.card{border:1px solid #dde5ec;border-radius:10px;padding:16px 18px;margin:14px 0}.specs{color:#44566a;font-size:14px}
.best{color:#0b6e4f;font-weight:700}.disclosure{background:#fff7e6;border:1px solid #f0d9a0;border-radius:8px;padding:12px 16px;font-size:14px}
footer{background:#f2f5f8;padding:20px;text-align:center;font-size:13px;color:#556}
a{color:#0b5cad}.meta{color:#667;font-size:13px}table{border-collapse:collapse;width:100%}td,th{border:1px solid #dde5ec;padding:8px;text-align:left}"""

def page(title, desc, path, body, schema=None):
    canon = f"{BASE}/{path}" if path else f"{BASE}/"
    ld = f'<script type="application/ld+json">{json.dumps(schema)}</script>' if schema else ""
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} | {SITE}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="article"><meta name="robots" content="index,follow">
<link rel="stylesheet" href="{BASE}/style.css">{ld}<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-9358198500312097" crossorigin="anonymous"></script></head><body>
<header><a href="{BASE}/">{SITE}</a><nav><a href="{BASE}/">Home</a><a href="{BASE}/affiliate-disclosure.html">Affiliate Disclosure</a><a href="{BASE}/privacy.html">Privacy</a><a href="{BASE}/about.html">About</a></nav></header>
<main>{body}</main>
<footer>{SITE} — {TAG}. Operated by Jiangling He, Chongqing, China. <a href="{BASE}/about.html">About</a> · <a href="{BASE}/affiliate-disclosure.html">Affiliate Disclosure</a>. Prices and specs change; verify with the retailer/manufacturer before buying.</footer>
</body></html>"""

def article_html(a):
    picks = "".join(f"""<div class="card"><p class="best">{html.escape(p['best'])}</p><h3>{html.escape(p['name'])}</h3>
<p class="specs">{html.escape(p['specs'])}</p><p>{html.escape(p['body'])}</p>
<p><em>Affiliate link placeholder — to be replaced after CJ / Awin / Amazon Associates approval. No commission link is active yet.</em></p></div>""" for p in a["picks"])
    crit = "".join(f"<li>{html.escape(c)}</li>" for c in a["criteria"])
    mist = "".join(f"<li>{html.escape(m)}</li>" for m in a["mistakes"])
    faq = "".join(f"<h3>{html.escape(q)}</h3><p>{html.escape(ans)}</p>" for q, ans in a["faqs"])
    rows = "".join(f"<tr><td>{html.escape(p['name'])}</td><td>{html.escape(p['best'])}</td><td>{html.escape(p['specs'])}</td></tr>" for p in a["picks"])
    body = f"""<p class="meta">{a['cat']} · Updated {TODAY} · By a civil site engineer (6 years highway, bridge & building sites)</p>
<h1>{html.escape(a['title'])}</h1>
<div class="disclosure"><strong>Affiliate disclosure:</strong> This page may contain affiliate links once our CJ / Awin / Amazon Associates / AvantLink accounts are approved. Until then, links are placeholders and earn nothing. Recommendations are based on manufacturer specs and site experience, not paid placement. See <a href="{BASE}/affiliate-disclosure.html">full disclosure</a>.</div>
<p>{html.escape(a['intro'])}</p>
<h2>Quick comparison</h2><table><tr><th>Pick</th><th>Best for</th><th>Key specs</th></tr>{rows}</table>
<h2>How to choose</h2><ul>{crit}</ul>
<h2>Our picks in detail</h2>{picks}
<h2>Common mistakes</h2><ul>{mist}</ul>
<h2>FAQ</h2>{faq}
<p class="meta">Method: manufacturer datasheets and standards (ANSI/ISEA, OSHA, NIOSH) checked {TODAY}; no hands-on lab testing claimed. Verify specs and prices before buying.</p>"""
    schema = {"@context":"https://schema.org","@type":"Article","headline":a["title"],"dateModified":TODAY,
              "author":{"@type":"Person","name":"SiteToolGuide editor, civil site engineer"}}
    return page(a["title"], a["desc"], a["slug"]+".html", body, schema)

def main():
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT,"style.css"),"w") as f: f.write(CSS)
    cats = []
    for a in ARTICLES:
        if a['cat'] not in cats: cats.append(a['cat'])
    sections = ""
    for c in cats:
        cards = "".join(f"""<div class="card"><p class="meta">{a['cat']}</p><h3><a href="{BASE}/{a['slug']}.html">{html.escape(a['title'])}</a></h3><p>{html.escape(a['desc'])}</p></div>""" for a in ARTICLES if a['cat'] == c)
        sections += f"<h2>{html.escape(c)}</h2>{cards}"
    home = page("Construction Measuring Tools, Safety Gear & Outdoor Workwear Guides",
        "Buyer's guides for laser measures, laser levels, tape measures, construction safety gear and outdoor workwear (waterproof boots, headlamps, rain gear, winter gloves), written from 6 years of site engineering experience.",
        "", f"<h1>Construction measuring tools, safety gear & outdoor workwear, chosen on site — not in a lab</h1><p>{TAG}. Every guide states its method, checks manufacturer specs and standards, and discloses affiliate status. No paid placements, no invented test results. Updated {TODAY}.</p><p>Our outdoor & workwear guides cover the gear site crews actually wear in bad weather: waterproof work boots, headlamps for night work, rain gear and insulated winter gloves — the same categories outdoor and workwear retailers stock, reviewed from a site engineer's perspective.</p>{sections}")
    open(os.path.join(OUT,"index.html"),"w").write(home)
    for a in ARTICLES:
        open(os.path.join(OUT,a["slug"]+".html"),"w").write(article_html(a))
    disc = page("Affiliate Disclosure","How SiteToolGuide earns money and how recommendations are made.","affiliate-disclosure.html",
      """<h1>Affiliate Disclosure</h1><p>SiteToolGuide is a reader-supported buyer's guide. Once approved, we may earn a commission through CJ Affiliate, Awin, AvantLink and the Amazon Associates Program when you buy through links on this site, at no extra cost to you.</p>
<p><strong>Current status (2026-12-18):</strong> affiliate accounts are not yet approved. Links marked as placeholders earn nothing and will be replaced only after approval.</p>
<p>Recommendations are based on manufacturer specifications, published standards (ANSI/ISEA, OSHA, NIOSH) and the editor's construction site experience. We do not accept payment for placement or ranking, and we do not claim hands-on lab testing we have not performed.</p>""")
    open(os.path.join(OUT,"affiliate-disclosure.html"),"w").write(disc)
    priv = page("Privacy Policy","What data SiteToolGuide collects (almost none).","privacy.html",
      """<h1>Privacy Policy</h1><p>This is a static website. We do not run accounts, comments, or contact forms, and we do not sell personal data.</p>
<p>Our hosting provider may log standard server data (IP address, browser type, pages visited) for security and operations. If we add analytics or affiliate links in future, this page will be updated before they go live, and affiliate networks may set cookies to attribute purchases.</p>
<p>Questions: contact the site editor at yundianmiao@outlook.com.</p>""")
    open(os.path.join(OUT,"privacy.html"),"w").write(priv)
    about = page("About","SiteToolGuide Network is operated by Jiangling He, based in Chongqing, China. SaaS tool reviews, comparisons and guides.","about.html",
      """<h1>About SiteToolGuide Network</h1>
<p><strong>SiteToolGuide Network is operated by Jiangling He, based in Chongqing, China.</strong></p>
<p>We publish SaaS tool reviews, comparisons and guides covering AI, productivity, marketing and e-commerce tools, alongside English buyer's guides for construction measuring tools, safety gear and outdoor workwear (waterproof boots, headlamps, rain gear, insulated gloves) written from six years of civil site engineering experience on highway, bridge and building projects (planning, scheduling, site coordination and construction documentation).</p>
<p>The operator also runs Amazon US and Amazon Japan stores and a Xianyu shop in China, so our e-commerce and tool coverage comes from day-to-day selling and site work, not from press releases.</p>
<p>Method: manufacturer datasheets, published standards and vendor documentation checked at publication; clear disclosure of affiliate status; and no invented hands-on test claims.</p>
<p class=\"meta\">Page last updated: 2026-12-18. Content guides are reviewed and date-stamped on each page.</p>\n<h2>Contact</h2>
<p>Operator: Jiangling He, Chongqing, China<br>
Email: <a href="mailto:yundianmiao@outlook.com">yundianmiao@outlook.com</a><br>
LinkedIn: <a href="https://www.linkedin.com/in/jiangling-he-a23117440">linkedin.com/in/jiangling-he-a23117440</a></p>
<h2>Affiliate disclosure</h2>
<p>Some links on this site are affiliate links. If you buy through them, we may earn a commission at no extra cost to you. Recommendations are based on documented specifications, standards and operating experience, not paid placement. See our full <a href="https://kkvlove.github.io/sitetoolguide/affiliate-disclosure.html">affiliate disclosure</a>.</p>""")
    open(os.path.join(OUT,"about.html"),"w").write(about)
    urls = [f"{BASE}/"] + [f"{BASE}/{a['slug']}.html" for a in ARTICLES] + [f"{BASE}/affiliate-disclosure.html",f"{BASE}/privacy.html",f"{BASE}/about.html"]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
         "".join(f"<url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    open(os.path.join(OUT,"sitemap.xml"),"w").write(sm)
    open(os.path.join(OUT,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    print(f"built {len(ARTICLES)} articles, {len(urls)} urls -> {OUT}")

if __name__ == "__main__":
    main()
