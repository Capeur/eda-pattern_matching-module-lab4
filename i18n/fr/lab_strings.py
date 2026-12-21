"""French chrome strings for the Lab 04 browser lab "Single-layer region (width)".

Companion to i18n/fr/single-layer-region-strings.js, which owns every lab-specific
label. This file holds the exact (path, English snippet, French text) replacements
for the page chrome (tools/single-layer-region/index.html), the shared challenge
chrome (assets/clustering-ui.js) and the challenge level words
(tools/single-layer-region/single-layer-region-lab-model.js). Paths are relative to
docs/fr/. If a snippet is no longer found in the English source, the build stops,
so a half-translated lab is never published.

Start and Check stay untranslated, exactly like the French strings module does
(its idlePrompt says "cliquez sur <strong>Start</strong>" and "<strong>Check</strong>").
Technical tokens stay untranslated in every language: min_width, thin, w, h, M1,
M2, M3, VIA, shape letters (A B C D V E F G P Q R S Y Z W T), file names, code.

Vocabulary: layer=couche, shape=forme, region=région, width=largeur, height=hauteur,
thin=thin (kept), min_width=min_width (kept), marker=marqueur, limit=limite,
violation=violation, pass=conforme, skipped=ignorée, measurer=mesureur,
slider=curseur, trace table=table de trace, replay=relecture, checklist=liste de
contrôle, challenge=défi, hint=indice, starter=départ, reveal=révéler,
record=enregistrer. Course name FR: "Reconnaissance de motifs pour l'EDA".
"""

LAB = "tools/single-layer-region/"
UI = "assets/clustering-ui.js"
MODEL = "tools/single-layer-region/single-layer-region-lab-model.js"

STRINGS = [
    # ---------------- page (index.html) ----------------
    (LAB + "index.html", "<title>Single-layer region (width) — EDA Algorithms Platform</title>",
     "<title>Région monocouche (largeur) — EDA Algorithms Platform</title>"),
    (LAB + "index.html", ">Skip to content<", ">Aller au contenu<"),
    (LAB + "index.html", '<div class="eyebrow">Interactive tool</div>', '<div class="eyebrow">Outil interactif</div>'),
    (LAB + "index.html", "<h1>Single-layer region (width)</h1>", "<h1>Région monocouche (largeur)</h1>"),
    (LAB + "index.html",
     "Click a shape, read its width and height, record the markers — ten challenges, and nothing passes on load, from a preset or from the study reveal until you do it yourself.",
     "Cliquez une forme, lisez sa largeur et sa hauteur, enregistrez les marqueurs — dix défis, et rien ne passe au chargement, depuis un préréglage ou depuis la révélation d'étude, tant que vous ne l'avez pas fait vous-même."),

    # ---------------- shared challenge chrome (clustering-ui.js) ----------------
    (UI, 'statusText: "Idle"', 'statusText: "En attente"'),
    (UI, '"Challenge armed — act, then Check"', '"Défi lancé — agissez, puis Check"'),
    (UI, '"Starter loaded (reference)"', '"Exemple de départ chargé (référence)"'),
    (UI, '"Load a challenge with Start"', '"Lancez un défi avec Start"'),
    (UI, 'setStatus("pass", "PASS")', 'setStatus("pass", "CONFORME")'),
    (UI, '"Not yet — try again or show hint"', '"Pas encore — réessayez ou affichez l\'indice"'),
    (UI, '"Load starter example"', '"Charger l\'exemple de départ"'),
    (UI, "<h2>Challenges</h2>", "<h2>Défis</h2>"),
    (UI, "${challenges.length} cleared</span>", "${challenges.length} réussis</span>"),
    (UI, '<label for="lab-chal-sel">Pick one</label>', '<label for="lab-chal-sel">Choisir un défi</label>'),
    (UI, '"Pick a challenge and click <strong>Start</strong>. The starter example above stays available as a reference — reload it anytime."',
     '"Choisissez un défi et cliquez sur <strong>Start</strong>. L\'exemple de départ ci-dessus reste disponible comme référence — rechargez-le à tout moment."'),
    (UI, "<strong>Hint:</strong>", "<strong>Indice :</strong>"),
    (UI, '"Restart" : "Start"', '"Recommencer" : "Start"'),
    (UI, '"Hide hint" : "Show hint"', '"Masquer l\'indice" : "Afficher l\'indice"'),
    (UI, '"disabled"}>Check</button>', '"disabled"}>Check</button>'),
    (UI, ">Next challenge</button>", ">Défi suivant</button>"),
    (UI, ">Stop checking</button>", ">Arrêter le défi</button>"),
    (UI, 'el("h2", { text: "Graph" })', 'el("h2", { text: "Formes" })'),
    (UI, 'el("h2", { text: "Reference / metrics" })', 'el("h2", { text: "Référence / mesures" })'),

    # ---------------- challenge level words (lab model) ----------------
    (MODEL, 'level: "Intro"', 'level: "Initiation"'),
    (MODEL, 'level: "Practice"', 'level: "Pratique"'),
    (MODEL, 'level: "Stretch"', 'level: "Approfondissement"'),
]
