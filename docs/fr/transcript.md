# Région mono-couche (largeur)

**Module id:** module01-05-single-layer-region
**Lab:** single-layer-region
**Tracks:** A (implémentation) · B (lab dans le navigateur)

## Slide 1 — Une forme seule

Le Lab 03 comparait des paires de formes pour l'espace. Ce lab examine une forme seule. Quel thin est trop petit ? Une région unique peut enfreindre une règle à elle seule. Une mauvaise forme peut faire échouer une puce entière. À la fin, vous saurez mesurer le thin et lire les marqueurs de largeur.

## Slide 2 — La même puce

C'est la même puce que dans le Lab 02 et le Lab 03. Cinq rectangles sont posés sur trois couches. A, B et D sont sur M1. C est sur M2, et V est un via. Chaque couche garde sa propre couleur, donc les couches sont faciles à distinguer. Aucune paire n'est formée dans ce lab.

## Slide 3 — La règle de largeur

Chaque couche peut avoir une règle de largeur minimale. On l'appelle min_width. Sur M1, la largeur minimale est trois. Sur M2, elle est aussi trois. Sur la couche via, elle est deux. Une forme trop thin enfreint la règle.

## Slide 4 — Largeur et hauteur

Chaque rectangle a une largeur et une hauteur. La largeur est son extension horizontale. La hauteur est son extension verticale. Un carré a une largeur et une hauteur égales. Une règle de largeur doit regarder les deux nombres. Une forme est mesurée à la fois.

## Slide 5 — Pause et devinez

Regardez D sur M1. D fait un de large et six de haut. La limite sur M1 est trois. Pause et devinez : D est-il trop thin pour M1 ?

## Slide 6 — Oui : D est trop thin

Oui. D est trop thin. Sa largeur est un, et un est en dessous de trois. L'œil peut rater une forme thin sur une puce chargée. Mais juger une forme à l'œil n'est pas une méthode. Il nous faut une règle qui mesure chaque forme de la même façon.

## Slide 7 — Mesurer une forme

Prenez une forme à la fois. Soustrayez son côté gauche de son côté droit. Cette différence est la largeur. Soustrayez son côté bas de son côté haut. Cette différence est la hauteur. Pour D, la largeur est un et la hauteur est six.

## Slide 8 — Le thin d'une forme

Prenez maintenant le plus petit des deux nombres. Ce plus petit nombre s'appelle le thin de la forme. Le thin de D est un. C'est la largeur ici, car un est plus petit que six. Un long ruban est thin, aussi long soit-il. Le thin est une propriété de la forme seule.

## Slide 9 — Pas l'aire

N'utilisez pas l'aire. L'aire multiplie la largeur par la hauteur. Une forme large d'un et haute de cent a une aire de cent. Pourtant, son thin vaut seulement un. L'aire grandit vite quand une forme s'allonge. Une grande aire peut cacher une forme très thin.

## Slide 10 — Pause et devinez

Voici une forme large de quatre et haute de quatre. Son aire est seize. Pause et devinez : quel est son thin ?

## Slide 11 — Quatre

Quatre. La largeur est quatre et la hauteur est quatre. Le plus petit des deux est quatre. Donc le thin est quatre. L'aire de seize était une diversion.

## Slide 12 — La comparaison

Voici la comparaison qui décide de tout. Une forme enfreint la règle seulement quand son thin est plus petit que la limite. Si le thin est plus grand, la forme est conforme. Une seule comparaison est faite par forme. La limite vient de la couche de la forme.

## Slide 13 — Strictement plus petit

La comparaison est stricte. Seul un thin plus petit enfreint la règle. Un thin exactement égal à la limite est conforme. L'égalité n'est pas une violation. Gardez cette rigueur à l'esprit pour la suite.

## Slide 14 — B est conforme par égalité

Regardez B sur M1. B fait quatre de large et trois de haut. Le thin de B est trois. La limite sur M1 est trois. B se situe exactement à la limite. Trois égale trois, donc B est conforme.

## Slide 15 — V est conforme par égalité

Le via V fait deux de large et deux de haut. Le thin de V est deux. La limite sur la couche via est deux. Deux égale deux, donc V est conforme aussi.

## Slide 16 — Pause et devinez

