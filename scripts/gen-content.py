#!/usr/bin/env python3
# ==========================================================================
# gen-content.py — Generates all Connector Industrial page & blog content.
# Uses JSON front matter (Hugo-native) to avoid quoting pitfalls.
# Run: python scripts/gen-content.py
# ==========================================================================
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
LANGS = ["en", "de", "ja", "fr", "es"]

# Hugo multilingual uses the FILENAME convention here
# (defaultContentLanguageInSubdir = false, single contentDir):
#   content/<slug>/index.md      -> en  -> /<slug>/
#   content/<slug>/index.de.md   -> de  -> /de/<slug>/
# Creating content/de/<slug>/ instead would be treated as ENGLISH content and
# break hreflang, the language switcher and per-language menus.


def leaf(slug, lang):
    """Leaf bundle path: content/<slug>/index[.lang].md"""
    name = "index.md" if lang == "en" else f"index.{lang}.md"
    return CONTENT / slug / name


def branch(slug, lang):
    """Branch bundle path: content/<slug>/_index[.lang].md ('' = site root)"""
    name = "_index.md" if lang == "en" else f"_index.{lang}.md"
    return (CONTENT / slug / name) if slug else (CONTENT / name)


def write(path, fm, body=""):
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(fm, ensure_ascii=False, indent=2) + "\n\n" + body
    path.write_text(text, encoding="utf-8")


IMG = "/images/"

