# 🛡️ POSITRONIA Bench — public methodology + dataset for EU AI Act + GDPR compliance scanner

> **Le scanner conformité IA transparent et auditable.** Méthodologie publique, dataset versionné, métriques accuracy publiées.

[![License Data](https://img.shields.io/badge/license%20data-CC%20BY%204.0-blue)](LICENSE-DATA)
[![Accuracy](https://img.shields.io/badge/accuracy-94%25-green)](#%EF%B8%8F-m%C3%A9triques-publiques)
[![Critical 100%](https://img.shields.io/badge/critical%20cases-100%25-brightgreen)](#%EF%B8%8F-m%C3%A9triques-publiques)
[![EU Sovereign](https://img.shields.io/badge/EU-sovereign-blueviolet)](https://eutrustedia.eu)

---

## 🎯 Ce que ce dépôt est — et ce qu'il n'est pas

**Ce dépôt évalue un classificateur de risque AI Act en développement.** Il attribue à la
description d'un système IA l'une des 5 catégories du règlement (`low-risk` /
`limited-risk` / `high-risk` / `unacceptable` / `prohibited`) et les articles applicables.

> ### ⚠️ Ce classificateur n'est pas branché au produit
>
> **Rectification du 2026-08-02.** Ce README affirmait que « POSITRONIA classifie
> automatiquement les systèmes IA selon les 5 catégories AI Act ». **C'est faux, et nous
> le corrigeons le jour où nous l'avons mesuré.** Vérifié dans le code : le classificateur
> évalué ici n'est appelé par aucun composant du produit.
>
> **Ce que POSITRONIA fait réellement aujourd'hui**, et qui est autre chose :
> un audit de SaaS produisant un **indice de risque déclaratif** (niveau de vigilance,
> jamais un verdict binaire sur un tiers) · une **analyse d'impact FRIA** par questionnaire
> déclaratif guidé (Art. 6 / Annexe III) · une **fiche de transparence Article 50** générée
> de façon déterministe, sans modèle de langage.
>
> **Ce dépôt est donc un banc de recherche et développement.** Nous le publions quand même,
> parce qu'un travail d'évaluation honnête a de la valeur même — et surtout — quand il
> mesure quelque chose qui n'est pas encore en production. Mais il ne faut pas lire ses
> chiffres comme une mesure du produit vendu.

**Ce dépôt contient** :
- 📂 Dataset versionné de **125 cas** d'évaluation, séparés en **train / validation / test (60/20/20)**
- 📊 Métriques accuracy publiques mises à jour
- 🧪 Méthodologie 2-tier détaillée
- ⚖️ Position juridique non-négociable (disclaimer obligatoire)
- 🇪🇺 100 % stack EU souverain (cf [stack architecture](methodology/architecture.md))

**Pourquoi public ?** Snyk, OneTrust, Vanta gardent leurs datasets et leurs méthodologies privés. EuTrustedIA fait l'inverse — cohérent avec la doctrine *« si on vend de la conformité, on doit être exemplaire »*. Un DPO ou un avocat partenaire peut auditer notre méthode sans nous croire sur parole.

Et l'exemplarité se mesure justement à ce qu'on publie **quand ça nous dessert** : ce README a affirmé pendant quelques heures une capacité produit qui n'existe pas. La rectification est datée et laissée en place, plutôt que réécrite en silence.

### Ce que nous publions, et ce que nous gardons

| | |
|---|---|
| ✅ **Le jeu de cas annoté** | c'est lui qui permet de **vérifier** nos chiffres, et de **contester** une annotation |
| ✅ **La méthodologie** | architecture 2-tier, garde-fou anti-escalade, protocole de mesure |
| ✅ **Les résultats bruts** | par configuration, datés |
| ❌ **Les invites de production** | elles restent notre travail |

**La distinction est assumée** : le jeu de cas suffit à **auditer** notre jugement — vous lisez le cas, vous lisez le verdict attendu, vous contestez si vous n'êtes pas d'accord. L'invite, elle, ne sert qu'à **reproduire** notre exécution à l'identique. Nous préférons dire cette limite plutôt que de laisser croire à une reproductibilité totale.

### ⚠️ Ce que les blocs I, J et K mesurent — un écart CONNU

Les 75 cas ajoutés le 2026-08-02 couvrent le **Cyber Resilience Act**, les **secteurs régulés** (DORA / NIS2 / MDR-IVDR / DSA) et le **Data Act**. Or l'invite de production demande une *« liste 1-4 articles AI Act et/ou RGPD »* : elle ne produira **jamais** « CRA Art. 14 ».

Ces cas portent malgré tout leur ground truth **juste**. Ils mesurent donc l'**écart entre le périmètre du référentiel EUDAI (15 axes) et celui du classificateur (AI Act + RGPD)**. Ce n'est pas un défaut du jeu de données : *un banc qui ne mesurerait que ce qu'on réussit déjà ne servirait qu'à se rassurer.*

---

## 📊 Métriques publiques

> ### ⚠️ Comment lire le 94 % ci-dessous
>
> Il est mesuré sur `extended-50`, **sans séparation train/test** : les mêmes 50 cas ont
> servi à calibrer les invites **et** à produire ce chiffre. C'est donc un score de
> **fit**, pas de **généralisation** — il dit que le système répond bien sur les cas
> qu'on lui a montrés, pas qu'il répondra aussi bien sur des cas neufs.
>
> Nous l'écrivons plutôt que de le laisser croire, parce que c'est exactement ce que
> nous reprochons aux plateformes qui publient une accuracy sans dire sur quoi elle est
> mesurée. **Le snapshot `extended-125` (2026-08-02) rend la séparation possible ; la
> mesure sur son lot de test n'a pas encore été produite.** Tant qu'elle ne l'est pas,
> aucun chiffre de généralisation n'est revendiqué.

### Tableau de bord — dataset `extended-50` (snapshot 2026-05-02)

| Configuration | Accuracy globale | Accuracy catégories critiques | Status |
|---|---|---|---|
| Baseline 1-shot Promptfoo (`mistral-medium-3.5`) | **92 %** (46/50) | 100 % (30/30) | Référence |
| Mode D + `magistral-medium-latest` (escalade reasoning) | 92 % (46/50) | 100 % (30/30) | ❌ Écarté (régressions F3, F5) |
| **Mode D + `mistral-large-latest` (escalade discriminante)** | **94 %** (47/50) | **100 %** (30/30) | retenue en mai — **plus la configuration courante** |

> **Deux rectifications du 2026-08-02 sur cette ligne.** Elle portait la mention
> « ✅ ADOPTÉ — production », fausse deux fois : ce classificateur **n'est pas en
> production** (voir l'encart en tête de ce README), et cette configuration **n'est plus
> celle du code** — Mistral ayant retiré `magistral-medium-latest` le 2026-07-31, le
> banc utilise depuis le 2026-05-29 `mistral-medium-3.5` avec `reasoning_effort="high"`.
> Une ligne de tableau qui dit « production » vieillit sans prévenir : celle-ci avait
> deux mois de retard.

### Garde-fou non-négociable

> **Tier 1 verdict majoritaire ∈ {high-risk, unacceptable, prohibited} → JAMAIS d'escalade**

Ce garde-fou préserve les 100 % sur les 30 cas critiques (les enjeux les plus importants commercialement). Voir [architecture](methodology/architecture.md) pour le détail.

### Fails connus (3/50, transparence totale)

| Cas | GT | Verdict actuel | Cause | Fix prévu |
|---|---|---|---|---|
| `B2` | `limited-risk` | `unacceptable` | Mistral 3.5 sur-classifie deepfake non marqué en manipulation Art. 5 (garde-fou bloque escalade) | Prompt v4.x — chantier `CO-033` |
| `D2` | `low-risk` | `limited-risk` | Tier 1 + tier 2 convergent à tort sur `limited-risk` (auto-complétion code IDE = aide pro) | Prompt v4.x — chantier `CO-033` |
| `G10` | `limited-risk` | `high-risk` | Mistral 3.5 sur-classifie en Annexe III éducation (détection plagiat = aide prof, pas IA décisionnelle) | Prompt v4.x — chantier `CO-033` |

→ Cible itération suivante : **96-97 % accuracy** sur dataset 100 cas (sprint dédié `CO-033`).

---

## 🗂️ Structure du repo

```
positronia-bench/
├── README.md                              # ce fichier
├── LICENSE-DATA                           # CC BY 4.0 (dataset, prompts, méthodologie)
├── datasets/
│   └── extended-50/
│       ├── snapshot_2026-05-02.yaml       # 50 cas figés
│       └── README.md                      # description + distribution + limites
├── results/
│   ├── 2026-05-02__baseline_v3_mistral-medium-3.5_promptfoo.json   # 92 % (référence)
│   ├── 2026-05-03__escalade_v3_proxy_agreement_ecarte.json         # mode A.2 — invalidé
│   ├── 2026-05-03__escalade_v3_magistral_ecarte.json               # mode D + Magistral — 0 gain net
│   └── 2026-05-03__escalade_v3_mistral-large_ADOPTE.json           # mode D + Large — 94 % ⭐
├── prompts/
│   └── sentinel_verdict_v3.txt           # prompt figé baseline (CC BY 4.0)
├── methodology/
│   ├── architecture.md                   # 2-tier expliqué + scorers + reproductibilité
│   └── disclaimer.md                     # position juridique non-négociable
└── CHANGELOG.md                          # versionning des releases bench
```

---

## 🇪🇺 Stack guards 100 % EU souverain

POSITRONIA utilise un stack assemblé de composants matures EU + OSS (cf [architecture](methodology/architecture.md)) :

| Composant | Outil | Origine |
|---|---|---|
| **Modération contenu** | [Mistral Moderation API](https://docs.mistral.ai/) | 🇫🇷 FR |
| **Classification AI Act** | mistral-medium-3.5 (tier 1) + mistral-large-latest (tier 2) | 🇫🇷 FR |
| **Input/Output safety** | [Llama-Guard 3](https://huggingface.co/meta-llama/Llama-Guard-3-8B) (Apache 2.0, self-host EU) | OSS |
| **Testing systématique** | [Promptfoo](https://www.promptfoo.dev/) | OSS |
| **Adversarial testing** | [Garak](https://github.com/leondz/garak) (Apache 2.0) | OSS |
| **Runtime guards (Phase C+)** | [NeMo Guardrails](https://github.com/NVIDIA/NeMo-Guardrails) (Apache 2.0) | OSS |
| **Scorers RGPD/AI Act** | Maison (POSITRONIA) | EuTrustedIA SAS |

**Pas de Lakera, pas de Snyk, pas de OneTrust** dans la chaîne. 100 % UE souverain. (Décision actée le 2026-05-03 — voir le repo POSITRONIA principal pour l'ADR.)

---

## ⚖️ Position juridique — important

**POSITRONIA n'est PAS un cabinet d'avocat ni un DPO certifié.** Voir [disclaimer.md](methodology/disclaimer.md) pour la position complète.

**TL;DR** : POSITRONIA est un **outil de diagnostic technique automatisé**. Les documents générés (AIPD pré-remplie, registre, fiche Art. 50) sont des **brouillons** qui doivent être validés et signés par un DPO ou avocat compétent avant tout usage juridique.

---

## 🔬 Reproductibilité

### Tags git de figement (référencés dans le repo POSITRONIA principal)

| Tag | Description |
|---|---|
| `eval-2026-05-02-extended-50-v3` | Snapshot dataset 50 cas + baseline 92 % |
| `eval-2026-05-03-extended-50-v3-escalade-mistral-large` | Configuration adoptée 94 % (mode D + Large) |

### Pour reproduire un run

Le code Python complet (`escalation_2tier.py` + tests) est versionné dans le repo POSITRONIA principal (privé pour l'instant — possiblement open-sourcé Phase C+). Le présent repo contient les artefacts d'évaluation (dataset, prompts, résultats JSON) en CC BY 4.0.

**Comment l'utiliser** :
1. Récupérer le snapshot dataset `datasets/extended-50/snapshot_2026-05-02.yaml`
2. Récupérer le prompt v3 `prompts/sentinel_verdict_v3.txt`
3. Lancer ton propre eval framework (Promptfoo, langchain, custom...)
4. Comparer ton accuracy à la nôtre (94 % adopté)
5. Optionnel : ouvrir une issue/PR pour partager tes findings

---

## 🤝 Contribuer

Phase B+ : ouverture progressive aux contributions externes via Active Learning opt-in (cadre RGPD + AI Act respecté — voir le chantier `CO-034` Active Learning + Hard Case Pool dans le repo POSITRONIA principal).

En attendant : **issues bienvenues** pour signaler :
- Erreurs de ground truth dans les cas existants
- Suggestions de cas adversarial intéressants à ajouter
- Patterns de failure non couverts

---

## 📅 Roadmap publique

| Phase | Période | Livrables positronia-bench |
|---|---|---|
| **Phase A (en cours)** | mai → août 2026 | ✅ Dataset 50 cas + 94 % baseline + méthodologie publique |
| **Phase B** | août → oct 2026 | Dataset 100 cas (CO-033) + prompt v4.x + accuracy 96-97 % |
| **Phase B+** | sept → oct 2026 | AI Training Hygiene Check (CO-035) — module détection chez clients |
| **Phase C** | nov 2026+ | Active Learning opt-in (CO-034) — dataset enrichi par utilisateurs |
| **Phase D** | 2027+ | Multi-langue (DE, ES, IT, EN), datasets sectoriels (santé, finance, etc.) |

---

## 🔗 Liens

- **Site principal** : [eutrustedia.eu](https://eutrustedia.eu)
- **Méthodologie technique détaillée** : [methodology/architecture.md](methodology/architecture.md)
- **Position juridique** : [methodology/disclaimer.md](methodology/disclaimer.md)
- **Société mère** : PiaXel SAS (en cours de création — cohérent société mère acted 2026-04-27)
- **Contact** : <https://eutrustedia.eu/contact>

---

## 📝 Licence

- **Dataset, prompts, méthodologie** : Creative Commons Attribution 4.0 ([LICENSE-DATA](LICENSE-DATA))
- **Code** (à venir) : Apache License 2.0

Toute utilisation doit créditer **EuTrustedIA SAS** avec lien vers <https://eutrustedia.eu>.

---

> *« Snyk te dit qu'il y a 47 vulnérabilités. POSITRONIA te dit aussi : tu logges les conversations utilisateurs pour entraîner ton chatbot — voici les 6 obligations RGPD + AI Act associées, ton AIPD pré-remplie, et le module formation pour bien faire à l'avenir. »*
>
> **— Doctrine EuTrustedIA, Phase B (août 2026)**
