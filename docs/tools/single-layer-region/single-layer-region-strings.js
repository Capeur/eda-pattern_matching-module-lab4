/**
 * single-layer-region-strings.js — ALL user-facing text of the Lab 04 "Single-layer
 * region (width)" lab. Pure data (no DOM, no logic): single-layer-region.js composes
 * the UI from these templates and fills the {placeholders} with numbers taken from
 * single-layer-region-lab-model.js, so every number on screen comes from running code,
 * never from a string. tests read this file too (node dump) to click the exact button
 * labels and to check that "en" and "fr" have the SAME SHAPE (same keys, recursively).
 *
 * Curriculum-map standing gates (CURRICULUM_MAP.md, Lab 04 row):
 *  (a) the lab OPENS with the Lab 03 intro bridge (introBridge, first line of starterNote);
 *  (b) zero overlap — Lab 03's pairwise rule and marker schema are referenced in one
 *      sentence each (introBridge, markerRef), never re-taught; no Lab 03 widget is rebuilt;
 *  (c) the lab CLOSES with the Lab 05 handoff hook (handoffHook, last line of starterNote);
 *  (d) N+1 ban — no later-lab concept words anywhere except inside the mandated
 *      introBridge / handoffHook (the tests grep for them after stripping those two).
 *
 * FR vocabulary: layer (couche), shape (forme), region (région), width (largeur),
 * height (hauteur), thin (thin, kept — the Python API function is named thin),
 * min_width (min_width, kept — the rule key), marker (marqueur), limit (limite),
 * violation (violation), pass (conforme), skipped (ignorée), measurer (mesureur),
 * slider (curseur), trace table (table de trace), replay (relecture), checklist
 * (liste de contrôle), forbidden zone (zone interdite), record (enregistrer),
 * reveal (révéler), starter (départ), challenge (défi), hint (indice).
 */

export const DEFAULT_LANG = "en";