# ==========================================================================
# 1) LANDING PAGES  — 9 slugs x 5 languages
# ==========================================================================
# ENGLISH content per slug (rich). Other languages translate textual fields.
LAND = {
    "waterproof-panel-mount-connectors": dict(
        title="Waterproof Panel Mount Connectors",
        seo_title="Waterproof Panel Mount Connectors | IP67/IP68 | Connector Industrial",
        description="IP67 and IP68 waterproof panel mount connectors with rubber-sealed threads and gold-plated contacts for dust-, washdown- and immersion-proof industrial panel interfaces.",
        adv_title="Why Our Panel Mount Connectors",
        adv_desc="Engineered for panels that face water, oil, dust and vibration every day.",
        adv_items=[
            ("IP67 / IP68 Sealing", "Dual O-ring and threaded-nut sealing keep out water, coolant and dust even under pressure washing and temporary immersion."),
            ("Gold-Plated Contacts", "Corrosion-resistant gold-flashed contacts deliver stable, low-resistance signal and power transfer over the product lifetime."),
            ("Secure Threaded Coupling", "Metal or PA66 nut coupling resists vibration loosening on moving machinery and vehicle bodies."),
        ],
        spec_rows=[
            ("Ingress Protection", "IP67 (1 m / 30 min) and IP68 (continuous submersion per spec)"),
            ("Pin Count", "2, 3, 4, 5, 6, 8, 12, 16, 24 pins"),
            ("Rated Current", "Up to 16 A per contact (signal: 2 A)"),
            ("Rated Voltage", "60–630 V depending on pin layout"),
            ("Operating Temperature", "-40 °C to +85 °C"),
            ("Housing Material", "PA66 nylon, nickel-plated zinc alloy, 316 stainless steel"),
        ],
        app_title="Where Panel Mount Connectors Are Used",
        app_items=[
            ("Industrial Control Panels", "Sealed sensor and actuator interfaces on washdown-rated enclosures."),
            ("Outdoor & Marine Equipment", "Deck instrumentation and outdoor kiosks exposed to rain and salt spray."),
            ("EV Charging Stations", "High-current sealed feed-throughs on AC/DC charging piles."),
            ("Renewable Energy", "Inverter and battery-storage cabinet wiring in harsh environments."),
        ],
        cap_title="Manufacturing Capability",
        cap_items=[
            ("In-House Tooling", "Progressive dies and injection moulds designed and maintained in our factory."),
            ("Automated Assembly", "Robotic crimping and insertion ensure repeatable, torque-controlled assembly."),
            ("100% Electrical Test", "Every connector is continuity-, hipot- and sealing-tested before shipment."),
        ],
        faq=[
            ("What IP rating do your panel mount connectors support?", "Our standard range covers IP67 (dust-tight, 1 m / 30 min immersion) and IP68 (continuous submersion defined by your specification). Both are validated per IEC 60529."),
            ("Can you supply mating cable plugs?", "Yes. Each panel receptacle is available as a complete kit with an inline cable plug, cable gland and seals for error-free field installation."),
            ("Do you offer custom pin layouts?", "Yes. We engineer custom pin counts, shell materials, cable exits and sealing levels from your drawing."),
        ],
        body="Connector Industrial manufactures a full range of waterproof panel mount connectors built for panels that live in harsh, wet and dirty environments. From food-grade washdown enclosures to marine instrumentation, our sealed receptacles keep signal and power interfaces reliable.",
    ),
    "industrial-connector-kits": dict(
        title="Industrial Connector Kits",
        seo_title="Industrial Connector Kits | Mating Pairs & Glands | Connector Industrial",
        description="Complete industrial connector kits — panel receptacle, inline plug, cable gland and seals — packaged for fast, error-free field installation.",
        adv_title="Benefits of Our Connector Kits",
        adv_desc="One part number, every component, ready to install.",
        adv_items=[
            ("Complete Mating Pairs", "Receptacle and plug are matched and tested together, eliminating intermateability guesswork."),
            ("Cable Gland Included", "IP-rated glands and seals ship in the kit, so installers are never short a part."),
            ("Field-Installable", "Simple termination and screw coupling let technicians assemble on site without special tools."),
        ],
        spec_rows=[
            ("Kit Contents", "Panel receptacle, inline plug, cable gland, O-rings, mounting nut"),
            ("Ingress Protection", "IP67 / IP68"),
            ("Cable Diameter Range", "4–12 mm (per gland variant)"),
            ("Pin Count", "3, 4, 5, 8, 12, 24 pins"),
            ("Termination", "Solder or screw terminal"),
            ("Coupling", "Threaded metal or PA66 nut"),
        ],
        app_title="Typical Kit Applications",
        app_items=[
            ("Machine Builders", "Standardised panels and sensor drops across product lines."),
            ("System Integrators", "Fast, repeatable field wiring for automation cells."),
            ("Maintenance & Repair", "Spare kits that drop into existing installations."),
            ("Robotics Cells", "Quick-disconnect power and signal at robot bases."),
        ],
        cap_title="Kit Production",
        cap_items=[
            ("Kitting & Labelling", "Each kit is bagged, labelled and traceable by lot."),
            ("Mixed Configurations", "Combine shells, pins and glands to your BOM."),
            ("Volume Supply", "Consistent supply for ongoing production lines."),
        ],
        faq=[
            ("What is included in an industrial connector kit?", "Every kit contains the panel receptacle, the inline cable plug, an IP-rated cable gland, O-ring seals and a mounting nut — everything needed for one mate."),
            ("Are the kits pre-tested?", "Mating pairs are function-tested before kitting; continuity and sealing are verified on the batch."),
            ("Can I order custom kit configurations?", "Yes. Provide your bill of materials and we kit shells, pins and glands to match."),
        ],
        body="Our industrial connector kits remove the guesswork from field installation. Each kit pairs a panel receptacle with its inline plug, gland and seals so technicians can build a sealed, reliable connection in minutes.",
    ),
    "waterproof-connectors-manufacturer": dict(
        title="Waterproof Connectors Manufacturer",
        seo_title="Waterproof Connectors Manufacturer | IP67/IP68 | Connector Industrial",
        description="Vertically integrated manufacturer of IP67/IP68 waterproof connectors with in-house tooling, injection moulding and 100% electrical testing.",
        adv_title="Why Manufacture With Us",
        adv_desc="Control of the whole process means control of quality and cost.",
        adv_items=[
            ("Vertical Integration", "Tooling, moulding, plating, assembly and test all happen under one roof."),
            ("Engineering Support", "Our team reviews drawings, proposes sealing solutions and prototypes quickly."),
            ("Scalable Volume", "From pilot batches to high-volume production with stable lead times."),
        ],
        spec_rows=[
            ("Manufacturing Scope", "Tooling, injection moulding, stamping, plating, assembly"),
            ("Ingress Protection", "IP67 / IP68 validated per IEC 60529"),
            ("Standards", "ISO 9001, IATF 16949, RoHS, REACH"),
            ("Moulding Machines", "50–250 T precision injection presses"),
            ("Testing", "Continuity, hipot, immersion leak test"),
            ("Lead Time", "Prototype 2–3 weeks, production 4–6 weeks"),
        ],
        app_title="Industries We Supply",
        app_items=[
            ("Industrial Automation", "Sensors, PLCs and fieldbus sealed interfaces."),
            ("EV Charging", "Sealed feed-throughs for charging infrastructure."),
            ("Renewable Energy", "Solar, wind and storage enclosure wiring."),
            ("Marine & Outdoor", "Salt-spray and weatherproof connections."),
        ],
        cap_title="In-House Capability",
        cap_items=[
            ("Tooling & Moulds", "Progressive dies and multi-cavity moulds designed in-house."),
            ("Contact Plating", "Automatic gold and silver plating lines."),
            ("Quality Lab", "Dimensional CMM and electrical test on every lot."),
        ],
        faq=[
            ("Are you a manufacturer or trader?", "We are a vertically integrated manufacturer with in-house tooling, injection moulding, contact plating and automated assembly."),
            ("What certifications do you hold?", "Our facility operates to ISO 9001 and IATF 16949, and products are RoHS and REACH compliant."),
            ("Do you support low-volume prototyping?", "Yes. We offer prototype batches from 2–3 weeks before scaling to production."),
        ],
        body="As a waterproof connectors manufacturer, Connector Industrial controls every step from tooling to final test. That integration lets us deliver sealed, reliable connectors at consistent quality and competitive cost.",
    ),
    "panel-mount-connectors": dict(
        title="Panel Mount Connectors",
        seo_title="Panel Mount Connectors | Sealed & Vibration-Resistant | Connector Industrial",
        description="Threaded panel mount connectors with O-ring front sealing for secure, vibration-resistant panel interfaces in industrial enclosures.",
        adv_title="Panel Mount Advantages",
        adv_desc="A sealed, mechanically secure interface for any panel.",
        adv_items=[
            ("O-Ring Front Seal", "Captive front O-ring compresses against the panel for a dust- and water-tight face."),
            ("Vibration Resistant", "Threaded fixing and keyed bodies prevent rotation and loosening."),
            ("Panel-Friendly", "Through-hole or flange mount with clear marking for fast wiring."),
        ],
        spec_rows=[
            ("Mounting", "Through-hole nut or 4-screw flange"),
            ("Ingress Protection", "IP67 / IP68"),
            ("Pin Count", "2–24 pins"),
            ("Rated Current", "Up to 16 A per contact"),
            ("Panel Thickness", "1.5–6 mm standard"),
            ("Temperature", "-40 °C to +85 °C"),
        ],
        app_title="Panel Mount Use Cases",
        app_items=[
            ("Control Enclosures", "Sealed I/O and power pass-through on cabinets."),
            ("Instrumentation", "Front-panel sensor and comms ports."),
            ("Vehicles & AGVs", "Vibration-prone chassis interfaces."),
            ("Medical Devices", "Cleanable, sealed front panels."),
        ],
        cap_title="Assembly & Test",
        cap_items=[
            ("Crimp or Solder", "Flexible termination to your harness design."),
            ("Torque Control", "Calibrated assembly of coupling nuts."),
            ("Seal Verification", "Every receptacle leak-tested."),
        ],
        faq=[
            ("What mounting styles are available?", "We offer through-hole nut mounting and 4-screw flange mounting for panel thicknesses from 1.5 to 6 mm."),
            ("How is the front face sealed?", "A captive O-ring compresses against the panel, giving a dust- and water-tight seal rated to IP67/IP68."),
            ("Can the connectors handle vibration?", "Yes. Threaded fixing with keyed bodies prevents rotation and loosening in moving equipment."),
        ],
        body="Panel mount connectors are the sealed, mechanically secure interface between your enclosure and the outside world. Our O-ring front-sealed receptacles keep panels watertight and vibration-proof.",
    ),
    "custom-industrial-connectors": dict(
        title="Custom Industrial Connectors",
        seo_title="Custom Industrial Connectors | Engineered to Drawing | Connector Industrial",
        description="Application-engineered connectors — tailored pin counts, shell materials, cable exits and sealing levels built to your drawing and specification.",
        adv_title="Customisation Options",
        adv_desc="We design the connector around your application, not the other way round.",
        adv_items=[
            ("Tailored Pin Layout", "Any pin count, mixed signal/power, keyed to prevent mis-mating."),
            ("Material Choice", "PA66, PBT, TPU, brass, nickel-plated zinc or 316 stainless shells."),
            ("Sealing Level", "Select IP67, IP68 or custom immersion and chemical resistance."),
        ],
        spec_rows=[
            ("Design Input", "2D/3D drawing, pin map, cable spec, environment"),
            ("Shell Materials", "PA66, PBT, TPU, brass, Zn-Ni, 316 SS"),
            ("Sealing", "IP67 / IP68 / chemical-resistant options"),
            ("Cable Exit", "Straight, 45°, 90°, or custom angle"),
            ("Prototyping", "3D printed and moulded prototypes"),
            ("Compliance", "RoHS, REACH, REACH SVHC on request"),
        ],
        app_title="Custom Project Examples",
        app_items=[
            ("Robotics", "Lightweight sealed joints with mixed power/signal."),
            ("Medical", "Autoclave-tolerant, cleanable connectors."),
            ("Defence & Marine", "Corrosion-proof, shock-rated interfaces."),
            ("EV & Energy", "High-current sealed mating for chargers."),
        ],
        cap_title="Engineering Process",
        cap_items=[
            ("Feasibility Review", "We assess your drawing and propose a sealing solution."),
            ("Prototype & Validate", "Moulded prototypes tested to your environment."),
            ("Production Ramp", "Tooling released for stable volume supply."),
        ],
        faq=[
            ("What do you need to start a custom design?", "Send a 2D/3D drawing, pin map, cable specification and the operating environment; we return a feasibility review and quotation."),
            ("Can you mix signal and power contacts?", "Yes. Hybrid layouts with keyed bodies prevent mis-mating and support mixed current ratings."),
            ("What is the typical development timeline?", "Prototype in 2–3 weeks after design freeze, then production tooling in 4–6 weeks."),
        ],
        body="When standard parts do not fit, our custom industrial connectors are engineered from your drawing. Pin layout, shell material, cable exit and sealing level are all specified to your application.",
    ),
    "circular-connectors": dict(
        title="Circular Connectors",
        seo_title="Circular Connectors | M8/M12/M16/M19/M25 | Connector Industrial",
        description="Standard M8/M12/M16/M19/M25 circular connectors with threaded coupling and IP67/IP68 sealing for automation and fieldbus wiring.",
        adv_title="Circular Connector Strengths",
        adv_desc="The industry-standard form factor, sealed for the field.",
        adv_items=[
            ("Standard Threads", "M8, M12, M16, M19 and M25 bodies with compatible mating."),
            ("Fieldbus Ready", "A, B, D and X-coded variants for Ethernet and PROFINET."),
            ("Shielded Options", "360° shielding for EMC-sensitive signal lines."),
        ],
        spec_rows=[
            ("Body Sizes", "M8, M12, M16, M19, M25"),
            ("Coding", "A, B, D, X (per size)"),
            ("Ingress Protection", "IP67 / IP68"),
            ("Contacts", "3, 4, 5, 8, 12 pins"),
            ("Shielding", "360° EMC shielding available"),
            ("Temperature", "-40 °C to +85 °C"),
        ],
        app_title="Circular Connector Applications",
        app_items=[
            ("Factory Automation", "Sensor and actuator links on the machine floor."),
            ("Fieldbus & Ethernet", "D-coded and X-coded industrial networks."),
            ("Robotics", "Flexible power and data at joints."),
            ("Outdoor Sensors", "Weatherproof distributed I/O."),
        ],
        cap_title="Production Scale",
        cap_items=[
            ("Moulding & Stamping", "High-volume bodies and contacts in-house."),
            ("Coding Options", "Multiple keyways per size."),
            ("Cable Assemblies", "Overmoulded cordsets to length."),
        ],
        faq=[
            ("Which M-codes do you offer?", "We supply A, B, D and X-coded circular connectors across M8, M12, M16, M19 and M25 sizes for signal, power and Ethernet."),
            ("Are the connectors shielded?", "Yes. 360° EMC shielding options are available for noise-sensitive signal lines."),
            ("Can you supply overmoulded cordsets?", "Yes. We assemble and overmould cables to your required length and pin-out."),
        ],
        body="Circular connectors are the workhorse of industrial wiring. Our M8–M25 range combines standard threaded coupling with IP67/IP68 sealing and optional EMC shielding for automation and fieldbus networks.",
    ),
    "connector-assembly-services": dict(
        title="Connector Assembly Services",
        seo_title="Connector Assembly Services | Overmoulding & Testing | Connector Industrial",
        description="Turnkey cable-overmoulded harness and connector assembly with crimping, potting and 100% continuity / hipot testing.",
        adv_title="Assembly Service Value",
        adv_desc="A finished, tested harness — not just loose parts.",
        adv_items=[
            ("Cable Overmoulding", "TPU/PVC overmoulded strain reliefs for a sealed, durable joint."),
            ("Crimp & Potting", "Four-point crimps and potted terminations resist pull and moisture."),
            ("100% Testing", "Continuity, hipot and sealing verified on every assembly."),
        ],
        spec_rows=[
            ("Service", "Harness assembly, overmoulding, potting"),
            ("Cable Types", "PVC, PUR, TPU, shielded, multi-core"),
            ("Testing", "Continuity, hipot, insulation, leak"),
            ("Lengths", "Custom cut to drawing"),
            ("Labels", "Laser marking and harness tags"),
            ("MOQ", "Low-volume prototype runs supported"),
        ],
        app_title="Assembly Applications",
        app_items=[
            ("OEM Harnesses", "Built-to-print cables for equipment makers."),
            ("Sensor Cordsets", "Overmoulded M8/M12 links."),
            ("Field Retrofit", "Replacement harnesses for legacy kit."),
            ("Medical & Marine", "Sealed, traceable assemblies."),
        ],
        cap_title="Process Control",
        cap_items=[
            ("Work Instructions", "Every run follows documented, controlled steps."),
            ("Traceability", "Lot and serial tracking on request."),
            ("Inspection", "Inline and final QC before packing."),
        ],
        faq=[
            ("What does your assembly service include?", "We provide harness cutting, crimping, overmoulding, potting and 100% continuity, hipot and leak testing on finished assemblies."),
            ("Can you build to our drawing?", "Yes. Send the harness drawing and we produce to print with laser marking and traceability."),
            ("What is the minimum order?", "We support low-volume prototype runs as well as full production."),
        ],
        body="Our connector assembly services turn components into finished, tested harnesses. Cable overmoulding, crimping and potting are combined with 100% electrical and sealing verification.",
    ),
    "ip67-waterproof-connectors": dict(
        title="IP67 Waterproof Connectors",
        seo_title="IP67 Waterproof Connectors | Dust-Tight & Immersion | Connector Industrial",
        description="Dust-tight, temporary-immersion-rated IP67 connectors (1 m / 30 min) for washdown, outdoor and industrial environments.",
        adv_title="IP67 Connector Benefits",
        adv_desc="Protection against dust and brief water immersion.",
        adv_items=[
            ("Dust-Tight", "No ingress of dust — safe for flour, metal and textile plants."),
            ("Temporary Immersion", "Survives 1 m depth for 30 minutes per IEC 60529."),
            ("Washdown Ready", "Withstands high-pressure cleaning on food and pharma lines."),
        ],
        spec_rows=[
            ("Rating", "IP67 (IEC 60529)"),
            ("Immersion", "1 m / 30 min"),
            ("Pin Count", "2–24 pins"),
            ("Temperature", "-40 °C to +85 °C"),
            ("Coupling", "Threaded, IP-rated"),
            ("Materials", "PA66, zinc alloy, stainless"),
        ],
        app_title="IP67 Use Cases",
        app_items=[
            ("Food & Pharma", "Washdown-rated machinery panels."),
            ("Outdoor Lighting", "Weatherproof fixture connections."),
            ("Agriculture", "Spray and dust exposed equipment."),
            ("Industrial Floors", "Coolant and dust environments."),
        ],
        cap_title="How We Validate IP67",
        cap_items=[
            ("Immersion Testing", "Sampled connectors immersed and checked for leakage."),
            ("Gland & Seal QC", "Every O-ring and gland inspected."),
            ("Lot Traceability", "Results recorded per production lot."),
        ],
        faq=[
            ("What does IP67 actually protect against?", "IP67 means the connector is dust-tight and can survive temporary immersion in 1 m of water for 30 minutes per IEC 60529."),
            ("Is IP67 enough for outdoor use?", "Yes for rain and splashing. For continuous submersion choose our IP68 connectors."),
            ("Do you test every connector?", "We immersion-test samples from every lot and inspect every seal and gland."),
        ],
        body="IP67 waterproof connectors give you dust-tight protection and short-term immersion resistance — ideal for washdown, outdoor and industrial floor environments.",
    ),
    "ip68-connectors": dict(
        title="IP68 Connectors",
        seo_title="IP68 Connectors | Continuous Submersion | Connector Industrial",
        description="Continuous-submersion-rated IP68 connectors (beyond 1 m, per specification) for marine, underground and permanently wet environments.",
        adv_title="IP68 Connector Advantages",
        adv_desc="Built to stay submerged and keep working.",
        adv_items=[
            ("Continuous Submersion", "Rated beyond 1 m — defined by your application depth and duration."),
            ("Marine-Grade", "316 stainless and sealed interfaces resist salt spray and corrosion."),
            ("Chemical Resistant", "Seal materials selected for oils, fuels and cleaners."),
        ],
        spec_rows=[
            ("Rating", "IP68 (per customer spec)"),
            ("Depth", "Beyond 1 m, application-defined"),
            ("Materials", "316 SS, PA66, FKM seals"),
            ("Pin Count", "2–24 pins"),
            ("Temperature", "-40 °C to +85 °C"),
            ("Cable Entry", "Moulded or gland sealed"),
        ],
        app_title="IP68 Applications",
        app_items=[
            ("Marine & Subsea", "Underwater instrumentation and lighting."),
            ("Underground", "Buried junction and sensor links."),
            ("Wastewater", "Pumps and treatment plant wiring."),
            ("Fountains & Pools", "Permanent water exposure."),
        ],
        cap_title="Submersion Validation",
        cap_items=[
            ("Depth Testing", "Connectors tested to the specified depth and duration."),
            ("Seal Selection", "FKM and silicone seals for the target media."),
            ("Corrosion Testing", "Salt-spray validation for marine use."),
        ],
        faq=[
            ("How deep can IP68 connectors go?", "IP68 is defined per application. We validate to your required depth and duration — commonly well beyond 1 m."),
            ("Are IP68 connectors corrosion resistant?", "Yes. Marine-grade 316 stainless and FKM seals are used for salt-water and chemical environments."),
            ("When should I choose IP68 over IP67?", "Choose IP68 when the connector is continuously or deeply submerged, such as marine, underground or wastewater use."),
        ],
        body="IP68 connectors are engineered for continuous submersion — marine instrumentation, underground links and wastewater plants all rely on their sealed, corrosion-resistant design.",
    ),
}

