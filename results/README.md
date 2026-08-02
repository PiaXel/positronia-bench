# Résultats d'évaluation

## Le nom « Sentinel » dans ces fichiers

Ces mesures datent de **mai 2026**, quand le produit s'appelait **Sentinel**. Il s'appelle
aujourd'hui **POSITRONIA**. Nous n'avons pas réécrit ces exports : **une mesure datée se
lit avec le nom qu'elle portait**. Les réécrire reviendrait à retoucher un résultat après
coup — précisément ce que notre registre d'audit existe pour rendre impossible.

## Ce qui a été retiré de ces exports, et pourquoi

L'export brut de Promptfoo embarquait le **prompt système de production**, répété une fois
par cas évalué — **408 occurrences** dans le seul fichier de baseline.

Nous publions le jeu de cas, la méthodologie et les verdicts ; **pas nos invites**. Elles
ont donc été retirées de ces fichiers, ainsi que la configuration d'exécution. Ce qui
reste — identifiant du cas, description, ground truth, verdict rendu, score — suffit à
**vérifier** nos chiffres et à **contester** une annotation.

Ce qui n'est plus possible sans les invites : **rejouer** notre exécution à l'identique.
Nous préférons dire cette limite plutôt que de laisser croire à une reproductibilité
totale.
