#!/usr/bin/env python3
"""
gen-products.py — Generate data/schema/products.toml for Connector Industrial.
Each entry's url_path matches a landing-page slug so the schema engine emits a
Product JSON-LD on that page. Localized for en/de/ja/fr/es.
Run: python scripts/gen-products.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "schema"

LANGS = ["en", "de", "ja", "fr", "es"]

# language-neutral catalog
PRODUCTS = [
    dict(id="waterproof-panel-mount-connectors", slug="waterproof-panel-mount-connectors",
         category="Waterproof Panel Mount Connectors", material_family="Sealed Connector Systems",
         grades=["IP67", "IP68"], desig=["M12", "M16", "M19"], order=1),
    dict(id="industrial-connector-kits", slug="industrial-connector-kits",
         category="Industrial Connector Kits", material_family="Connector Kits",
         grades=["IP67", "IP68"], desig=["M8", "M12", "M16"], order=2),
    dict(id="waterproof-connectors-manufacturer", slug="waterproof-connectors-manufacturer",
         category="Waterproof Connectors", material_family="Custom Connector Manufacturing",
         grades=["IP67", "IP68"], desig=["M12", "M19", "M25"], order=3),
    dict(id="panel-mount-connectors", slug="panel-mount-connectors",
         category="Panel Mount Connectors", material_family="Panel Mount Systems",
         grades=["IP67"], desig=["M12", "M16"], order=4),
    dict(id="custom-industrial-connectors", slug="custom-industrial-connectors",
         category="Custom Industrial Connectors", material_family="Custom Solutions",
         grades=["IP67", "IP68"], desig=["Custom"], order=5),
    dict(id="circular-connectors", slug="circular-connectors",
         category="Circular Connectors", material_family="Circular Connector Systems",
         grades=["IP67", "IP68"], desig=["M8", "M12", "M16", "M19", "M25"], order=6),
    dict(id="connector-assembly-services", slug="connector-assembly-services",
         category="Connector Assembly Services", material_family="Assembly Services",
         grades=["IP67", "IP68"], desig=["M12", "M19"], order=7),
    dict(id="ip67-waterproof-connectors", slug="ip67-waterproof-connectors",
         category="IP67 Waterproof Connectors", material_family="IP67 Sealed Systems",
         grades=["IP67"], desig=["M12", "M16", "M19"], order=8),
    dict(id="ip68-connectors", slug="ip68-connectors",
         category="IP68 Connectors", material_family="IP68 Submersible Systems",
         grades=["IP68"], desig=["M12", "M19", "M25"], order=9),
]

# localized name / description / key_properties
LOC = {
    "waterproof-panel-mount-connectors": {
        "en": ("Waterproof Panel Mount Connectors", "IP67/IP68 panel mount connectors with rubber-sealed threads and gold-plated contacts for dust-, washdown- and immersion-proof panel interfaces.", "IP67/IP68 sealing, gold-plated contacts, secure threaded coupling, 2-24 pins"),
        "de": ("Wasserdichte Frontplatten-Steckverbinder", "IP67/IP68 Frontplatten-Steckverbinder mit gummidichter Verschraubung und vergoldeten Kontakten für staub-, reinigungs- und tauchwasserdichte Frontplatten.", "IP67/IP68-Dichtung, vergoldete Kontakte, sichere Schraubkupplung, 2-24 Pol"),
        "ja": ("防水パネル取付コネクタ", "ゴムシールねじ構造と金メッキコンタクトを採用したIP67/IP68パネル取付コネクタ。粉塵・洗浄・浸水に強いパネル界面。", "IP67/IP68シール、金メッキコンタクト、ねじ固定、2〜24ピン"),
        "fr": ("Connecteurs étanches à montage sur panneau", "Connecteurs IP67/IP68 à montage sur panneau avec filetage scellé caoutchouc et contacts dorés pour interfaces de panneau étanches à la poussière, au lavage et à l'immersion.", "Étanchéité IP67/IP68, contacts dorés, couplage vissé sûr, 2-24 broches"),
        "es": ("Conectores estancos de montaje en panel", "Conectores IP67/IP68 de montaje en panel con rosca sellada de caucho y contactos dorados para interfaces de panel a prueba de polvo, lavado e inmersión.", "Sellado IP67/IP68, contactos dorados, acoplamiento roscado seguro, 2-24 pines"),
    },
    "industrial-connector-kits": {
        "en": ("Industrial Connector Kits", "Complete mating-pair kits — panel receptacle, inline plug, cable gland and seals — packaged for fast, error-free field installation.", "Mating pairs, cable glands, seals included, field-installable, IP67/IP68"),
        "de": ("Industrielle Steckverbinder-Kits", "Komplett-Paarungskits — Frontbuchse, freisteckbarer Stecker, Kabelverschraubung und Dichtungen — für schnelle, fehlerfreie Feldinstallation.", "Paarungen, Kabelverschraubungen, Dichtungen, feldbestückbar, IP67/IP68"),
        "ja": ("工業用コネクタキット", "結合対（パネルレセプタクル・インラインプラグ・ケーブルグランド・シール）をセット化。現場での迅速・確実な取り付けに対応。", "結合対セット、ケーブルグランド付、現場組付可能、IP67/IP68"),
        "fr": ("Kits de connecteurs industriels", "Kits de paires accouplées complets — réceptacle panneau, fiche inline, presse-étoupe et joints — pour une installation sur site rapide et sans erreur.", "Paires accouplées, presse-étoupes, joints inclus, installation sur site, IP67/IP68"),
        "es": ("Kits de conectores industriales", "Kits completos de pares acoplados — receptáculo de panel, clavija en línea, prensaestopas y juntas — para instalación en campo rápida y sin errores.", "Pares acopladas, prensaestopas, juntas incluidas, instalable en campo, IP67/IP68"),
    },
    "waterproof-connectors-manufacturer": {
        "en": ("Waterproof Connectors Manufacturer", "Vertically integrated manufacturer of IP67/IP68 waterproof connectors with in-house tooling, injection moulding and 100% electrical testing.", "In-house tooling, injection moulding, automated assembly, 100% testing"),
        "de": ("Hersteller wasserdichter Steckverbinder", "Vertikal integrierter Hersteller von IP67/IP68 wasserdichten Steckverbindern mit eigenem Werkzeugbau, Spritzguss und 100 % elektrischer Prüfung.", "Eigener Werkzeugbau, Spritzguss, automatisierte Montage, 100 % Prüfung"),
        "ja": ("防水コネクタメーカー", "自社金型・射出成形・全数電気検査を備えた、IP67/IP68防水コネクタの垂直統合メーカー。", "自社金型、射出成形、自動組立、全数検査"),
        "fr": ("Fabricant de connecteurs étanches", "Fabricant verticalement intégré de connecteurs étanches IP67/IP68 avec outillage, moulage et test électrique à 100 % en interne.", "Outillage interne, moulage, assemblage automatisé, test à 100 %"),
        "es": ("Fabricante de conectores estancos", "Fabricante verticalmente integrado de conectores estancos IP67/IP68 con utillaje, moldeo y prueba eléctrica del 100 % internos.", "Utillaje propio, moldeo, ensamblaje automatizado, prueba 100 %"),
    },
    "panel-mount-connectors": {
        "en": ("Panel Mount Connectors", "Threaded panel mount connectors with O-ring front sealing for secure, vibration-resistant panel interfaces in industrial enclosures.", "O-ring front seal, threaded mounting, vibration resistant, 2-24 pins"),
        "de": ("Frontplatten-Steckverbinder", "Verschraubte Frontplatten-Steckverbinder mit O-Ring-Vorderdichtung für sichere, vibrationsfeste Panel-Schnittstellen.", "O-Ring-Vorderdichtung, Verschraubmontage, vibrationsfest, 2-24 Pol"),
        "ja": ("パネル取付コネクタ", "Oリング前面シールとねじ固定を採用したパネル取付コネクタ。産業用盤の振動に強い界面を実現。", "Oリング前面シール、ねじ固定、耐振動、2〜24ピン"),
        "fr": ("Connecteurs à montage sur panneau", "Connecteurs à montage sur panneau vissé avec joint torique avant pour des interfaces de panneau sûres et résistantes aux vibrations.", "Joint torique avant, montage vissé, résistant aux vibrations, 2-24 broches"),
        "es": ("Conectores de montaje en panel", "Conectores de montaje en panel roscado con junta tórica frontal para interfaces de panel seguras y resistentes a vibraciones.", "Junta tórica frontal, montaje roscado, resistente a vibraciones, 2-24 pines"),
    },
    "custom-industrial-connectors": {
        "en": ("Custom Industrial Connectors", "Application-engineered connectors — tailored pin counts, shell materials, cable exits and sealing levels to your drawing and specification.", "Custom pin count, shell material, cable exit, sealing level, drawings accepted"),
        "de": ("Kundenspezifische Industriesteckverbinder", "Anwendungsoptimierte Steckverbinder — Polzahl, Gehäusematerial, Kabelausgang und Dichtungsgrad nach Zeichnung und Spezifikation.", "Individuelle Polzahl, Gehäusematerial, Kabelausgang, Dichtgrad, Zeichnung willkommen"),
        "ja": ("カスタム工業用コネクタ", "用途設計されたコネクタ。ピン数・シェル材質・ケーブル出口・シール等級を図面・仕様に合わせてカスタム。", "カスタムピン数、シェル材質、ケーブル出口、シール等級、図面对応"),
        "fr": ("Connecteurs industriels sur mesure", "Connecteurs conçus pour l'application — nombre de broches, matériau de carcasse, sortie de câble et niveau d'étanchéité selon votre plan.", "Broches personnalisées, matériau de carcasse, sortie câble, étanchéité, plans acceptés"),
        "es": ("Conectores industriales personalizados", "Conectores diseñados a medida — número de pines, material de carcasa, salida de cable y nivel de sellado según su plano.", "Pines personalizados, material de carcasa, salida de cable, sellado, planos aceptados"),
    },
    "circular-connectors": {
        "en": ("Circular Connectors", "Standard M8/M12/M16/M19/M25 circular connectors with threaded coupling and IP67/IP68 sealing for automation and fieldbus wiring.", "M8/M12/M16/M19/M25, threaded coupling, IP67/IP68, shielded options"),
        "de": ("Rundsteckverbinder", "Standard M8/M12/M16/M19/M25 Rundsteckverbinder mit Schraubkupplung und IP67/IP68-Dichtung für Automatisierung und Feldbus.", "M8/M12/M16/M19/M25, Schraubkupplung, IP67/IP68, geschirmt"),
        "ja": ("丸型コネクタ", "M8/M12/M16/M19/M25標準丸型コネクタ。ねじカップリングとIP67/IP68シールでオートメーション・フィールドバス配線に最適。", "M8/M12/M16/M19/M25、ねじカップリング、IP67/IP68、シールド可"),
        "fr": ("Connecteurs circulaires", "Connecteurs circulaires standard M8/M12/M16/M19/M25 à couplage vissé et étanchéité IP67/IP68 pour l'automatisation et le bus de terrain.", "M8/M12/M16/M19/M25, couplage vissé, IP67/IP68, options blindées"),
        "es": ("Conectores circulares", "Conectores circulares estándar M8/M12/M16/M19/M25 con acoplamiento roscado y sellado IP67/IP68 para automatización y bus de campo.", "M8/M12/M16/M19/M25, acoplamiento roscado, IP67/IP68, opciones blindadas"),
    },
    "connector-assembly-services": {
        "en": ("Connector Assembly Services", "Turnkey cable-overmoulded harness and connector assembly with crimping, potting and 100% continuity/hipot testing.", "Cable overmoulding, crimping, potting, 100% continuity & hipot test"),
        "de": ("Steckverbinder-Montageservice", "Schlüsselfertige kabelumspritzte Kabelbäume und Steckverbinder-Montage mit Crimpen, Vergießen und 100 % Durchgangs-/Hipot-Prüfung.", "Kabelumspritzung, Crimpen, Vergießen, 100 % Durchgangs- & Hipot-Test"),
        "ja": ("コネクタ組立サービス", "ケーブルオーバーモールドハーネスとコネクタ組立を一貫提供。圧着・ポッティング・全数導通/耐圧試験付。", "ケーブルオーバーモールド、圧着、ポッティング、全数導通・耐圧試験"),
        "fr": ("Services d'assemblage de connecteurs", "Faisceaux surmoulés et assemblage de connecteurs clés en main avec sertissage, potting et test de continuité/hypot à 100 %.", "Surmoulage de câbles, sertissage, potting, test continuité & hipot 100 %"),
        "es": ("Servicios de ensamblaje de conectores", "Arneses sobremoldeados y ensamblaje de conectores llave en mano con crimpado, encapsulado y prueba de continuidad/hipot al 100 %.", "Sobremoldeo de cables, crimpado, encapsulado, prueba continuidad e hipot 100 %"),
    },
    "ip67-waterproof-connectors": {
        "en": ("IP67 Waterproof Connectors", "Dust-tight, temporary-immersion-rated connectors (1 m / 30 min) for washdown, outdoor and industrial environments.", "IP67 rated, dust-tight, 1m/30min immersion, washdown-ready"),
        "de": ("IP67 wasserdichte Steckverbinder", "Staubdichte, kurzzeitig eintauchfeste Steckverbinder (1 m / 30 min) für Reinigungs-, Außen- und Industrieumgebungen.", "IP67, staubdicht, 1 m/30 min Eintauchen, reinigungsfest"),
        "ja": ("IP67防水コネクタ", "粉塵密閉・一時浸水対応（1m/30分）のコネクタ。洗浄・屋外・産業環境に最適。", "IP67、粉塵密閉、1m/30分浸水、洗浄対応"),
        "fr": ("Connecteurs étanches IP67", "Connecteurs étanches à la poussière et à immersion temporaire (1 m / 30 min) pour environnements de lavage, extérieurs et industriels.", "IP67, étanche à la poussière, immersion 1m/30min, prêt pour lavage"),
        "es": ("Conectores estancos IP67", "Conectores herméticos al polvo y con inmersión temporal (1 m / 30 min) para lavado, exteriores e industriales.", "IP67, hermético al polvo, inmersión 1m/30min, apto para lavado"),
    },
    "ip68-connectors": {
        "en": ("IP68 Connectors", "Continuous-submersion-rated connectors (beyond 1 m, per specification) for marine, underground and permanently wet environments.", "IP68 rated, continuous submersion, marine-grade, corrosion resistant"),
        "de": ("IP68 Steckverbinder", "Für Daueruntertauchen ausgelegte Steckverbinder (über 1 m, nach Spezifikation) für Marine-, Untergrund- und dauerhaft feuchte Umgebungen.", "IP68, Daueruntertauchen, marinetauglich, korrosionsbeständig"),
        "ja": ("IP68コネクタ", "連続浸水対応（1m超・仕様準拠）のコネクタ。船舶・地中・常時濡れ環境向け。", "IP68、連続浸水、マリングレード、耐食性"),
        "fr": ("Connecteurs IP68", "Connecteurs pour immersion continue (au-delà de 1 m, selon spécification) pour environnements marins, souterrains et humides permanents.", "IP68, immersion continue, grade marin, résistant à la corrosion"),
        "es": ("Conectores IP68", "Conectores para inmersión continua (más de 1 m, según especificación) para entornos marinos, subterráneos y permanentemente húmedos.", "IP68, inmersión continua, grado marino, resistente a la corrosión"),
    },
}


def q(s):
    return '"' + str(s).replace("\\", "\\\\").replace('"', '\\"') + '"'


def arr(items):
    return "[\n" + "".join(f"  {q(i)},\n" for i in items).rstrip(",\n") + "\n]"


lines = [
    "# ==========================================================================",
    "# products.toml — Product Categories [SITE LAYER]",
    "# Feeds Product schema (matched by url_path) and product sections.",
    "# Generated by scripts/gen-products.py",
    "# ==========================================================================",
    "",
]
for p in PRODUCTS:
    lines += [
        "[[products]]",
        f"id = {q(p['id'])}",
        f"category = {q(p['category'])}",
        f"material_family = {q(p['material_family'])}",
        f"material_grades = {arr(p['grades'])}",
        f"alloy_designations = {arr(p['desig'])}",
        f"sort_order = {p['order']}",
        f'url_path = "/{p["slug"]}/"',
        "",
    ]
for p in PRODUCTS:
    for lg in LANGS:
        name, desc, kp = LOC[p["id"]][lg]
        lines += [
            f"[{lg}.{p['id']}]",
            f"name = {q(name)}",
            f"description = {q(desc)}",
            f"key_properties = {q(kp)}",
            "",
        ]
(OUT / "products.toml").write_text("\n".join(lines), encoding="utf-8")
print("Wrote products.toml with", len(PRODUCTS), "products x", len(LANGS), "languages")