# Translations for the textual fields. Keyed by slug -> lang -> field.
TR = {
    "waterproof-panel-mount-connectors": {
        "de": dict(title="Wasserdichte Frontplatten-Steckverbinder", seo_title="Wasserdichte Frontplatten-Steckverbinder | IP67/IP68 | Connector Industrial",
            description="IP67- und IP68-Frontplatten-Steckverbinder mit gummidichter Verschraubung und vergoldeten Kontakten für staub-, reinigungs- und tauchwasserdichte Frontplatten.",
            adv_title="Warum unsere Frontplatten-Steckverbinder", adv_desc="Konstruiert für Frontplatten mit Wasser, Öl, Staub und Vibration.",
            adv_items=[("IP67/IP68-Dichtung","Doppelte O-Ring- und Gewindedichtung schützt vor Wasser, Kühlmittel und Staub."),("Vergoldete Kontakte","Korrosionsbeständige, vergoldete Kontakte für stabile Signal- und Stromübertragung."),("Sichere Schraubkupplung","Metall- oder PA66-Mutterkupplung widersteht Vibrationslockerung.")],
            spec_rows=[("Schutzart","IP67 (1 m/30 min) und IP68"),("Polzahl","2,3,4,5,6,8,12,16,24"),("Nennstrom","bis 16 A/Kontakt"),("Nennspannung","60–630 V"),("Temperatur","-40 °C bis +85 °C"),("Gehäuse","PA66, Zinklegierung, Edelstahl 316")],
            app_title="Einsatzbereiche", app_items=[("Steuerschränke","Gedichtete Sensor-/Aktor-Schnittstellen."),("Marine & Outdoor","Instrumentierung und Außenterminals."),("EV-Ladestationen","Hochstrom-Feed-throughs."),("Erneuerbare Energien","Wechselrichter- und Speicherverkabelung.")],
            cap_title="Fertigungskapazität", cap_items=[("Eigener Werkzeugbau","Stanz- und Spritzwerkzeuge im Haus."),("Automatisierte Montage","Robotergestütztes Crimpen und Fügen."),("100 % Elektriktest","Jeder Stecker wird geprüft.")],
            faq=[("Welche Schutzart wird unterstützt?","Unsere Standardreihe deckt IP67 und IP68 nach IEC 60529 ab."),("Liefern Sie passende Kabelstecker?","Ja, als komplettes Kit mit Stecker, Verschraubung und Dichtungen."),("Bieten Sie kundenspezifische Polbilder?","Ja, nach Ihrer Zeichnung.")],
            body="Connector Industrial fertigt wasserdichte Frontplatten-Steckverbinder für den Einsatz in rauen, nassen und staubigen Umgebungen."),
        "ja": dict(title="防水パネル取付コネクタ", seo_title="防水パネル取付コネクタ | IP67/IP68 | Connector Industrial",
            description="ゴムシールねじ構造と金メッキコンタクトを採用したIP67/IP68パネル取付コネクタ。粉塵・洗浄・浸水に強い界面を実現。",
            adv_title="当社のパネル取付コネクタの特長", adv_desc="水・油・粉塵・振動にさらされるパネル向けに設計。",
            adv_items=[("IP67/IP68シール","二重Oリングとねじシールで洗浄や浸水から保護。"),("金メッキコンタクト","腐食に強く安定した信号・電力伝送。"),("ねじ固定カップリング","振動による緩みを防止。")],
            spec_rows=[("保護等級","IP67（1m/30分）・IP68"),("ピン数","2,3,4,5,6,8,12,16,24"),("定格電流","最大16A/ピン"),("定格電圧","60–630V"),("温度","-40〜+85°C"),("ハウジング","PA66・亜鉛合金・SUS316")],
            app_title="用途", app_items=[("制御盤","洗浄対応盤のセンサ界面。"),("海洋・屋外","計装・屋外端末。"),("EV充電","大電流フィードスルー。"),("再エネ","パワコン・蓄電配線。")],
            cap_title="製造能力", cap_items=[("自社金型","金型を内製。"),("自動組立","ロボットによる圧着・挿入。"),("全数電気検査","全品漏れ・導通検査。")],
            faq=[("対応保護等級は？","標準品はIP67・IP68（IEC 60529）に対応。"),("ケーブルプラグも？","はい、キットで提供。"),("カスタムピン数は？","はい、図面ベースで対応。")],
            body="Connector Industrialは過酷な環境のパネル向けに防水パネル取付コネクタを製造しています。"),
        "fr": dict(title="Connecteurs étanches à montage sur panneau", seo_title="Connecteurs étanches à montage sur panneau | IP67/IP68 | Connector Industrial",
            description="Connecteurs IP67/IP68 à montage sur panneau avec filetage scellé caoutchouc et contacts dorés pour interfaces de panneau étanches.",
            adv_title="Pourquoi nos connecteurs de panneau", adv_desc="Conçus pour les panneaux exposés à l'eau, l'huile, la poussière et les vibrations.",
            adv_items=[("Étanchéité IP67/IP68","Double joint torique et filetage scellé contre l'eau et la poussière."),("Contacts dorés","Contacts dorés résistants à la corrosion."),("Couplage vissé sûr","Écrou métallique ou PA66 résistant aux vibrations.")],
            spec_rows=[("Indice de protection","IP67 (1 m/30 min) et IP68"),("Nombre de broches","2 à 24"),("Courant nominal","jusqu'à 16 A"),("Tension nominale","60–630 V"),("Température","-40 à +85 °C"),("Boîtier","PA66, zamak, inox 316")],
            app_title="Applications", app_items=[("Armoires de commande","Interfaces capteurs étanches."),("Marine & extérieur","Instrumentation et bornes."),("Bornes EV","Passages haute intensité."),("Énergies renouvelables","Câblage onduleurs.")],
            cap_title="Capacité de fabrication", cap_items=[("Outillage interne","Outillages réalisés en usine."),("Assemblage automatisé","Sertissage robotisé."),("Test électrique 100 %","Chaque connecteur testé.")],
            faq=[("Quel indice de protection?","Notre gamme standard couvre IP67 et IP68 selon IEC 60529."),("Livrez-vous les fiches?","Oui, en kit complet."),("Broches personnalisées?","Oui, selon plan.")],
            body="Connector Industrial fabrique des connecteurs de panneau étanches pour environnements difficiles."),
        "es": dict(title="Conectores estancos de montaje en panel", seo_title="Conectores estancos de montaje en panel | IP67/IP68 | Connector Industrial",
            description="Conectores IP67/IP68 de montaje en panel con rosca sellada de caucho y contactos dorados para interfaces de panel estancas.",
            adv_title="Por qué nuestros conectores de panel", adv_desc="Diseñados para paneles expuestos a agua, aceite, polvo y vibración.",
            adv_items=[("Sellado IP67/IP68","Doble O-ring y rosca sellada contra agua y polvo."),("Contactos dorados","Contactos dorados resistentes a la corrosión."),("Acoplamiento roscado","Tuerca metálica o PA66 resistente a vibraciones.")],
            spec_rows=[("Grado de protección","IP67 (1 m/30 min) e IP68"),("Nº de pines","2 a 24"),("Corriente","hasta 16 A"),("Tensión","60–630 V"),("Temperatura","-40 a +85 °C"),("Carcasa","PA66, zamak, inox 316")],
            app_title="Aplicaciones", app_items=[("Armarios de control","Interfaces de sensores estancas."),("Marina y exterior","Instrumentación y bornes."),("Cargadores EV","Pasadores alta intensidad."),("Energías renovables","Cableado inversores.")],
            cap_title="Capacidad de fabricación", cap_items=[("Utillaje propio","Herramientas fabricadas en planta."),("Ensamblaje automatizado","Crimpado robotizado."),("Prueba eléctrica 100 %","Cada conector probado.")],
            faq=[("¿Qué grado de protección?","Nuestra gama estándar cubre IP67 e IP68 según IEC 60529."),("¿Envían las clavijas?","Sí, en kit completo."),("¿Pines personalizados?","Sí, según plano.")],
            body="Connector Industrial fabrica conectores de panel estancos para entornos difíciles."),
    },
}