Regardez A sur M1. A fait huit de large et quatre de haut. Pause et devinez : A enfreint-il la règle de largeur ?

## Slide 17 — Non : A est conforme

Non. Le thin de A est quatre, et quatre est au-dessus de trois. Donc A est conforme. Aucun marqueur n'apparaît pour A. La limite elle-même mérite maintenant un regard de plus près. Chaque forme est jugée par la limite de sa propre couche.

## Slide 18 — La limite de votre propre couche

C est sur M2. Le thin de C est quatre. La limite sur M2 est trois. Quatre est au-dessus de trois, donc C est conforme. Une limite de M2 n'est jamais appliquée à une forme sur M1.

## Slide 19 — Même forme, deux verdicts

Deux formes identiques peuvent avoir des verdicts différents. Même largeur, même hauteur, même aire. Une forme de quatre par quatre est conforme sur M1, où la limite est trois. La toute même forme échoue sur M2 quand la limite de M2 est cinq. Seule la couche propre à la forme décide.

## Slide 20 — Pas de règle, pas de marqueur

Certaines couches n'ont aucune règle de largeur. Une forme sur une telle couche est ignorée. Elle n'a ni mesure ni marqueur. Pas de règle veut dire pas de vérification. Sur notre puce, chaque couche a une règle.

## Slide 21 — Le marqueur

Quand une forme enfreint la règle, le matcher enregistre un marqueur. Le marqueur a la même forme que les marqueurs d'espace du Lab 03. Il nomme le type, qui est width. Il nomme la couche et la forme unique. Il enregistre le thin et la limite. Une forme en infraction donne un marqueur.

## Slide 22 — Un marqueur sur cette puce

Les formes sont vérifiées dans l'ordre où elles sont listées. Sur notre puce, exactement une forme enfreint la règle. Donc exactement un marqueur apparaît. Il nomme D, avec thin un et limite trois. Aucune autre forme n'a de marqueur. Ce marqueur unique est le résultat attendu par notre vérificateur.

## Slide 23 — Pause et devinez

Augmentez maintenant la limite sur M1 à cinq. Pensez à chaque forme de M1. Pause et devinez : combien de marqueurs M1 obtient-il ?

## Slide 24 — Trois marqueurs

Trois. Les trois formes sur M1 enfreignent à cinq. A enfreint aussi, car quatre est en dessous de cinq. B enfreint aussi, car trois est en dessous de cinq. D enfreint encore, car un est en dessous de cinq. Cela fait trois marqueurs au total.

## Slide 25 — Baissez-la encore

Baissez la limite à trois, et seule D enfreint. À une limite d'un, même D est conforme. La limite décide à quel point la vérification est stricte. Augmentez-la, et plus de formes enfreignent. Baissez-la, et certaines formes sont de nouveau conformes.

## Slide 26 — À vous : le lab navigateur

C'est à votre tour dans le lab navigateur. Cliquez une forme et lisez sa largeur et sa hauteur. La mesure apparaît dès que vous cliquez. Le badge de verdict vous dit conforme ou violation. Essayez D d'abord, puis B. Essayez ensuite C sur M2.

## Slide 27 — À vous : le curseur et la table

Faites glisser le curseur min_width et observez les verdicts basculer. La table de trace liste chaque forme dans l'ordre d'entrée. Chaque ligne montre la largeur, la hauteur, le thin, la limite et le verdict. Observez une ligne basculer quand la limite bouge.

## Slide 28 — À vous : la piste Python

Sur la piste Python, appelez la fonction match_width. Vérifiez qu'exactement un marqueur revient. Il doit nommer D, avec thin un et limite trois. Le vérificateur recalcule chaque réponse à partir des formes. Les mêmes règles s'appliquent dans les deux pistes.

## Slide 29 — Retenez

Retenez. Le thin est le plus petit de la largeur et de la hauteur, pas l'aire. Un marqueur n'apparaît que quand le thin est en dessous de la limite. L'égalité est conforme. Chaque forme utilise la limite de sa propre couche. Une couche sans règle est ignorée.

## Slide 30 — Ce qui vient ensuite

Vérifier chaque forme une par une est un travail manuel. Le Lab 05 le systématise avec des événements scanline, triés par position. La méthode change, pas les règles. Suivant : le balayage scanline.
