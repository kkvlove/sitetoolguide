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
TODAY = "2026-12-24"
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
  ("Grainger safety & tools catalogue", "https://www.grainger.com/search?searchQuery=us+industrial+retailer", "US industrial retailer listings")],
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
  ("Grainger safety catalogue", "https://www.grainger.com/search?searchQuery=nrrrated+plugs+and+muffs", "NRR-rated plugs and muffs"),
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
 dict(slug="best-spirit-levels-construction", cat="Measuring Tools", published="2026-12-24",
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
 dict(slug="best-wall-scanners-stud-finders-construction", cat="Measuring Tools", published="2026-12-24",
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
 dict(slug="best-utility-knives-construction", cat="Site Tools", published="2026-12-24",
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
 dict(slug="best-circular-saws-construction", cat="Site Tools", published="2026-12-24",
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
 dict(slug="best-dust-extractors-vacuums-construction", cat="Site Tools", published="2026-12-24",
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
 dict(slug="best-reciprocating-saws-demolition", cat="Site Tools", published="2026-12-24",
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
 dict(slug="best-insulated-tools-electrical-work", cat="Safety Gear", published="2026-12-24",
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
 dict(slug="best-nail-guns-framing-finishing", cat="Site Tools", published="2026-12-24",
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
 dict(slug="best-rebar-locators-cover-meters", cat="Measuring Tools", published="2026-12-24",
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
    "Measuring Tools": "Laser distance measurers, laser levels, tape measures, angle finders, spirit levels, wall scanners, moisture meters, measuring wheels, thermal cameras, rebar locators and sound level meters — the instruments site engineers use daily, compared on range, accuracy, sealing and daylight visibility from manufacturer datasheets.",
    "Safety Gear": "Eye, hearing, respiratory, hand and knee protection, hard hats, fall arrest harnesses, first aid kits, insulated tools and arc flash clothing compared against ANSI/ISEA, OSHA and EN standards, so the rating on the box matches the hazard on your site.",
    "Outdoor & Workwear": "Waterproof boots, rain gear, headlamps, winter gloves, heated and cooling clothing, work pants, base layers and packs — gear for crews who work outdoors in bad weather, reviewed from a site engineer's perspective with the same standards outdoor retailers use.",
    "Site Tools": "Tool belts, carry systems, tripod work lights, rolling tool storage, utility knives, circular and reciprocating saws, nail guns, dust extractors, jobsite fans and the daily measuring kit — what a site engineer actually carries, and in what order to buy it.",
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
    same_cat = [x for x in ARTICLES if x["cat"] == a["cat"] and x["slug"] != a["slug"]]
    related = []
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
    body = f"""{breadcrumb([("Home", ""), (a["cat"], cat_path), (a["title"], None)])}
<p class="meta">{html.escape(a['cat'])} · Updated {TODAY} · By Adrian He, civil site engineer (6 years highway, bridge &amp; building sites)</p>
<h1>{html.escape(a['title'])}</h1>
<div class="disclosure"><strong>Affiliate disclosure:</strong> Outbound links on this page go to retailer and brand product/category pages so you can check current models and specifications. Our affiliate accounts are not yet approved, so these links currently earn us nothing. Recommendations are based on manufacturer specs, published standards and site experience, not paid placement. See <a href="{BASE}/affiliate-disclosure.html">full disclosure</a> and our <a href="{BASE}/editorial-policy.html">editorial policy</a>.</div>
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
<h1>Affiliate Disclosure</h1><p>SiteToolGuide is a reader-supported buyer's guide. We plan to apply to affiliate networks and programs (for example PartnerStack, AvantLink, CJ Affiliate, Awin and the Amazon Associates Program); we are not currently approved by or earning through any of them. If a program approves us in future, we may earn a commission when you buy through qualifying links on this site, at no extra cost to you, and this page will be updated before such links go live.</p>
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