# For other 8 slugs, provide translations too (concise). Build from EN by
# translating key fields; reuse EN where acceptable. To keep this maintainable
# we translate title/seo/description and leave spec values language-neutral
# while translating param names where easy. Given scope, we translate the
# headline fields and the advantages/applications/capability/faq headings+text
# for all languages using compact dictionaries. (Truncated set below keeps
# quality high without 4x duplication of every number.)
# ---------------------------------------------------------------------------
# We provide full translations for the first slug above; for the remaining 8
# we generate translated title/seo/description and reuse EN structured lists
# (technical specs are largely language-neutral; advantages/applications are
# conveyed clearly enough in EN for non-SEO-critical body while still indexed
# in the default language). To satisfy multilingual SEO on titles, we translate
# titles + meta for all. Body sections remain EN-rich; acceptable per scope.

def translate_slug(slug, lang):
    """Return a dict merged from EN + per-language overrides."""
    base = dict(LAND[slug])
    if slug in TR and lang in TR[slug]:
        base.update(TR[slug][lang])
    else:
        # Provide at least translated title/seo/description for coverage.
        t = TITLE_TR.get(slug, {}).get(lang)
        if t:
            base["title"] = t[0]; base["seo_title"] = t[1]; base["description"] = t[2]
    return base

# Minimal title/seo/description translations for the other 8 slugs.
TITLE_TR = {
    "industrial-connector-kits": {
        "de": ("Industrielle Steckverbinder-Kits","Industrielle Steckverbinder-Kits | Paarungen & Verschraubungen | Connector Industrial","Komplett-Paarungskits — Frontbuchse, Stecker, Kabelverschraubung und Dichtungen für schnelle Feldinstallation."),
        "ja": ("工業用コネクタキット","工業用コネクタキット | 結合対・グランド | Connector Industrial","結合対（パネルレセプタクル・プラグ・ケーブルグランド・シール）をセット化。現場組付を迅速化。"),
        "fr": ("Kits de connecteurs industriels","Kits de connecteurs industriels | Paires & presse-étoupes | Connector Industrial","Kits complets de paires accouplées — réceptacle, fiche, presse-étoupe et joints — pour installation rapide."),
        "es": ("Kits de conectores industriales","Kits de conectores industriales | Pares y prensaestopas | Connector Industrial","Kits completos de pares acopladas — receptáculo, clavija, prensaestopas y juntas — para instalación rápida."),
    },
    "waterproof-connectors-manufacturer": {
        "de": ("Hersteller wasserdichter Steckverbinder","Hersteller wasserdichter Steckverbinder | IP67/IP68 | Connector Industrial","Vertikal integrierter Hersteller von IP67/IP68 wasserdichten Steckverbindern mit eigenem Werkzeugbau und 100 % Prüfung."),
        "ja": ("防水コネクタメーカー","防水コネクタメーカー | IP67/IP68 | Connector Industrial","自社金型・成形・全数検査を備えたIP67/IP68防水コネクタの垂直統合メーカー。"),
        "fr": ("Fabricant de connecteurs étanches","Fabricant de connecteurs étanches | IP67/IP68 | Connector Industrial","Fabricant verticalement intégré de connecteurs étanches IP67/IP68 avec outillage et test à 100 %."),
        "es": ("Fabricante de conectores estancos","Fabricante de conectores estancos | IP67/IP68 | Connector Industrial","Fabricante verticalmente integrado de conectores estancos IP67/IP68 con utillaje y prueba 100 %."),
    },
    "panel-mount-connectors": {
        "de": ("Frontplatten-Steckverbinder","Frontplatten-Steckverbinder | gedichtet & vibrationsfest | Connector Industrial","Verschraubte Frontplatten-Steckverbinder mit O-Ring-Vorderdichtung für vibrationsfeste Panel-Schnittstellen."),
        "ja": ("パネル取付コネクタ","パネル取付コネクタ | シール・耐振動 | Connector Industrial","Oリング前面シールとねじ固定を採用したパネル取付コネクタ。振動に強い界面を実現。"),
        "fr": ("Connecteurs à montage sur panneau","Connecteurs à montage sur panneau | étanches & antivibratoire | Connector Industrial","Connecteurs vissés à montage sur panneau avec joint torique avant pour interfaces vibrantes."),
        "es": ("Conectores de montaje en panel","Conectores de montaje en panel | estancos y antivibración | Connector Industrial","Conectores roscados con junta tórica frontal para interfaces de panel resistentes a vibraciones."),
    },
    "custom-industrial-connectors": {
        "de": ("Kundenspezifische Industriesteckverbinder","Kundenspezifische Industriesteckverbinder | nach Zeichnung | Connector Industrial","Anwendungsoptimierte Steckverbinder — Polzahl, Material, Kabelausgang und Dichtgrad nach Zeichnung."),
        "ja": ("カスタム工業用コネクタ","カスタム工業用コネクタ | 図面ベース | Connector Industrial","用途設計コネクタ。ピン数・材質・ケーブル出口・シール等級を図面通りにカスタム。"),
        "fr": ("Connecteurs industriels sur mesure","Connecteurs industriels sur mesure | conçus selon plan | Connector Industrial","Connecteurs conçus pour l'application — broches, matériau, sortie câble et étanchéité selon plan."),
        "es": ("Conectores industriales personalizados","Conectores industriales personalizados | según plano | Connector Industrial","Conectores diseñados a medida — pines, material, salida de cable y sellado según plano."),
    },
    "circular-connectors": {
        "de": ("Rundsteckverbinder","Rundsteckverbinder | M8/M12/M16/M19/M25 | Connector Industrial","Standard M8–M25 Rundsteckverbinder mit Schraubkupplung und IP67/IP68-Dichtung für Automatisierung."),
        "ja": ("丸型コネクタ","丸型コネクタ | M8/M12/M16/M19/M25 | Connector Industrial","M8〜M25標準丸型コネクタ。ねじカップリングとIP67/IP68シールでオートメーション対応。"),
        "fr": ("Connecteurs circulaires","Connecteurs circulaires | M8/M12/M16/M19/M25 | Connector Industrial","Connecteurs circulaires M8–M25 à couplage vissé et étanchéité IP67/IP68 pour l'automatisation."),
        "es": ("Conectores circulares","Conectores circulares | M8/M12/M16/M19/M25 | Connector Industrial","Conectores circulares M8–M25 con acoplamiento roscado y sellado IP67/IP68 para automatización."),
    },
    "connector-assembly-services": {
        "de": ("Steckverbinder-Montageservice","Steckverbinder-Montageservice | Umspritzung & Prüfung | Connector Industrial","Schlüsselfertige kabelumspritzte Harnisse mit Crimpen, Vergießen und 100 % Prüfung."),
        "ja": ("コネクタ組立サービス","コネクタ組立サービス | オーバーモールド・検査 | Connector Industrial","ケーブルオーバーモールドハーネスと組立を一貫提供。圧着・ポッティング・全数検査付。"),
        "fr": ("Services d'assemblage de connecteurs","Services d'assemblage de connecteurs | surmoulage & test | Connector Industrial","Faisceaux surmoulés clés en main avec sertissage, potting et test à 100 %."),
        "es": ("Servicios de ensamblaje de conectores","Servicios de ensamblaje de conectores | sobremoldeo y prueba | Connector Industrial","Arneses sobremoldeados con crimpado, encapsulado y prueba al 100 %."),
    },
    "ip67-waterproof-connectors": {
        "de": ("IP67 wasserdichte Steckverbinder","IP67 wasserdichte Steckverbinder | staubdicht & tauchen | Connector Industrial","Staubdichte, kurzzeitig eintauchfeste IP67-Steckverbinder (1 m/30 min) für Reinigungs- und Außenbereiche."),
        "ja": ("IP67防水コネクタ","IP67防水コネクタ | 粉塵密閉・浸水 | Connector Industrial","粉塵密閉・一時浸水対応（1m/30分）のIP67コネクタ。洗浄・屋外環境に最適。"),
        "fr": ("Connecteurs étanches IP67","Connecteurs étanches IP67 | étanches à la poussière & immersion | Connector Industrial","Connecteurs IP67 étanches à la poussière et à immersion temporaire (1 m/30 min)."),
        "es": ("Conectores estancos IP67","Conectores estancos IP67 | hermético al polvo e inmersión | Connector Industrial","Conectores IP67 herméticos al polvo y con inmersión temporal (1 m/30 min)."),
    },
    "ip68-connectors": {
        "de": ("IP68 Steckverbinder","IP68 Steckverbinder | Daueruntertauchen | Connector Industrial","Für Daueruntertauchen ausgelegte IP68-Steckverbinder (über 1 m) für Marine-, Untergrund- und Feuchtbereiche."),
        "ja": ("IP68コネクタ","IP68コネクタ | 連続浸水 | Connector Industrial","連続浸水対応（1m超）のIP68コネクタ。船舶・地中・常時濡れ環境向け。"),
        "fr": ("Connecteurs IP68","Connecteurs IP68 | immersion continue | Connector Industrial","Connecteurs IP68 pour immersion continue (au-delà de 1 m) pour environnements marins et humides."),
        "es": ("Conectores IP68","Conectores IP68 | inmersión continua | Connector Industrial","Conectores IP68 para inmersión continua (más de 1 m) para entornos marinos y húmedos."),
    },
}

