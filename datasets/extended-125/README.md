# `extended-125` — snapshot du 2026-08-02

125 cas d'évaluation, dont les **50 du snapshot `extended-50`** repris à l'identique.

| Bloc | Cas | Objet |
|---|---|---|
| A–G | 50 | classification AI Act, Art. 50, RGPD, adversarial, sectoriels *(figés le 2026-05-02)* |
| **H** | 15 | **Art. 50 — le rôle avant l'alinéa** |
| **I** | 25 | **Cyber Resilience Act — suis-je fabricant ?** |
| **J** | 20 | **Secteurs régulés — DORA / NIS2 / MDR-IVDR / DSA** |
| **K** | 15 | **Data Act — portabilité et anti-verrouillage** |

## Les trois lots

`train.yaml` (75) · `validation.yaml` (25) · `test.yaml` (25) — générés par
`tools/split_snapshot.py`, **déterministes** et **stratifiés par catégorie**.

> ⚠️ **`test.yaml` ne sert QU'À la mesure finale publiée.** L'utiliser pour calibrer une
> invite invaliderait le seul chiffre qu'il sert à produire.

## Pourquoi le bloc H existe

La faute *« l'Art. 50(3) vise le fournisseur »* — il vise le **déployeur** — a été commise
**trois fois le 2026-08-02** : dans le Livre Blanc EUDAI, dans un article de blog publié,
et dans une phrase écrite le jour même pour corriger les deux premières.

Aucun cas de test ne la couvrait. **Un seul l'aurait attrapée avant nous.**

## Ce que les blocs I, J et K mesurent

Un **écart de couverture connu**. L'invite de production demande une *« liste 1-4 articles
AI Act et/ou RGPD »* : elle ne produira jamais « CRA Art. 14 » ni « Data Act Art. 13 ».
Ces cas portent malgré tout leur ground truth juste — ils mesurent la distance entre le
périmètre du référentiel EUDAI (15 axes) et celui du classificateur (AI Act + RGPD).
