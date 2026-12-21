# Exemples — Lab 04 : région monocouche (largeur)

**Objectif.** Étant donné des rectangles sur des couches nommées et une règle `min_width` par couche, juger **chaque forme seule** : une région dont la plus petite étendue `min(w, h)` est inférieure au `min_width` de sa couche produit un **marqueur de largeur**. Le Lab 03 comparait des paires de formes pour l'espace ; ce lab ne regarde qu'UNE forme seule — il n'y a pas de paires ici. Sur la puce canonique (`examples/tiny_patterns.json`, introduite au Lab 02 — comme vous l'avez vu là, chaque rectangle a quatre arêtes), la réponse est exactement **un** marqueur : sur **D**, valeur **1**, limite **3**. Le marqueur utilise le même schéma que les marqueurs d'espace du Lab 03 (`{type, layer, shapes, value, limit}`) — référencé ici en une phrase, jamais réenseigné.

Tout ce qui suit est produit par le vérificateur ; lancez-le vous-même :

```bash
python3 examples/width_check.py --show        # every table, with full detail
python3 examples/width_check.py --vs-node     # + 0-DELTA parity vs the JS core
```

## API (ce qu'il faut implémenter)

```python
def width(s) -> int:
    """w = s['x1'] - s['x0']."""

def height(s) -> int:
    """h = s['y1'] - s['y0']."""

def thin(s) -> int:
    """Region thinness: min(width(s), height(s)) — NOT the area."""

def match_width(shapes, min_width, layer=None) -> list[dict]:
    """All width markers (see the exact rules below); layer=None means all layers."""
```

Les formes sont des dictionnaires `{"id", "layer", "x0", "y0", "x1", "y1"}` (coordonnées entières — le vérificateur rejette les entrées non entières). `min_width` associe un nom de couche à une limite, par ex. `{"M1": 3, "M2": 3, "VIA": 2}`. Vérifiez votre fichier avec `python3 examples/width_check.py --impl my_impl.py` ; les fonctions manquantes sont signalées `SKIP`.

## Les règles exactes