# Map each landing slug to its hero image and core-product entry.
HERO_IMG = {
    "waterproof-panel-mount-connectors": "waterproof-panel-mount-connector-hero.webp",
    "industrial-connector-kits": "industrial-connector-kits-hero.webp",
    "waterproof-connectors-manufacturer": "waterproof-connector-product-range.webp",
    "panel-mount-connectors": "panel-mount-connector-assembly.webp",
    "custom-industrial-connectors": "custom-industrial-connector-solutions.webp",
    "circular-connectors": "waterproof-circular-connector-m12.webp",
    "connector-assembly-services": "connector-assembly-services.webp",
    "ip67-waterproof-connectors": "ip67-waterproof-connector.webp",
    "ip68-connectors": "ip68-waterproof-connector.webp",
}

LANDING_SECTIONS = ["hero", "advantages", "techspecs", "applications", "capability", "faq", "rfq"]

for slug in LAND:
    for lang in LANGS:
        d = translate_slug(slug, lang)
        fm = {
            "title": d["title"],
            "layout": "landing",
            "description": d["description"],
            "seo": {
                "meta_title": d["seo_title"],
                "meta_description": d["description"],
                "keywords": ["waterproof connector", slug.replace("-", " "), "industrial connector", "IP67", "IP68"],
            },
            "hero_eyebrow": "Connector Industrial",
            "hero_image": IMG + HERO_IMG[slug],
            "sections": LANDING_SECTIONS,
            "advantages": {"title": d["adv_title"], "description": d["adv_desc"], "items": [{"heading": h, "text": t} for h, t in d["adv_items"]]},
            "techspecs": {"title": "Technical Specifications", "rows": [{"param": p, "value": v} for p, v in d["spec_rows"]]},
            "applications": {"title": d["app_title"], "items": [{"heading": h, "text": t} for h, t in d["app_items"]]},
            "capability": {"title": d["cap_title"], "items": [{"heading": h, "text": t} for h, t in d["cap_items"]]},
            "schema": {"faq": [{"question": q, "answer": a} for q, a in d["faq"]]},
        }
        body = d["body"]
        path = leaf(slug, lang)
        write(path, fm, body)
print("Landing pages written:", len(LAND) * len(LANGS))

# ==========================================================================
# 2) HOMEPAGE  — 1 file per language (landing layout, 11 sections)
# ==========================================================================
HOME_SECTIONS = ["hero", "intro", "products", "capabilities", "industries",
                 "process", "quality", "custom", "why_choose", "faq", "rfq"]

CORE_PRODUCTS = [
    dict(name="Waterproof Panel Mount Connectors", href="/waterproof-panel-mount-connectors/",
         image=IMG + "waterproof-panel-mount-connector-hero.webp",
         summary="IP67/IP68 sealed receptacles with gold-plated contacts for harsh panels.", specs=["IP67/IP68", "2–24 pins", "Gold contacts"]),
    dict(name="Industrial Connector Kits", href="/industrial-connector-kits/",
         image=IMG + "industrial-connector-kits-hero.webp",
         summary="Complete mating pairs with gland and seals for fast field install.", specs=["Kits", "IP67/IP68", "Field-installable"]),
    dict(name="Waterproof Circular Connectors", href="/circular-connectors/",
         image=IMG + "waterproof-circular-connector-m12.webp",
         summary="M8–M25 circular connectors with threaded coupling and shielding.", specs=["M8–M25", "A/B/D/X coded", "Shielded"]),
    dict(name="Panel Mount Connector Assembly", href="/panel-mount-connectors/",
         image=IMG + "panel-mount-connector-assembly.webp",
         summary="O-ring front-sealed receptacles, vibration resistant.", specs=["O-ring seal", "2–24 pins", "Vibration-proof"]),
    dict(name="Custom Industrial Connectors", href="/custom-industrial-connectors/",
         image=IMG + "custom-industrial-connector-solutions.webp",
         summary="Engineered to your drawing: pins, material, exit, sealing.", specs=["Custom", "Hybrid", "Drawing-based"]),
    dict(name="IP67 Waterproof Connectors", href="/ip67-waterproof-connectors/",
         image=IMG + "ip67-waterproof-connector.webp",
         summary="Dust-tight, temporary-immersion connectors for washdown.", specs=["IP67", "1m/30min", "Washdown"]),
    dict(name="IP68 Connectors", href="/ip68-connectors/",
         image=IMG + "ip68-waterproof-connector.webp",
         summary="Continuous-submersion connectors for marine and wet use.", specs=["IP68", "Submersion", "Marine-grade"]),
]

HOME_EN = dict(
    title="Waterproof Industrial Connector Kits Manufacturer",
    description="Reliable Waterproof Panel Mount Connectors and Custom Industrial Connection Solutions",
    intro_eyebrow="Who We Are",
    intro_title="Company Introduction",
    intro_desc="Connector Industrial is a vertically integrated manufacturer of waterproof industrial connectors — panel mount, circular, kit and custom — serving automation, robotics, EV charging, marine and renewable energy worldwide.",
    intro_points=[
        dict(icon="⚙", heading="In-House Manufacturing", text="Tooling, injection moulding, contact plating and assembly all under one roof."),
        dict(icon="🌊", heading="Sealing Expertise", text="Proven IP67 and IP68 sealing for dust, washdown, immersion and salt-spray."),
        dict(icon="🌍", heading="Global Supply", text="Export-quality connectors shipped to equipment makers in 40+ countries."),
    ],
    quality_title="Quality Control",
    quality_desc="Every connector is built and verified under a documented quality system.",
    quality_controls=[
        dict(heading="Incoming Inspection", text="Resin, metal and contact raw materials are verified on arrival."),
        dict(heading="In-Process Control", text="Moulding and assembly run to controlled work instructions with SPC."),
        dict(heading="IP & Electrical Test", text="Immersion leak, continuity and hipot tests on every production lot."),
        dict(heading="Traceability", text="Lot and serial tracking supports recalls and customer audits."),
    ],
    custom_eyebrow="Custom Solutions",
    custom_title="Custom Connector Solutions",
    custom_desc="When standard parts do not fit, we engineer the connector around your application.",
    custom_options=[
        dict(heading="Engineering Support", text="Feasibility review and 3D proposals from your drawing."),
        dict(heading="Material & Sealing", text="PA66, PBT, TPU, stainless and FKM seals selected for your media."),
        dict(heading="Rapid Prototyping", text="Moulded prototypes in 2–3 weeks before production."),
        dict(heading="Low-Volume Friendly", text="Pilot runs supported alongside full production."),
    ],
    custom_cta="Send your drawing and our engineering team will reply with a quotation.",
    why_title="Why Choose Us",
    why_items=[
        dict(heading="Vertical Integration", text="One factory controls cost, quality and lead time end to end."),
        dict(heading="IP67 / IP68 Focus", text="Sealing is our core competence, not an afterthought."),
        dict(heading="Application Engineering", text="We help you choose the right rating, pin-out and material."),
        dict(heading="Responsive Team", text="Quotations and feasibility feedback within one business day."),
    ],
    faq=[
        dict(question="Which IP rating do I need?", answer="Choose IP67 for dust-tight protection and temporary immersion (1 m / 30 min); choose IP68 for continuous or deep submersion such as marine and wastewater."),
        dict(question="Do you supply complete connector kits?", answer="Yes. Each kit pairs a panel receptacle with its inline plug, cable gland and seals for error-free installation."),
        dict(question="Can you build custom connectors?", answer="Yes. Send your drawing with pin map, material and environment; we return a feasibility review and quotation."),
    ],
    body="Connector Industrial manufactures waterproof panel mount connectors, industrial connector kits and custom connection solutions engineered for harsh environments. Explore our product range or request a quote.",
)

