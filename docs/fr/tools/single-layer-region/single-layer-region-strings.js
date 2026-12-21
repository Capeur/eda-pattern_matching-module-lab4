/**
 * single-layer-region-strings.js — French copy of the Lab 04 "Single-layer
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

export const DEFAULT_LANG = "fr";

export const STRINGS = {
  fr: {
    "starterButton": "Réinitialiser l'espace",
    "idlePrompt": "Choisissez un défi et cliquez sur <strong>Start</strong>. Cliquez les formes sur la puce (ou utilisez leurs boutons) pour les mesurer, enregistrez les marqueurs — puis <strong>Check</strong>. Rien ne passe tant que vous ne l'avez pas fait vous-même : au chargement, au Start, depuis un préréglage ou depuis la révélation d'étude, aucun défi ne passe.",
    "introBridge": "Le Lab 03 comparait des paires de formes pour l'espace. Ce lab regarde une seule forme à la fois : une région dont la plus petite étendue passe sous min_width.",
    "handoffHook": "Vérifier chaque forme une à une est un travail manuel. Le Lab 05 le systématise avec des événements scanline, triés par position.",
    "markerRef": "Le schéma de marqueur est le même que celui introduit au Lab 03 — réutilisé ici, jamais réenseigné.",
    "starterNote": "<p><strong>Votre mission :</strong> {bridge}</p><p>Sur cette puce ({chipW}×{chipH}, formes {shapeList}) chaque couche garde sa propre limite min_width. Cliquez une forme : le mesureur affiche sa largeur, sa hauteur, thin = min(w, h) et le verdict face à la limite de sa propre couche. Quand le thin est sous la limite, enregistrez le marqueur — les défis vérifient <em>vos</em> marqueurs enregistrés, jamais un bouton qui exécute la correspondance à votre place. {markerRef}</p><p>{hook}</p>",
    "buttons": {
      "record": "Enregistrer le marqueur",
      "clear": "Effacer les marqueurs",
      "reset": "Revenir au départ",
      "reveal": "Révéler la référence (étude)"
    },
    "view": {
      "yours": "vue : vos mesures et vos marqueurs",
      "revealed": "vue : référence révélée (étude) — Revenir au départ pour effacer",
      "dirty": "vue : la vue d'étude a été utilisée — Revenir au départ pour effacer"
    },
    "metrics": {
      "instance": "instance : {name} · puce {chipW}×{chipH} · {n} formes · couche du curseur {layer} (min_width {limit})",
      "measurement": {
        "none": "mesureur : (aucune forme pour l'instant — cliquez-en une)",
        "violation": "mesureur : {id}/{layer} · {w}×{h} · thin {thin} < limite {limit} — VIOLATION (enregistrez-la)",
        "pass": "mesureur : {id}/{layer} · {w}×{h} · thin {thin} ≥ limite {limit} — conforme (pas de marqueur)",
        "skipped": "mesureur : {id}/{layer} · {w}×{h} · thin {thin} · la couche n'a pas de règle min_width — ignorée"
      },
      "markers": "marqueurs enregistrés : {n} — {list}",
      "markersNone": "marqueurs enregistrés : 0",
      "goldenLine": "référence de cette instance (étude seulement — ne compte jamais) : {list}",
      "view": "{view}",
      "acted": "vos actions depuis Start : {acted}",
      "actedYes": "oui",
      "actedNo": "aucune pour l'instant",
      "tip": "astuce : cliquez une forme sur la puce ou utilisez son bouton pour la mesurer · Enregistrer garde une forme en violation · les défis ne vérifient que votre propre travail",
      "zoneNote": "canvas : carré en pointillés = le carré min_width à couvrir · hachures rouges = le manque · hachures grises = couche sans règle"
    },
    "widgets": {
      "limit": {
        "title": "Compromis min_width — faites glisser la limite {layer}",
        "slider": "limite",
        "value": "min_width[{layer}] = {slider}",
        "quick": "retour à {rule}",
        "ruleLine": "limite de la règle {rule} : {count} marqueur(s) sur {layer} — {list}",
        "sliderLine": "limite du curseur {slider} : {count} marqueur(s) sur {layer} — {list}",
        "listNone": "aucun",
        "badgeFlip": "badge en direct : {flips} — à la limite {slider}, {nPass}/{n} conformes sur {layer}",
        "badgeSame": "badge en direct : aucune forme ne bascule entre {rule} et {slider} — {nPass}/{n} conformes sur {layer}",
        "flipToPass": "{id} (thin {thin}) : violation à {rule} → conforme à {slider}",
        "flipToViolation": "{id} (thin {thin}) : conforme à {rule} → violation à {slider}"
      },
      "trace": {
        "title": "Table de trace des formes — chaque forme dans l'ordre d'entrée",
        "shape": "forme",
        "layer": "couche",
        "w": "w",
        "h": "h",
        "thin": "thin",
        "limit": "limite",
        "verdict": "verdict",
        "verdicts": {
          "violation": "VIOLATION",
          "pass": "conforme",
          "skipped": "ignorée"
        },
        "limitNone": "—"
      },
      "replay": {
        "title": "Relecture de la correspondance — une forme à la fois",
        "prev": "← Préc.",
        "next": "Suiv. →",
        "play": "Rejouer",
        "step0": "étape 0/{n} : aucune forme traitée — marqueurs jusqu'ici : 0",
        "step": "étape {k}/{n} : forme {id} — {what} — marqueurs jusqu'ici : {m}",
        "whatViolation": "thin {thin} < {limit} → marqueur",
        "whatPass": "thin {thin} ≥ {limit} → conforme",
        "whatSkipped": "pas de règle sur {layer} → ignorée"
      },
      "rules": {
        "title": "Liste de contrôle des règles — la forme sous le mesureur",
        "idle": "cliquez une forme pour lancer la liste de contrôle",
        "badges": {
          "RULE": "RÈGLE",
          "THIN": "THIN",
          "LIMIT": "LIMITE"
        },
        "titles": {
          "RULE": "la couche {layer} a une règle min_width",
          "THIN": "thin = min({w}, {h}) = {thin}",
          "LIMIT": "thin {thin} < limite {limit}",
          "LIMIT_NONE": "pas de règle min_width — ignorée"
        },
        "ok": "tient",
        "bad": "échoue"
      },
      "zone": {
        "shortTag": "requiert {limit}×{limit}",
        "noRuleTag": "pas de règle — ignorée"
      }
    },
    "instances": {
      "canonical": "puce canonique (du Lab 02)",
      "equal": "piège de l'égalité",
      "area": "piège de l'aire (1×100)",
      "perlayer": "limites par couche",
      "norule": "couche sans règle",
      "order": "ordre d'entrée",
      "limitflip": "variante limite 5"
    },
    "challenges": {
      "measure-d": {
        "title": "Mesurer D",
        "prompt": "Cliquez la forme D (sur la puce ou avec son bouton). Le mesureur doit montrer que D fait 1 de large et 6 de haut, thin 1 sous la limite M1 de 3 — une violation.",
        "hint": "D couvre x 18–19 et y 2–8 : w = 1, h = 6, thin = min(1, 6) = 1. 1 < 3, donc D viole."
      },
      "measure-b-equality": {
        "title": "Mesurer B — l'égalité passe",
        "prompt": "Cliquez la forme B. Le mesureur doit montrer thin 3 face à la limite M1 de 3 — l'égalité PASSE, pas de marqueur.",
        "hint": "B couvre x 11–15 et y 2–5 : w = 4, h = 3, thin = 3. La comparaison est stricte : 3 < 3 est faux."
      },
      "record-d": {
        "title": "Enregistrer le marqueur D",
        "prompt": "Mesurez D, puis cliquez sur Enregistrer le marqueur. Votre liste doit contenir exactement un marqueur : D, valeur 1, limite 3.",
        "hint": "Cliquez D, puis Enregistrer. Enregistrer une forme conforme ne fait rien."
      },
      "golden-all-shapes": {
        "title": "Mesurer les cinq formes",
        "prompt": "Mesurez chaque forme — A, B, D, C, V — et n'enregistrez que la violation. Votre liste doit égaler la référence : un marqueur, D valeur 1 limite 3.",
        "hint": "A thin 4, B thin 3, C thin 4 (limite M2 de 3), V thin 2 (limite VIA de 2) passent toutes ; seule D viole."
      },
      "equal-limit": {
        "title": "L'égalité passe, en dessous ça échoue",
        "prompt": "Sur cette instance, mesurez E et F. E doit passer (thin 3 égale la limite 3) ; F doit violer (thin 2). N'enregistrez que F.",
        "hint": "E fait 5×3 → thin 3 = limite → conforme. F fait 2×4 → thin 2 < 3 → violation, valeur 2."
      },
      "area-pitfall": {
        "title": "Thin, pas l'aire",
        "prompt": "G fait 1 de large et 100 de haut — aire 100. Mesurez G : le mesureur doit montrer thin 1 (pas l'aire), une violation. Enregistrez le marqueur (valeur 1, limite 3).",
        "hint": "thin = min(w, h) = min(1, 100) = 1. L'aire est la mauvaise métrique : 100 passerait, 1 viole."
      },
      "per-layer": {
        "title": "Chaque forme utilise la limite de sa propre couche",
        "prompt": "Mesurez P et Q — toutes deux 4×4. P (M1, limite 3) doit passer ; Q (M2, limite 5) doit violer avec la limite propre à M2. N'enregistrez que Q.",
        "hint": "Même taille, couches différentes : P thin 4 ≥ 3 de M1 passe ; Q thin 4 < 5 de M2 viole, valeur 4 limite 5. N'appliquez jamais la limite d'une couche à la forme d'une autre."
      },
      "no-rule-skip": {
        "title": "Pas de règle, pas de marqueur",
        "prompt": "R est sur M3, qui n'a pas de règle min_width. Mesurez R (ignorée) et S (violation), et n'enregistrez que S.",
        "hint": "La couche de R n'a pas de règle, donc R est ignorée même si son thin vaut 1. S (M1) thin 1 < 3 viole."
      },
      "input-order": {
        "title": "L'ordre des marqueurs suit la liste des formes",
        "prompt": "Enregistrez les deux marqueurs dans l'ordre du matcher — la forme qui vient en premier dans la liste d'abord : Z, puis Y. Z valeur 1, Y valeur 2, limite 3 pour les deux.",
        "hint": "Mesurez Z, enregistrez ; puis mesurez Y, enregistrez. Enregistrer Y d'abord fait échouer le contrôle d'ordre."
      },
      "limit-flip": {
        "title": "La limite fait basculer les verdicts",
        "prompt": "Sur cette instance la limite M1 est 5. Mesurez A, B et D, et enregistrez les trois dans l'ordre d'entrée : A valeur 4, B valeur 3, D valeur 1, limite 5 pour toutes.",
        "hint": "À la limite 5, les thin valent 4, 3 et 1 — tous dessous. Plus la limite monte, plus de formes cassent."
      }
    }
  }
};