1. **Une forme à la fois.** La largeur est une propriété intrinsèque par forme ; aucune paire n'existe ici.
2. **thin = min(w, h)**, avec `w = x1 - x0` et `h = y1 - y0`. **Pas l'aire** : une forme 1×100 a une aire de 100 mais un thin de 1, et enfreint.
3. **Recherche de la limite par couche.** `limit = min_width[shape["layer"]]` ; une forme n'est **jamais** jugée par la limite d'une autre couche.
4. **Pas de règle, pas de marqueur.** Une forme dont la couche n'a pas d'entrée `min_width` est ignorée.
5. **Comparaison stricte.** Un marqueur n'est produit que lorsque `thin < limit` ; `thin == limit` **est conforme** (B canonique : thin 3 contre le 3 de M1 ; V : thin 2 contre le 2 de VIA).
6. **Schéma du marqueur.** `{"type": "width", "layer": layer, "shapes": [id], "value": thin, "limit": limit}` — le même schéma de marqueur que les marqueurs d'espace du Lab 03.
7. **Ordre des formes en entrée.** Les marqueurs sont émis dans l'ordre des formes en entrée ; un filtre `layer` optionnel restreint l'exécution à une couche. Pas de départage : l'ordre est exactement l'ordre d'entrée.
8. **Coordonnées entières.** L'entrée non entière est rejetée d'emblée (l'instance canonique ne contient que des entiers, ce qui garde les jumeaux Python et JS à valeur égale).

## Pseudocode

```text
match_width(shapes, min_width, layer=None):
    markers = []
    for s in shapes, in input order:              # one shape at a time; no pairs
        if layer is not None and s.layer != layer: continue   # optional layer filter
        limit = min_width[s.layer]                # the shape's OWN layer limit
        if limit is missing: continue             # no rule -> skipped
        thin = min(s.x1 - s.x0, s.y1 - s.y0)      # NOT the area
        if thin < limit:                          # strict: thin == limit passes
            markers.append({type: "width", layer: s.layer,
                            shapes: [s.id], value: thin, limit: limit})
    return markers                                # input shape order; no tie-break
```

## Tables de référence (copiées de `python3 examples/width_check.py --show` et `--json`)

Puce canonique (`tiny_patterns.json`) : A M1 (2,2)-(10,6) · B M1 (11,2)-(15,5) · D M1 (18,2)-(19,8) ·
C M2 (4,8)-(14,12) · V VIA (5,3)-(7,5) ; `min_width` {M1: 3, M2: 3, VIA: 2}.

Mesures par forme (la table de trace, issue de `width_check.py --json` → `measurements`) :

| Forme | Couche | w | h | thin = min(w,h) | limite | verdict |
|---|---|---|---|---|---|---|
| A | M1 | 8 | 4 | 4 | 3 | conforme |
| B | M1 | 4 | 3 | 3 | 3 | conforme (égalité) |
| D | M1 | 1 | 6 | 1 | 3 | **violation** |
| C | M2 | 10 | 4 | 4 | 3 | conforme |
| V | VIA | 2 | 2 | 2 | 2 | conforme (égalité) |

| Table | Attendu | Pourquoi |
|---|---|---|
| `match/canonical_all` | exactement 1 marqueur `{type: width, layer: M1, shapes: [D], value: 1, limit: 3}` | seule D enfreint (vérificateur `func/thin_D`) |
| `match/canonical_m1` | même unique marqueur D | filtre de couche M1 |
| `match/canonical_m2` | `[]` | C (M2) thin 4 ≥ 3 |
| `match/canonical_via` | `[]` | V (VIA) thin 2 == 2 : l'égalité est conforme |
| `match/canonical_reversed` | même unique marqueur D | l'entrée inversée ne change rien (règle par forme) |
| `match/p1_equal_limit` | 1 marqueur `[F]` valeur **2** limite 3 | E thin 3 == 3 est conforme (strict `<`) ; F thin 2 < 3 est signalé |
| `match/p2_area_pitfall` | 1 marqueur `[G]` valeur **1** | G fait 1×100 : une aire de 100 passerait, thin 1 enfreint |
| `match/p3_per_layer` | 1 marqueur `[Q]` valeur 2 limite 3 | P (VIA, thin 2 == 2 de VIA) est conforme ; Q (M1) est jugé par le 3 de M1, jamais par celui de VIA |
| `match/p4_no_rule` | `[]` | R est sur M3 (sans règle) : ignoré, bien que thin 1 enfreindrait toute limite |
| `match/p5_input_order` | 2 marqueurs `[Z]` v1 puis `[Y]` v2 | l'ordre de la liste = ordre des formes en entrée |
| `match/p5_reversed` | 2 marqueurs `[Y]` v2 puis `[Z]` v1 | l'entrée inversée inverse la liste |
| `match/p6_wide_flat` | 1 marqueur `[W]` valeur 2 | w 10, h 2 → thin 2 (détecte les implémentations qui ne regardent que w) |
| `match/p7_tall_thin` | 1 marqueur `[T]` valeur 2 | w 2, h 10 → thin 2 (détecte les implémentations qui ne regardent que h) |

Tables de fonctions (`func/*`) : width A 8 · B 4 · D 1 · C 10 · V 2 · G 1 · W 10 · T 2 ; height A 4 ·
B 3 · D 6 · C 4 · V 2 · G 100 · W 2 · T 10 ; thin = min des deux par forme (G : min(1, 100) = 1 —
l'aire 100 est la mauvaise métrique).

Fichiers d'exemples supplémentaires (chacun inverse exactement une idée ; tous dans `examples/`) :

| Fichier | Idée | Résultat du vérificateur |
|---|---|---|
| `ex_equal_limit.json` | thin == limit est conforme | 1 marqueur `[F]` valeur 2 limite 3 (E thin 3 == 3 est conforme) |
| `ex_area_pitfall.json` | l'aire est la mauvaise métrique | 1 marqueur `[G]` valeur 1 (1×100, aire 100) |
| `ex_per_layer.json` | la limite de sa propre couche uniquement | 1 marqueur `[Q]` valeur 4 limite **5** (P sur M1 est conforme 4 ≥ 3 bien qu'il échouerait à la 5 de M2) |
| `ex_no_rule.json` | couche sans règle ignorée | 1 marqueur `[S]` valeur 1 (R sur M3 ignoré) |
| `ex_input_order.json` | ordre des formes en entrée | 2 marqueurs `[Z]` v1, `[Y]` v2 |
| `ex_limit_flip.json` | la limite inverse les verdicts | min_width M1 = 5 → 3 marqueurs `[A]` v4, `[B]` v3, `[D]` v1 (ordre d'entrée) |

Le compromis min_width (l'idée du curseur), formes canoniques, depuis `sweep/limit_sweep`
(M2 reste 3, VIA reste 2) :

| min_width.M1 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| marqueurs | 0 | 1 | 1 | 2 | 3 | 3 | 3 | 3 | 3 | 3 |

(Les thin de M1 sont A 4, B 3, D 1 : une forme enfreint exactement lorsque son thin < la limite. C et V ne sont jamais signalés dans cette plage.)

## À essayer

```bash
# full self-check with every table in detail
python3 examples/width_check.py --show

# check your own implementation (SKIP = function not written yet)
python3 examples/width_check.py --impl my_impl.py

# 0-DELTA parity with the browser lab's JavaScript core (node required)
python3 examples/width_check.py --vs-node

# the lesson-animator pattern-scene data file (Stage 5b --data input)
python3 examples/width_check.py --json > /tmp/pattern-data.json
python3 examples/width_check.py --json --data examples/ex_limit_flip.json

# proof the tables bite: each wrong/ file must FAIL (exit code 1)
python3 examples/width_check.py --impl examples/wrong/wrong_area_metric.py
python3 examples/width_check.py --impl examples/wrong/wrong_constant_answer.py
```

La galerie `examples/wrong/` — chaque fichier enfreint exactement une règle et le vérificateur la détecte
(comptes FAIL mesurés en lançant `--impl` sur chaque fichier) :

| Fichier erroné | Défaut | Détecté par (mesuré) |
|---|---|---|
| `wrong_area_metric.py` | thin = aire (w×h) | 16 tables match + 8 `func/thin_*` + `limit_sweep` + quiz q1, q2, q4–q7 (31 FAIL) |
| `wrong_equal_fails.py` | `thin <= limit` produit des marqueurs | `canonical_all/m1/via/reversed`, `p1_equal_limit`, `p3_per_layer`, `ex_equal_limit`, `limit_sweep`, quiz q1, q2 (10 FAIL) |
| `wrong_cross_layer_limit.py` | chaque forme jugée par la limite de M1 | `canonical_all/via/reversed`, `p3_per_layer`, `p4_no_rule`, `ex_per_layer`, `ex_no_rule`, `limit_sweep`, quiz q1, q2, q7, q8 (12 FAIL) |
| `wrong_no_rule_flags.py` | couche sans règle traitée comme limite 999 | `p4_no_rule`, `ex_no_rule`, quiz q8 (3 FAIL) |
| `wrong_input_order.py` | marqueurs triés par identifiant de forme | `p5_input_order`, `ex_input_order` (2 FAIL) |
| `wrong_constant_answer.py` | réponse dorée mémorisée, entrées ignorées | toutes les tables non canoniques : 8 sondes + 6 exemples + `canonical_m2/via` + `limit_sweep` + quiz q7, q8 (19 FAIL) ; passe `canonical_all` par construction — c'est le piège |
| `wrong_uses_width_only.py` | thin = w uniquement | `p6_wide_flat`, `ex_limit_flip`, `func/thin_A/B/C/W`, `limit_sweep`, quiz q5 (8 FAIL) ; passe les tables canoniques parce que le w de D == thin == 1 — c'est le piège |
| `wrong_mutates_input.py` | trie/réécrit les formes de l'appelant | le contrôle d'intégrité de l'entrée sur 7 tables match (`canonical_*`, `p5_input_order`, `ex_input_order`) — un contrôle qui change l'état n'est pas un contrôle |

## Invites de départ (demandez *pourquoi*)

- Expliquez en une phrase pourquoi D (1×6) produit un marqueur alors que B (4×3) n'en produit pas.
- Pourquoi `ex_area_pitfall.json` signale-t-il une forme dont l'aire est 100 ?
- Pourquoi B est-il conforme à thin 3 exactement contre une limite 3 — et que changerait une comparaison `<=` ?
- Sur `ex_per_layer.json`, pourquoi P (thin 4) est-il sûr sur M1 mais Q (thin 4) est-il signalé sur M2 ?
- Que devient une forme sur une couche sans règle `min_width` — et pourquoi est-il plus sûr de l'ignorer que de deviner une limite ?
- Sur `ex_limit_flip.json`, quelles formes enfreignent à min_width 3, à 4, et à 5 ? Pourquoi ?

## Lab suivant

Vérifier chaque forme une par une est un travail manuel — le Lab 05 le systématise avec des événements
scanline enter/leave triés par x.