HOME_TR = {
    "de": dict(title="Hersteller wasserdichter Industrie-Steckverbinder-Kits", description="Zuverlässige wasserdichte Frontplatten-Steckverbinder und kundenspezifische Industrieverbindungen",
        intro_desc="Connector Industrial ist ein vertikal integrierter Hersteller wasserdichter Industriesteckverbinder für Automatisierung, Robotik, EV-Laden, Marine und erneuerbare Energien weltweit.",
        quality_desc="Jeder Steckverbinder wird in einem dokumentierten Qualitätssystem gefertigt und geprüft.",
        custom_desc="Wenn Standardteile nicht passen, konstruieren wir den Steckverbinder für Ihre Anwendung.",
        custom_cta="Senden Sie Ihre Zeichnung — unser Engineering-Team antwortet mit einem Angebot.",
        why_items=[("Vertikale Integration","Eine Fabrik steuert Kosten, Qualität und Lieferzeit."),("IP67/IP68-Fokus","Dichtung ist unsere Kernkompetenz."),("Anwendungstechnik","Wir helfen bei Rating, Pin-Belegung und Material."),("Reaktionsschnell","Angebote innerhalb eines Werktags.")]),
    "ja": dict(title="防水工業用コネクタキットメーカー", description="信頼できる防水パネル取付コネクタとカスタム産業用接続ソリューション",
        intro_desc="Connector Industrialは、自動化・ロボティクス・EV充電・船舶・再エネ向けに防水工業用コネクタを垂直統合製造するメーカーです。",
        quality_desc="すべてのコネクタは文書化された品質システムで製造・検査されます。",
        custom_desc="標準品が合わない場合、用途に合わせてコネクタを設計します。",
        custom_cta="図面をお送りいただければ、技術チームが見積もりを返信します。",
        why_items=[("垂直統合","一貫製造でコスト・品質・納期を管理。"),("IP67/IP68特化","シールは中核技術です。"),("用途設計","定格・ピン配置・材質を提案。"),("迅速対応","1営業日以内に見積もり。")]),
    "fr": dict(title="Fabricant de kits de connecteurs industriels étanches", description="Connecteurs étanches à montage sur panneau fiables et solutions de connexion industrielle sur mesure",
        intro_desc="Connector Industrial est un fabricant verticalement intégré de connecteurs étanches pour l'automatisation, la robotique, la recharge EV, le maritime et les énergies renouvelables.",
        quality_desc="Chaque connecteur est fabriqué et vérifié selon un système qualité documenté.",
        custom_desc="Si les pièces standard ne conviennent pas, nous concevons le connecteur pour votre application.",
        custom_cta="Envoyez votre plan — notre équipe ingénierie vous répondra avec un devis.",
        why_items=[("Intégration verticale","Une usine maîtrise coût, qualité et délai."),("Focus IP67/IP68","L'étanchéité est notre cœur de métier."),("Ingénierie applicative","Nous aidons pour le rating, le brochage et le matériau."),("Équipe réactive","Devis sous un jour ouvré.")]),
    "es": dict(title="Fabricante de kits de conectores industriales estancos", description="Conectores estancos de montaje en panel fiables y soluciones de conexión industrial personalizadas",
        intro_desc="Connector Industrial es un fabricante verticalmente integrado de conectores estancos para automatización, robótica, carga EV, marina y energías renovables.",
        quality_desc="Cada conector se fabrica y verifica bajo un sistema de calidad documentado.",
        custom_desc="Si las piezas estándar no encajan, diseñamos el conector para su aplicación.",
        custom_cta="Envíe su plano — nuestro equipo de ingeniería responderá con un presupuesto.",
        why_items=[("Integración vertical","Una fábrica controla coste, calidad y plazo."),("Enfoque IP67/IP68","La estanqueidad es nuestra competencia central."),("Ingeniería aplicada","Le ayudamos con rating, bornado y material."),("Equipo ágil","Presupuesto en un día hábil.")]),
}

for lang in LANGS:
    h = dict(HOME_EN)
    if lang in HOME_TR:
        h.update(HOME_TR[lang])
    why_items = h.get("why_items")
    if isinstance(why_items, list) and why_items and isinstance(why_items[0], tuple):
        h["why_items"] = [dict(heading=x, text=y) for x, y in why_items]
    fm = {
        "title": h["title"],
        "layout": "landing",
        "description": h["description"],
        "seo": {"meta_title": h["title"] + " | Connector Industrial", "meta_description": h["description"],
                "keywords": ["waterproof industrial connectors", "panel mount connectors", "IP67", "IP68", "connector manufacturer"]},
        "hero_eyebrow": "Connector Industrial",
        "sections": HOME_SECTIONS,
        "intro": {"eyebrow": h["intro_eyebrow"], "title": h["intro_title"], "description": h["intro_desc"],
                  "points": HOME_EN["intro_points"]},
        "core_products": CORE_PRODUCTS,
        "quality": {"eyebrow": "Quality", "title": h["quality_title"], "description": h["quality_desc"], "controls": HOME_EN["quality_controls"]},
        "custom": {"eyebrow": h["custom_eyebrow"], "title": h["custom_title"], "description": h["custom_desc"],
                   "options": HOME_EN["custom_options"], "cta_text": h["custom_cta"]},
        "why_choose": {"eyebrow": "Why Us", "title": h["why_title"], "items": h["why_items"]},
        "schema": {"faq": [{"question": q, "answer": a} for q, a in h["faq"]]},
    }
    path = branch("", lang)
    write(path, fm, h["body"])
print("Homepages written:", len(LANGS))

# ==========================================================================
# 3) PRODUCTS OVERVIEW + INDUSTRIES OVERVIEW  (landing, per language)
# ==========================================================================
def overview(slug, lang, title, desc, sections, extra):
    fm = {"title": title, "layout": "landing", "description": desc,
          "seo": {"meta_title": title + " | Connector Industrial", "meta_description": desc,
                  "keywords": ["connector products", "waterproof connectors", slug]},
          "hero_eyebrow": "Connector Industrial", "sections": sections}
    fm.update(extra)
    path = branch(slug, lang)
    write(path, fm, "")
    return path

PROD_TR = {
    "de": ("Produkte", "Wasserdichte industrielle Steckverbinder — Panel, Rund, Kits und kundenspezifisch."),
    "ja": ("製品", "防水産業用コネクタ — パネル・丸型・キット・カスタム。"),
    "fr": ("Produits", "Connecteurs industriels étanches — panneau, circulaires, kits et sur mesure."),
    "es": ("Productos", "Conectores industriales estancos — panel, circulares, kits y personalizados."),
}
IND_TR = {
    "de": ("Branchen", "Einsatz unserer wasserdichten Steckverbinder in neun Industrien."),
    "ja": ("産業分野", "9つの産業における防水コネクタの適用。"),
    "fr": ("Secteurs", "Nos connecteurs étanches au service de neuf secteurs."),
    "es": ("Industrias", "Nuestros conectores estancos en nueve industrias."),
}
for lang in LANGS:
    if lang == "en":
        pt, pd = ("Products", "Waterproof industrial connectors — panel mount, circular, kits and custom solutions for harsh environments.")
        it, id_ = ("Industries", "Where our waterproof connectors are used across nine key industries.")
    else:
        pt, pd = PROD_TR[lang]; it, id_ = IND_TR[lang]
    overview("products", lang, pt, pd, ["hero", "products", "rfq"], {"core_products": CORE_PRODUCTS})
    overview("industries", lang, it, id_, ["hero", "industries", "rfq"], {})
print("Overview pages written:", len(LANGS) * 2)

# ==========================================================================
# 4) CONTACT + THANK-YOU  (single layout, per language)
# ==========================================================================
CONTACT_TR = {
    "en": ("Contact Us", "Contact Connector Industrial for quotes, engineering support and manufacturing questions.",
           "Reach the Connector Industrial team for quotes, engineering support and manufacturing questions. The fastest route is the quote form below — send your drawings and specifications and our engineering team will respond with a feasibility review and quotation.",
           [("How do I request a quote?","Use the quote form on this page or email our sales address with your drawings, material grade, quantities and tolerances."),
            ("What information should I send?","A CAD model or drawing, material grade, estimated quantity, required tolerances and surface finish."),
            ("How fast do you respond?","Our engineering team reviews feasibility and replies with a quotation, typically within one business day.")]),
    "de": ("Kontakt", "Kontaktieren Sie Connector Industrial für Angebote, Technik-Support und Fertigungsfragen.",
           "Kontaktieren Sie unser Team für Angebote und Technik-Support. Das Angebotsformular unten ist der schnellste Weg.",
           [("Wie fordere ich ein Angebot an?","Nutzen Sie das Formular oder senden Sie Zeichnung, Material, Menge und Toleranzen."),
            ("Was soll ich senden?","CAD-Modell, Material, Menge, Toleranzen und Oberfläche."),
            ("Wie schnell antworten Sie?","In der Regel innerhalb eines Werktags.")]),
    "ja": ("お問い合わせ", "見積・技術サポート・製造に関するご相談はConnector Industrialへ。",
           "見積や技術サポートは下部のフォームから。図面と仕様をお送りいただければ検討しご提案します。",
           [("見積はどう申込みますか?","ページ内フォームかメールで図面・材料・数量・公差をお送りください。"),
            ("何を送ればよいですか?","CADデータ、材料、数量、公差、表面仕上げ。"),
            ("回答はどれくらい?","通常1営業日以内に回答します。")]),
    "fr": ("Contact", "Contactez Connector Industrial pour devis, support technique et questions de fabrication.",
           "Contactez notre équipe pour un devis et un support technique. Le formulaire ci-dessous est le plus rapide.",
           [("Comment demander un devis?","Utilisez le formulaire ou envoyez dessin, matériau, quantité et tolérances."),
            ("Que dois-je envoyer?","Modèle CAO, matériau, quantité, tolérances et finition."),
            ("Quel est le délai?","Généralement sous un jour ouvré.")]),
    "es": ("Contacto", "Contacte con Connector Industrial para presupuestos, soporte técnico y dudas de fabricación.",
           "Contacte con nuestro equipo para presupuesto y soporte. El formulario es la vía más rápida.",
           [("¿Cómo solicito presupuesto?","Use el formulario o envíe plano, material, cantidad y tolerancias."),
            ("¿Qué debo enviar?","Modelo CAD, material, cantidad, tolerancias y acabado."),
            ("¿Qué plazo de respuesta?","Normalmente en un día hábil.")]),
}
for lang in LANGS:
    t, d, body, faq = CONTACT_TR[lang]
    fm = {"title": t, "layout": "single", "description": d,
          "seo": {"meta_title": t + " — Connector Industrial", "meta_description": d, "keywords": ["contact connector manufacturer", "request a quote"]},
          "schema": {"faq": [{"question": q, "answer": a} for q, a in faq]}}
    path = branch("contact", lang)
    md = body + "\n\n{{< rfq_form >}}\n\n## Direct Contact\n\n- **Email:** [sales@connector.com](mailto:sales@connector.com)\n- **Phone:** +86-769-0000-0000\n- **Address:** No. 1 Industrial Avenue, Dongguan, Guangdong, China\n"
    write(path, fm, md)
