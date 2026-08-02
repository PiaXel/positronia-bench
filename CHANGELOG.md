# Changelog — POSITRONIA Bench

Format basé sur [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/).

## [Unreleased]

### 2026-08-02 (rectification) — ce README décrivait une capacité produit qui n'existe pas

Publié le matin, corrigé l'après-midi, le jour même où la mesure l'a révélé.

- **« POSITRONIA classifie automatiquement les systèmes IA selon les 5 catégories AI
  Act »** — **faux**. Vérifié dans le code : le classificateur évalué ici n'est appelé par
  aucun composant du produit. Ce que POSITRONIA fait réellement est autre chose : un
  **indice de risque déclaratif** sur audit de SaaS, une **FRIA par questionnaire guidé**,
  et une **fiche Article 50 générée de façon déterministe**, sans modèle de langage.
- **« ✅ ADOPTÉ — production »** sur la configuration `mistral-large` — **faux deux fois** :
  ce classificateur n'est pas en production, et cette configuration n'est plus celle du
  code depuis le 2026-05-29 (Mistral a retiré `magistral-medium-latest` le 2026-07-31,
  remplacé par `mistral-medium-3.5` + `reasoning_effort="high"`). *Une ligne de tableau
  qui dit « production » vieillit sans prévenir : celle-ci avait deux mois de retard.*
- **Requalification** : ce dépôt est un **banc de recherche et développement**. Nous le
  publions quand même — un travail d'évaluation honnête garde sa valeur quand il mesure
  quelque chose qui n'est pas encore en production, à condition de le dire.

Les rectifications sont **datées et laissées en place**, pas réécrites en silence.
L'exemplarité se mesure à ce qu'on publie quand ça nous dessert.

### 2026-08-02 — 125 cas, et la séparation train/test enfin possible

- **`datasets/extended-125/snapshot_2026-08-02.yaml`** — 125 cas. Les 50 du snapshot
  du 2026-05-02 sont repris **à l'identique** (règle de figement : on ajoute, on ne
  réécrit pas), plus **75 cas neufs** :
  - **Bloc H (15)** — **Art. 50 : le rôle avant l'alinéa.** Ce bloc existe parce que la
    faute « le 50(3) vise le fournisseur » a été commise **trois fois le 2026-08-02** —
    dans le Livre Blanc, dans un article de blog, et dans une phrase écrite pour
    corriger les deux autres. **Aucun cas de test ne la couvrait.** Un seul l'aurait
    attrapée avant nous.
  - **Bloc I (25)** — **Cyber Resilience Act** : le déclencheur (l'utilisateur
    installe-t-il quelque chose ?), le service distant qui entre dans le périmètre avec
    le produit, la gratuité qui n'exonère pas, le croisement CRA + RGPD sur un même
    incident, et les cas **hors périmètre** — qui méritent d'être dits.
  - **Bloc J (20)** — **secteurs régulés** : DORA, NIS2, MDR-IVDR, DSA. Là où l'arbre
    s'arrête et le dit.
  - **Bloc K (15)** — **Data Act** : portabilité, clause de sortie, verrouillage subi.
    Posture invariable : le porteur est **bénéficiaire de droits**, pas débiteur
    d'obligations.
- **Séparation train / validation / test — 60 / 20 / 20** (`tools/split_snapshot.py`).
  **C'est la raison d'être du palier 125** : sous 100 cas, les mêmes exemples servent à
  calibrer les invites et à mesurer, et le chiffre publié est un score de *fit*.
  Découpage **déterministe** (dérivé du SHA-256 de chaque description, aucun tirage
  aléatoire, aucune graine à transmettre) et **stratifié par catégorie** — sans quoi un
  lot de test pourrait ne contenir aucun cas rare et mesurer autre chose que ce qu'on
  croit. Vérifié : 125/125 cas répartis, **0 recouvrement** entre lots, rejeu identique.
- **README** — deux cadrages ajoutés, tous deux inconfortables et tous deux nécessaires :
  le **94 % actuel est un score de fit** (mesuré sans séparation, il dit que le système
  répond bien sur ce qu'on lui a montré) ; et les **blocs I, J, K mesurent un écart
  connu** — l'invite de production ne demande que des articles « AI Act et/ou RGPD »,
  elle ne produira jamais « CRA Art. 14 ». *Un banc qui ne mesurerait que ce qu'on
  réussit déjà ne servirait qu'à se rassurer.*
- **Périmètre de publication précisé** : le jeu de cas, la méthodologie et les résultats
  sont publiables — ils suffisent à **auditer** un verdict. Les **invites restent
  privées** : elles ne servent qu'à **reproduire** l'exécution. La limite est dite
  plutôt que masquée.

## [v0.1.0-bench-2026-05-03] — 2026-05-03

### 🎉 Première publication POSITRONIA Bench

#### Added
- Dataset `extended-50` (snapshot figé 2026-05-02, 50 cas couvrant 5 catégories AI Act + Blocs A-G)
- Prompt v3 figé (`sentinel_verdict_v3.txt`)
- 4 fichiers de résultats JSON (transparence totale, y compris configurations écartées) :
  - Baseline 1-shot Promptfoo (`mistral-medium-3.5`) — **92 %**
  - Mode A.2 proxy agreement (écarté)
  - Mode D + `magistral-medium-latest` (écarté — biais sous-classification)
  - **Mode D + `mistral-large-latest` (adopté) — 94 %**
- Méthodologie publique (`methodology/architecture.md`) — architecture 2-tier détaillée + scorers + reproductibilité
- Disclaimer juridique non-négociable (`methodology/disclaimer.md`)
- Licence dataset CC BY 4.0 (`LICENSE-DATA`)
- README vitrine avec métriques publiques + fails connus + roadmap

#### Tags git de référence (repo POSITRONIA principal)
- `eval-2026-05-02-extended-50-v3` — baseline 92 %
- `eval-2026-05-03-extended-50-v3-escalade-mistral-large` — configuration adoptée 94 %

#### Doctrine
- **Cohérent doctrine "auto-démontrable" PiaXel** : méthodologie + dataset + accuracy publics et auditables
- **Différenciateur stratégique** vs concurrents opaques (Snyk, OneTrust, Vanta, Lakera)
- **Réserve commerciale** : code Python complet (`escalation_2tier.py` + tests) dans le repo POSITRONIA principal (privé pour l'instant, possiblement open-sourcé Phase C+)