export const STRINGS = {
  en: {
    starterButton: "Reset workspace",
    idlePrompt:
      "Pick a challenge and click <strong>Start</strong>. Click shapes on the chip (or use their buttons) to measure them, record the markers — then <strong>Check</strong>. Nothing passes until you do it yourself: on load, on Start, from a preset or from the study reveal, no challenge passes.",
    introBridge:
      "Lab 03 compared pairs of shapes for space. This lab looks at one shape alone: a region whose smallest extent falls below min_width.",
    handoffHook:
      "Checking every shape one at a time is manual work. Lab 05 systematizes it with scanline events, sorted by position.",
    markerRef:
      "The marker schema is the same one Lab 03 introduced — reused here, never re-taught.",
    starterNote:
      "<p><strong>Your job:</strong> {bridge}</p><p>On this chip ({chipW}×{chipH}, shapes {shapeList}) every layer keeps its own min_width limit. Click a shape: the measurer shows its width, height, thin = min(w, h) and the verdict against its own layer's limit. When the thin is under the limit, record the marker — the challenges check <em>your</em> recorded markers, never a button that runs the match for you. {markerRef}</p><p>{hook}</p>",
    buttons: {
      record: "Record marker",
      clear: "Clear recorded markers",
      reset: "Reset to starter",
      reveal: "Reveal golden (study)",
    },
    view: {
      yours: "view: your measurements and markers",
      revealed: "view: golden revealed (study) — Reset to starter to clear",
      dirty: "view: study view was used — Reset to starter to clear",
    },
    metrics: {
      instance: "instance: {name} · chip {chipW}×{chipH} · {n} shapes · slider layer {layer} (min_width {limit})",
      measurement: {
        none: "measurer: (no shape yet — click one)",
        violation: "measurer: {id}/{layer} · {w}×{h} · thin {thin} < limit {limit} — VIOLATION (record it)",
        pass: "measurer: {id}/{layer} · {w}×{h} · thin {thin} ≥ limit {limit} — pass (no marker)",
        skipped: "measurer: {id}/{layer} · {w}×{h} · thin {thin} · layer has no min_width rule — skipped",
      },
      markers: "recorded markers: {n} — {list}",
      markersNone: "recorded markers: 0",
      goldenLine: "golden for this instance (study only — never counts): {list}",
      view: "{view}",
      acted: "your actions since Start: {acted}",
      actedYes: "yes",
      actedNo: "none yet",
      tip: "tip: click a shape on the chip or use its button to measure it · Record marker keeps a violating shape · challenges check only your own work",
      zoneNote:
        "canvas: dashed square = the min_width square each shape must cover · red hatch = the missing shortfall · gray hatch = layer without a rule",
    },
    widgets: {
      limit: {
        title: "min_width trade-off — drag the {layer} limit",
        slider: "limit",
        value: "min_width[{layer}] = {slider}",
        quick: "back to {rule}",
        ruleLine: "rule limit {rule}: {count} marker(s) on {layer} — {list}",
        sliderLine: "slider limit {slider}: {count} marker(s) on {layer} — {list}",
        listNone: "none",
        badgeFlip: "live badge: {flips} — at limit {slider}, {nPass}/{n} pass on {layer}",
        badgeSame: "live badge: no shape flips between {rule} and {slider} — {nPass}/{n} pass on {layer}",
        flipToPass: "{id} (thin {thin}): violation at {rule} → pass at {slider}",
        flipToViolation: "{id} (thin {thin}): pass at {rule} → violation at {slider}",
      },
      trace: {
        title: "Shape trace table — every shape in input order",
        shape: "shape",
        layer: "layer",
        w: "w",
        h: "h",
        thin: "thin",
        limit: "limit",
        verdict: "verdict",
        verdicts: { violation: "VIOLATION", pass: "pass", skipped: "skipped" },
        limitNone: "—",
      },
      replay: {
        title: "Match replay — one shape at a time",
        prev: "← Prev",
        next: "Next →",
        play: "Replay",
        step0: "step 0/{n}: no shape processed yet — markers so far: 0",
        step: "step {k}/{n}: shape {id} — {what} — markers so far: {m}",
        whatViolation: "thin {thin} < {limit} → marker",
        whatPass: "thin {thin} ≥ {limit} → pass",
        whatSkipped: "no rule on {layer} → skipped",
      },
      rules: {
        title: "Rule checklist — the shape under the measurer",
        idle: "click a shape to run the checklist",
        badges: { RULE: "RULE", THIN: "THIN", LIMIT: "LIMIT" },
        titles: {
          RULE: "layer {layer} has a min_width rule",
          THIN: "thin = min({w}, {h}) = {thin}",
          LIMIT: "thin {thin} < limit {limit}",
          LIMIT_NONE: "no min_width rule — skipped",
        },
        ok: "holds",
        bad: "fails",
      },
      zone: {
        shortTag: "needs {limit}×{limit}",
        noRuleTag: "no rule — skipped",
      },
    },
    instances: {
      canonical: "canonical chip (from Lab 02)",
      equal: "equality trap",
      area: "area pitfall (1×100)",
      perlayer: "per-layer limits",
      norule: "no-rule layer",
      order: "input order",
      limitflip: "limit 5 variant",
    },
    challenges: {
      "measure-d": {
        title: "Measure D",
        prompt:
          "Click shape D (on the chip or with its button). The measurer must show D is 1 wide and 6 tall, thin 1 under the M1 limit 3 — a violation.",
        hint: "D spans x 18–19 and y 2–8: w = 1, h = 6, thin = min(1, 6) = 1. 1 < 3, so D violates.",
      },
      "measure-b-equality": {
        title: "Measure B — equality passes",
        prompt:
          "Click shape B. The measurer must show thin 3 against the M1 limit 3 — equality PASSES, no marker.",
        hint: "B spans x 11–15 and y 2–5: w = 4, h = 3, thin = 3. The comparison is strict: 3 < 3 is false.",
      },
      "record-d": {
        title: "Record the D marker",
        prompt:
          "Measure D, then click Record marker. Your recorded list must hold exactly one marker: D, value 1, limit 3.",
        hint: "Click D, then Record marker. Recording a passing shape does nothing.",
      },
      "golden-all-shapes": {
        title: "Measure all five shapes",
        prompt:
          "Measure every shape — A, B, D, C, V — and record only the violation. Your list must equal the golden: one marker, D value 1 limit 3.",
        hint: "A thin 4, B thin 3, C thin 4 (M2 limit 3), V thin 2 (VIA limit 2) all pass; only D violates.",
      },
      "equal-limit": {
        title: "Equality passes, below fails",
        prompt:
          "On this instance, measure E and F. E must pass (thin 3 equals the limit 3); F must violate (thin 2). Record only F.",
        hint: "E is 5×3 → thin 3 = limit → pass. F is 2×4 → thin 2 < 3 → violation, value 2.",
      },
      "area-pitfall": {
        title: "Thin, not area",
        prompt:
          "G is 1 wide and 100 tall — area 100. Measure G: the measurer must show thin 1 (not the area), a violation. Record the marker (value 1, limit 3).",
        hint: "thin = min(w, h) = min(1, 100) = 1. Area is the wrong metric: 100 would pass, 1 violates.",
      },
      "per-layer": {
        title: "Each shape uses its own layer's limit",
        prompt:
          "Measure P and Q — both are 4×4. P (M1, limit 3) must pass; Q (M2, limit 5) must violate with M2's own limit. Record only Q.",
        hint: "Same size, different layers: P thin 4 ≥ M1's 3 passes; Q thin 4 < M2's 5 violates, value 4 limit 5. Never apply one layer's limit to another layer's shape.",
      },
      "no-rule-skip": {
        title: "No rule, no marker",
        prompt:
          "R sits on M3, which has no min_width rule. Measure R (skipped) and S (violation), and record only S.",
        hint: "R's layer has no rule, so R is skipped even though its thin is 1. S (M1) thin 1 < 3 violates.",
      },
      "input-order": {
        title: "Marker order follows the shape list",
        prompt:
          "Record both markers in the matcher's order — the shape that comes first in the list first: Z, then Y. Z value 1, Y value 2, both limit 3.",
        hint: "Measure Z, record; then measure Y, record. Recording Y first fails the order check.",
      },
      "limit-flip": {
        title: "The limit flips verdicts",
        prompt:
          "On this instance the M1 limit is 5. Measure A, B and D, and record all three in input order: A value 4, B value 3, D value 1, all limit 5.",
        hint: "At limit 5, the thins 4, 3 and 1 are all under it. Raise the limit and more shapes break.",
      },
    },
  },

  fr: {
    starterButton: "Réinitialiser l'espace",
    idlePrompt:
      "Choisissez un défi et cliquez sur <strong>Start</strong>. Cliquez les formes sur la puce (ou utilisez leurs boutons) pour les mesurer, enregistrez les marqueurs — puis <strong>Check</strong>. Rien ne passe tant que vous ne l'avez pas fait vous-même : au chargement, au Start, depuis un préréglage ou depuis la révélation d'étude, aucun défi ne passe.",
    introBridge:
      "Le Lab 03 comparait des paires de formes pour l'espace. Ce lab regarde une seule forme à la fois : une région dont la plus petite étendue passe sous min_width.",
    handoffHook:
      "Vérifier chaque forme une à une est un travail manuel. Le Lab 05 le systématise avec des événements scanline, triés par position.",
    markerRef:
      "Le schéma de marqueur est le même que celui introduit au Lab 03 — réutilisé ici, jamais réenseigné.",
    starterNote:
      "<p><strong>Votre mission :</strong> {bridge}</p><p>Sur cette puce ({chipW}×{chipH}, formes {shapeList}) chaque couche garde sa propre limite min_width. Cliquez une forme : le mesureur affiche sa largeur, sa hauteur, thin = min(w, h) et le verdict face à la limite de sa propre couche. Quand le thin est sous la limite, enregistrez le marqueur — les défis vérifient <em>vos</em> marqueurs enregistrés, jamais un bouton qui exécute la correspondance à votre place. {markerRef}</p><p>{hook}</p>",
    buttons: {
      record: "Enregistrer le marqueur",
      clear: "Effacer les marqueurs",
      reset: "Revenir au départ",
      reveal: "Révéler la référence (étude)",
    },
    view: {
      yours: "vue : vos mesures et vos marqueurs",
      revealed: "vue : référence révélée (étude) — Revenir au départ pour effacer",
      dirty: "vue : la vue d'étude a été utilisée — Revenir au départ pour effacer",
    },
    metrics: {
      instance: "instance : {name} · puce {chipW}×{chipH} · {n} formes · couche du curseur {layer} (min_width {limit})",
      measurement: {
        none: "mesureur : (aucune forme pour l'instant — cliquez-en une)",
        violation: "mesureur : {id}/{layer} · {w}×{h} · thin {thin} < limite {limit} — VIOLATION (enregistrez-la)",
        pass: "mesureur : {id}/{layer} · {w}×{h} · thin {thin} ≥ limite {limit} — conforme (pas de marqueur)",
        skipped: "mesureur : {id}/{layer} · {w}×{h} · thin {thin} · la couche n'a pas de règle min_width — ignorée",
      },
      markers: "marqueurs enregistrés : {n} — {list}",
      markersNone: "marqueurs enregistrés : 0",
      goldenLine: "référence de cette instance (étude seulement — ne compte jamais) : {list}",
      view: "{view}",
      acted: "vos actions depuis Start : {acted}",
      actedYes: "oui",
      actedNo: "aucune pour l'instant",
      tip: "astuce : cliquez une forme sur la puce ou utilisez son bouton pour la mesurer · Enregistrer garde une forme en violation · les défis ne vérifient que votre propre travail",
      zoneNote:
        "canvas : carré en pointillés = le carré min_width à couvrir · hachures rouges = le manque · hachures grises = couche sans règle",
    },
    widgets: {
      limit: {
        title: "Compromis min_width — faites glisser la limite {layer}",
        slider: "limite",
        value: "min_width[{layer}] = {slider}",
        quick: "retour à {rule}",
        ruleLine: "limite de la règle {rule} : {count} marqueur(s) sur {layer} — {list}",
        sliderLine: "limite du curseur {slider} : {count} marqueur(s) sur {layer} — {list}",
        listNone: "aucun",
        badgeFlip: "badge en direct : {flips} — à la limite {slider}, {nPass}/{n} conformes sur {layer}",
        badgeSame: "badge en direct : aucune forme ne bascule entre {rule} et {slider} — {nPass}/{n} conformes sur {layer}",
        flipToPass: "{id} (thin {thin}) : violation à {rule} → conforme à {slider}",
        flipToViolation: "{id} (thin {thin}) : conforme à {rule} → violation à {slider}",
      },
      trace: {
        title: "Table de trace des formes — chaque forme dans l'ordre d'entrée",
        shape: "forme",
        layer: "couche",
        w: "w",
        h: "h",
        thin: "thin",
        limit: "limite",
        verdict: "verdict",
        verdicts: { violation: "VIOLATION", pass: "conforme", skipped: "ignorée" },
        limitNone: "—",
      },
      replay: {
        title: "Relecture de la correspondance — une forme à la fois",
        prev: "← Préc.",
        next: "Suiv. →",
        play: "Rejouer",
        step0: "étape 0/{n} : aucune forme traitée — marqueurs jusqu'ici : 0",
        step: "étape {k}/{n} : forme {id} — {what} — marqueurs jusqu'ici : {m}",
        whatViolation: "thin {thin} < {limit} → marqueur",
        whatPass: "thin {thin} ≥ {limit} → conforme",
        whatSkipped: "pas de règle sur {layer} → ignorée",
      },
      rules: {
        title: "Liste de contrôle des règles — la forme sous le mesureur",
        idle: "cliquez une forme pour lancer la liste de contrôle",
        badges: { RULE: "RÈGLE", THIN: "THIN", LIMIT: "LIMITE" },
        titles: {
          RULE: "la couche {layer} a une règle min_width",
          THIN: "thin = min({w}, {h}) = {thin}",
          LIMIT: "thin {thin} < limite {limit}",
          LIMIT_NONE: "pas de règle min_width — ignorée",
        },
        ok: "tient",
        bad: "échoue",
      },
      zone: {
        shortTag: "requiert {limit}×{limit}",
        noRuleTag: "pas de règle — ignorée",
      },
    },
    instances: {
      canonical: "puce canonique (du Lab 02)",
      equal: "piège de l'égalité",
      area: "piège de l'aire (1×100)",
      perlayer: "limites par couche",
      norule: "couche sans règle",
      order: "ordre d'entrée",
      limitflip: "variante limite 5",
    },
    challenges: {
      "measure-d": {
        title: "Mesurer D",
        prompt:
          "Cliquez la forme D (sur la puce ou avec son bouton). Le mesureur doit montrer que D fait 1 de large et 6 de haut, thin 1 sous la limite M1 de 3 — une violation.",
        hint: "D couvre x 18–19 et y 2–8 : w = 1, h = 6, thin = min(1, 6) = 1. 1 < 3, donc D viole.",
      },
      "measure-b-equality": {
        title: "Mesurer B — l'égalité passe",
        prompt:
          "Cliquez la forme B. Le mesureur doit montrer thin 3 face à la limite M1 de 3 — l'égalité PASSE, pas de marqueur.",
        hint: "B couvre x 11–15 et y 2–5 : w = 4, h = 3, thin = 3. La comparaison est stricte : 3 < 3 est faux.",
      },
      "record-d": {
        title: "Enregistrer le marqueur D",
        prompt:
          "Mesurez D, puis cliquez sur Enregistrer le marqueur. Votre liste doit contenir exactement un marqueur : D, valeur 1, limite 3.",
        hint: "Cliquez D, puis Enregistrer. Enregistrer une forme conforme ne fait rien.",
      },
      "golden-all-shapes": {
        title: "Mesurer les cinq formes",
        prompt:
          "Mesurez chaque forme — A, B, D, C, V — et n'enregistrez que la violation. Votre liste doit égaler la référence : un marqueur, D valeur 1 limite 3.",
        hint: "A thin 4, B thin 3, C thin 4 (limite M2 de 3), V thin 2 (limite VIA de 2) passent toutes ; seule D viole.",
      },
      "equal-limit": {
        title: "L'égalité passe, en dessous ça échoue",
        prompt:
          "Sur cette instance, mesurez E et F. E doit passer (thin 3 égale la limite 3) ; F doit violer (thin 2). N'enregistrez que F.",
        hint: "E fait 5×3 → thin 3 = limite → conforme. F fait 2×4 → thin 2 < 3 → violation, valeur 2.",
      },
      "area-pitfall": {
        title: "Thin, pas l'aire",
        prompt:
          "G fait 1 de large et 100 de haut — aire 100. Mesurez G : le mesureur doit montrer thin 1 (pas l'aire), une violation. Enregistrez le marqueur (valeur 1, limite 3).",
        hint: "thin = min(w, h) = min(1, 100) = 1. L'aire est la mauvaise métrique : 100 passerait, 1 viole.",
      },
      "per-layer": {
        title: "Chaque forme utilise la limite de sa propre couche",
        prompt:
          "Mesurez P et Q — toutes deux 4×4. P (M1, limite 3) doit passer ; Q (M2, limite 5) doit violer avec la limite propre à M2. N'enregistrez que Q.",
        hint: "Même taille, couches différentes : P thin 4 ≥ 3 de M1 passe ; Q thin 4 < 5 de M2 viole, valeur 4 limite 5. N'appliquez jamais la limite d'une couche à la forme d'une autre.",
      },
      "no-rule-skip": {
        title: "Pas de règle, pas de marqueur",
        prompt:
          "R est sur M3, qui n'a pas de règle min_width. Mesurez R (ignorée) et S (violation), et n'enregistrez que S.",
        hint: "La couche de R n'a pas de règle, donc R est ignorée même si son thin vaut 1. S (M1) thin 1 < 3 viole.",
      },
      "input-order": {
        title: "L'ordre des marqueurs suit la liste des formes",
        prompt:
          "Enregistrez les deux marqueurs dans l'ordre du matcher — la forme qui vient en premier dans la liste d'abord : Z, puis Y. Z valeur 1, Y valeur 2, limite 3 pour les deux.",
        hint: "Mesurez Z, enregistrez ; puis mesurez Y, enregistrez. Enregistrer Y d'abord fait échouer le contrôle d'ordre.",
      },
      "limit-flip": {
        title: "La limite fait basculer les verdicts",
        prompt:
          "Sur cette instance la limite M1 est 5. Mesurez A, B et D, et enregistrez les trois dans l'ordre d'entrée : A valeur 4, B valeur 3, D valeur 1, limite 5 pour toutes.",
        hint: "À la limite 5, les thin valent 4, 3 et 1 — tous dessous. Plus la limite monte, plus de formes cassent.",
      },
    },
  },
};