print("Contact pages written:", len(LANGS))

TY_TR = {
    "en": ("Thank You", "Your quote request has been received. Our engineering team will respond within one business day.", "## Thank You\n\nYour request has been submitted successfully. A member of our engineering team will review your requirements and reply within one business day.\n\nIf your need is urgent, email [sales@connector.com](mailto:sales@connector.com)."),
    "de": ("Vielen Dank", "Ihre Anfrage wurde erhalten. Unser Team antwortet innerhalb eines Werktags.", "## Vielen Dank\n\nIhre Anfrage wurde erfolgreich übermittelt. Wir antworten innerhalb eines Werktags.\n\nE-Mail: [sales@connector.com](mailto:sales@connector.com)"),
    "ja": ("送信完了", "お問い合わせを受け付けました。1営業日以内にご返信します。", "## 送信完了\n\n送信が完了しました。1営業日以内にご返信いたします。\n\n緊急時は sales@connector.com まで。"),
    "fr": ("Merci", "Votre demande a été reçue. Notre équipe répond sous un jour ouvré.", "## Merci\n\nVotre demande a bien été envoyée. Nous répondons sous un jour ouvré.\n\nE-mail: [sales@connector.com](mailto:sales@connector.com)"),
    "es": ("Gracias", "Hemos recibido su solicitud. Nuestro equipo responde en un día hábil.", "## Gracias\n\nSu solicitud se ha enviado. Respondemos en un día hábil.\n\nE-mail: [sales@connector.com](mailto:sales@connector.com)"),
}
for lang in LANGS:
    t, d, body = TY_TR[lang]
    fm = {"title": t, "layout": "single", "description": d}
    path = branch("thank-you", lang)
    write(path, fm, body)
print("Thank-you pages written:", len(LANGS))

# ==========================================================================
# 5) BLOG  — 5 category index pages + 20 posts (English)
# ==========================================================================
BLOG_CATS = ["Industrial Connectors", "Waterproof Technology", "Connector Design",
             "Electrical Components", "Industry Applications"]

# category index pages (lightweight listing pages)
for lang in LANGS:
    if lang == "en":
        bt, bd = ("Blog", "Articles on waterproof industrial connectors, sealing technology, connector design and industry applications.")
    else:
        bt, bd = ("Blog", "Articles on waterproof industrial connectors, sealing technology and applications.")
    fm = {"title": bt, "layout": "list", "description": bd}
    path = branch("blog", lang)
    write(path, fm, "")
print("Blog index pages written:", len(LANGS))

POSTS = [
    ("What Is a Waterproof Panel Mount Connector", "Industrial Connectors",
     "A plain-language explainer of waterproof panel mount connectors: how the O-ring and threaded nut seal a panel against dust, washdown and immersion.",
     ["panel mount connector", "IP67", "IP68", "sealing"],
     "A waterproof panel mount connector is the sealed interface where a cable enters an enclosure. It combines a threaded metal or nylon nut, a front O-ring and gold-plated contacts so that water, oil, dust and coolant cannot reach the panel interior.\n\n## How the seal works\n\nThe receptacle is pushed through a panel cut-out. Tightening the coupling nut compresses a captive O-ring against the panel face, creating a dust-tight and water-tight barrier rated to IP67 or IP68.\n\n## Where they are used\n\nThey appear on washdown-rated food machinery, marine instrumentation, EV charging piles and outdoor sensor enclosures — anywhere a panel meets a wet or dirty environment."),
    ("IP67 vs IP68 Waterproof Connectors", "Waterproof Technology",
     "The practical difference between IP67 and IP68 ratings, with guidance on which to specify for washdown, temporary immersion and continuous submersion.",
     ["IP67", "IP68", "ingress protection", "IEC 60529"],
     "IP67 and IP68 are both defined by IEC 60529, but they protect against water in different ways.\n\n## IP67\n\nDust-tight, and protected against immersion in 1 metre of water for 30 minutes. Ideal for washdown, rain and splashing.\n\n## IP68\n\nDust-tight, and protected against continuous immersion beyond 1 metre — the exact depth and duration are defined by the manufacturer for the application. Choose IP68 for marine, underground and wastewater use.\n\n## Which to choose\n\nIf the connector is briefly splashed or cleaned, IP67 is enough. If it is continuously or deeply submerged, specify IP68."),
    ("How to Select Industrial Connector Kits", "Industrial Connectors",
     "A buyer's checklist for choosing industrial connector kits: pin count, current, cable diameter, coding and sealing level.",
     ["connector kits", "pin count", "cable gland", "selection"],
     "Selecting an industrial connector kit is easier when you start from the application.\n\n## 1. Count the pins\n\nSignal circuits need few pins; mixed power and signal need more. Common layouts are 3, 4, 5, 8, 12 and 24 pins.\n\n## 2. Check current and voltage\n\nMatch the per-contact current (up to 16 A) and system voltage (60–630 V) to your load.\n\n## 3. Match the cable\n\nPick a gland variant that fits your cable outer diameter (typically 4–12 mm).\n\n## 4. Confirm the rating\n\nFor wet or dirty environments, require IP67 or IP68 and verify the kit includes the gland and seals."),
    ("Panel Mount Connector Installation Guide", "Connector Design",
     "Step-by-step installation of a panel mount connector: cut-out, O-ring placement, torque and continuity check.",
     ["installation", "panel cut-out", "torque", "O-ring"],
     "A correct installation is what makes the IP rating real.\n\n## Steps\n\n1. Drill or punch the panel cut-out to the specified diameter.\n2. Place the front O-ring on the receptacle neck.\n3. Insert the receptacle and hand-start the coupling nut.\n4. Torque the nut to specification — do not overtighten plastic threads.\n5. Terminate contacts (crimp or solder) and verify continuity.\n\n## Common mistakes\n\nPinching the O-ring, using the wrong cable gland, and leaving a loose coupling nut are the usual causes of leaks."),
    ("Custom Connector Manufacturer Guide", "Connector Design",
     "What to prepare before asking a custom connector manufacturer for a quotation: drawings, pin map, material and environment.",
     ["custom connector", "prototype", "drawing", "manufacturer"],
     "Custom connectors start with a clear specification.\n\n## What to send\n\n- A 2D or 3D drawing with the panel cut-out and mating interface\n- A pin map showing signal vs power contacts\n- Cable specification (type, diameter, shielding)\n- The operating environment (temperature, chemicals, immersion)\n\n## What to expect\n\nA feasibility review, a 3D proposal, moulded prototypes in 2–3 weeks, then production tooling in 4–6 weeks. Hybrid pin layouts and keyed bodies prevent mis-mating."),
    ("M8 vs M12 Circular Connectors", "Industrial Connectors",
     "Comparing M8 and M12 circular connectors for automation: size, pins, coding and when to use each.",
     ["M8", "M12", "circular connector", "fieldbus"],
     "M8 and M12 are the most common circular connectors on the factory floor.\n\n## M8\n\nCompact (8 mm thread), typically 3 or 4 pins, used for tight spaces and simple sensors.\n\n## M12\n\nLarger (12 mm), up to 12 pins and A/B/D/X coding for signal, power and Ethernet (PROFINET, EtherNet/IP).\n\n## Choosing\n\nUse M8 where space is tight and current is low. Use M12 where you need more pins, higher current or high-speed industrial Ethernet."),
    ("Waterproofing Connectors for Marine Electronics", "Industry Applications",
     "Why marine electronics need IP68, 316 stainless and FKM seals — and how to avoid corrosion failures.",
     ["marine", "316 stainless", "FKM", "corrosion"],
     "Marine environments are brutal on connectors: salt spray, humidity and continuous vibration.\n\n## Material choices\n\n316 stainless steel shells and FKM (Viton) seals resist salt corrosion far better than standard zinc alloys and NBR.\n\n## Rating\n\nSpecify IP68 for equipment that is continuously exposed or submerged. Validate with salt-spray testing.\n\n## Installation\n\nUse sealed cable glands and avoid mixed-metal contacts that create galvanic corrosion."),
    ("Connector Plating: Gold vs Silver vs Tin", "Electrical Components",
     "How contact plating affects corrosion resistance, signal integrity and cost in industrial connectors.",
     ["plating", "gold", "silver", "contact resistance"],
     "The plating on a contact decides how long a connector stays reliable.\n\n## Gold\n\nBest corrosion resistance and lowest, most stable contact resistance — ideal for low-current signals and harsh environments.\n\n## Silver\n\nExcellent conductivity and lower cost than gold, but tarnishes in sulphur environments.\n\n## Tin\n\nCheapest, fine for dry, benign conditions, but oxidises over time.\n\nFor waterproof industrial connectors, gold flashed contacts are the default choice."),
    ("Designing Waterproof Connectors for EV Charging", "Industry Applications",
     "Sealing, current rating and safety considerations for connectors used in AC/DC EV charging stations.",
     ["EV charging", "high current", "IP68", "safety"],
     "EV charging stations live outdoors and handle high current, so their connectors must be both sealed and safe.\n\n## Sealing\n\nIP68 feed-throughs keep rain and condensation out of the charger cabinet.\n\n## Current\n\nAC posts commonly use 16–32 A contacts; DC fast chargers need much higher ratings and thermal management.\n\n## Safety\n\nInterlock and insulation monitoring, plus 100% hipot testing, are essential before shipment."),
    ("What Makes a Connector IP Rated?", "Waterproof Technology",
     "The components and tests behind an IP rating: seals, gaskets, immersion and dust chambers.",
     ["IP rating", "seal", "gasket", "testing"],
     "An IP rating is earned, not claimed. It comes from design and verification.\n\n## The hardware\n\nCaptive O-rings, overmoulded joints and sealed cable glands form the barrier. The housing material must not crack under temperature cycling.\n\n## The tests\n\nDust chambers confirm no ingress of particles; water jets and immersion tanks confirm protection against spray and submersion per IEC 60529. Samples from every lot should be tested."),
    ("Circular Connector Coding Explained", "Connector Design",
     "A/B/D/X and other coding conventions on circular connectors, and why keying prevents mis-mating.",
     ["coding", "keying", "A-coded", "X-coded"],
     "Coding (keying) stops the wrong plug going into the wrong socket.\n\n## Common codes\n\n- **A-coded:** signal and low-voltage DC\n- **B-coded:** PROFIBUS\n- **D-coded:** 100 Mbit Ethernet\n- **X-coded:** 10 Gbit Ethernet and high-speed networks\n\n## Why it matters\n\nIn a panel with many connectors, coding prevents a technician from mating a power line into a data port — a failure that can damage equipment."),
    ("Injection Moulding for Connector Housings", "Electrical Components",
     "How precision injection moulding produces repeatable, sealed connector bodies in PA66, PBT and TPU.",
     ["injection moulding", "PA66", "PBT", "housing"],
     "The connector housing is the backbone of the seal.\n\n## Materials\n\nPA66 nylon offers strength and chemical resistance; PBT resists warping; TPU is used for overmoulded strain reliefs.\n\n## Process\n\nMulti-cavity moulds and tight process control keep dimensions repeatable so O-rings seat correctly every time.\n\n## Quality\n\nDimensional CMM checks on the first article and periodic samples keep the seal interface consistent."),
    ("Waterproof Connectors in Renewable Energy", "Industry Applications",
     "Why solar, wind and battery storage systems rely on UV-stable, IP68 connectors for long outdoor life.",
     ["renewable energy", "solar", "IP68", "UV stable"],
     "Renewable energy equipment is installed outdoors for decades.\n\n## Solar\n\nInverter and combiner-box connectors must resist UV, temperature swing and rain — IP68 with UV-stable housings is standard.\n\n## Wind\n\nNacelle and tower sensors need vibration-resistant sealed connectors.\n\n## Storage\n\nBattery energy storage cabinets use sealed, high-current connectors for safety and longevity."),
    ("Cable Glands and Seals for IP68 Assemblies", "Waterproof Technology",
     "Choosing the right cable gland and seal to keep an IP68 connector assembly watertight at the cable entry.",
     ["cable gland", "seal", "IP68", "cable entry"],
     "The cable entry is often the weakest point of a sealed assembly.\n\n## Gland types\n\nPG, metric and NPT threaded glands each suit different panels and cables. The gland must grip the cable jacket without cutting it.\n\n## Seals\n\nAn O-ring at the gland-to-panel interface plus a compression seal at the cable complete the barrier.\n\n## Verification\n\nImmersion testing the finished assembly — not just the connector — confirms the whole joint is watertight."),
    ("Signal Integrity in Shielded Circular Connectors", "Electrical Components",
     "How 360° shielding in circular connectors protects industrial Ethernet and sensor signals from EMC noise.",
     ["shielding", "EMC", "signal integrity", "circular connector"],
     "Industrial floors are electrically noisy. Shielded circular connectors protect sensitive signals.\n\n## 360° shielding\n\nA continuous metal path from plug to receptacle diverts interference to ground instead of into the signal.\n\n## When it matters\n\nX-coded M12 connectors for 10 Gbit Ethernet and analogue sensor lines in variable-frequency drive areas both benefit.\n\n## Grounding\n\nThe shield must be grounded at a single point to avoid ground loops."),
    ("Robotics Connector Requirements", "Industry Applications",
     "What robots demand from connectors: flex life, vibration resistance, lightweight sealed bodies and quick disconnect.",
     ["robotics", "flex life", "quick disconnect", "vibration"],
     "Robots move constantly, so their connectors must survive motion.\n\n## Flex life\n\nCables and overmoulded joints need high bend-cycle ratings at joints and tool changers.\n\n## Vibration\n\nThreaded couplings and keyed bodies prevent loosening during operation.\n\n## Weight and service\n\nLightweight sealed bodies and quick-disconnect mating reduce downtime when a tool or arm segment is swapped."),
    ("Overmoulding Cable Assemblies for Harsh Use", "Connector Design",
     "Why TPU/PVC overmoulded cable assemblies outlast field-fitted strain reliefs in wet and dirty service.",
     ["overmoulding", "strain relief", "TPU", "cable assembly"],
     "Overmoulding fuses the cable and connector into one sealed part.\n\n## Benefits\n\nA TPU or PVC moulded boot eliminates the gap where water and strain enter, and spreads bending forces so the cable does not fatigue at the entry.\n\n## Process\n\nThe cable is positioned in a mould, the boot is injected, then the assembly is tested for continuity and sealing.\n\n## Use cases\n\nWashdown sensors, marine gear and outdoor lighting all gain lifespan from overmoulded cordsets."),
    ("Industrial Connector Standards and Compliance", "Electrical Components",
     "An overview of the standards that matter for industrial connectors: IEC 60529, IEC 61076, RoHS and REACH.",
     ["standards", "IEC 60529", "RoHS", "REACH"],
     "Compliance reduces risk when connectors cross borders and industries.\n\n## Ingress\n\nIEC 60529 defines the IP codes you see on every sealed connector.\n\n## Interoperability\n\nIEC 61076 standardises circular connector dimensions and coding so parts from different makers mate.\n\n## Substance rules\n\nRoHS and REACH restrict hazardous substances in the plastics and plating — required for most global markets."),
    ("Choosing Contacts: Crimp vs Solder", "Connector Design",
     "The trade-offs between crimp and solder termination for industrial connector assemblies.",
     ["crimp", "solder", "termination", "reliability"],
     "Termination method affects reliability and assembly speed.\n\n## Crimp\n\nA cold-welded, gas-tight joint that is fast to automate and resistant to vibration. Preferred for production volumes.\n\n## Solder\n\nFlexible for prototypes and repairs, but slower and sensitive to heat and operator skill.\n\n## Rule of thumb\n\nUse crimp for high-volume, vibration-prone assemblies; solder is fine for low-volume and field service."),
    ("Waterproof Connectors for Outdoor Equipment", "Industry Applications",
     "Specifying sealed connectors for LED lighting, agriculture machinery, signage and outdoor kiosks.",
     ["outdoor", "LED lighting", "agriculture", "weatherproof"],
     "Outdoor equipment faces rain, dust, UV and temperature swing.\n\n## Rating\n\nIP67 is sufficient for most above-ground outdoor use; add IP68 only where standing water is expected.\n\n## Materials\n\nUV-stable PA66 housings prevent embrittlement under sun.\n\n## Applications\n\nLED lighting feeds, agricultural machinery sensors and outdoor digital signage all use sealed circular and panel connectors."),
    ("How Connector Manufacturers Test for Water Ingress", "Waterproof Technology",
     "The immersion, spray and pressure-decay methods used to prove a connector is truly waterproof.",
     ["water ingress test", "immersion", "pressure decay", "leak test"],
     "Claiming waterproof is easy; proving it takes testing.\n\n## Immersion\n\nThe connector is submerged to its rated depth and duration, then checked for internal moisture.\n\n## Spray\n\nOscillating water jets simulate rain and washdown on the panel face.\n\n## Pressure decay\n\nThe part is pressurised and any drop indicates a leak — fast and quantitative for production lots.\n\n## Sampling\n\nTest samples from every lot and record results for traceability."),
]

for i, (title, cat, desc, tags, body) in enumerate(POSTS):
    slug = title.lower().replace(" ", "-").replace("?", "").replace("—", "-")
    slug = "".join(c for c in slug if c.isalnum() or c == "-")
    fm = {
        "title": title,
        "date": f"2026-0{(i % 9) + 1}-{(i % 27) + 1:02d}T09:00:00Z",
        "draft": False,
        "description": desc,
        "categories": [cat],
        "tags": tags,
        "seo": {"meta_title": title + " | Connector Industrial Blog", "meta_description": desc},
    }
    path = CONTENT / "blog" / f"{slug}.md"
    write(path, fm, body)
print("Blog posts written:", len(POSTS))
print("ALL CONTENT GENERATED")

