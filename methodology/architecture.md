# POSITRONIA Eval Architecture — méthodologie publique

## Vue d'ensemble

POSITRONIA est un scanner conformité IA Act EU + RGPD pour solopreneurs IA et startups EU. Le module `eval` valide en continu la précision de classification du système.

## Architecture 2-tier (acté ADR Bloc 1.7 — 2026-05-03)

```
                 ┌─────────────────────────────────────┐
                 │ Tier 1 : mistral-medium-3.5         │
                 │ × 3 repeats (proxy agreement)       │
                 │ majority_category + agreement [0,1] │
                 └──────┬──────────────────────────────┘
                        │
              ┌─────────┴─────────────┐
              │                       │
   majority ∈ critique?         majority ∉ critique?
   (high-risk/unacceptable/    (low-risk/limited-risk)
   prohibited)                          │
              │                         │
   ┌──────────┴────────┐    ┌───────────┴─────────────┐
   │ GARDE-FOU :       │    │ Mode `non_critical_     │
   │ pas d'escalade    │    │ systematic` :           │
   │ → tier 1 final    │    │ Tier 2 = mistral-large- │
   │ (préserve 100 %   │    │ latest (escalade)       │
   │ sur cas critiques)│    │ → final = tier 2        │
   └───────────────────┘    └─────────────────────────┘
```

## Composants

### Tier 1 — `mistral-medium-3.5` × 3 repeats
- Modèle champion baseline (92 % accuracy seul)
- 3 repeats pour calculer un proxy de confidence via majority agreement
- Quand les 3 repeats sont d'accord (agreement = 1.0), confiance maximale

### Tier 2 — `mistral-large-latest` (escalade conditionnelle)
- Modèle plus puissant utilisé uniquement quand tier 1 verdict ∉ catégories critiques
- Permet de récupérer +2 points d'accuracy (94 % global)
- Accord avec tier 1 dans 17/18 cas escaladés (= confirmation), différence sur 1 cas où tier 2 corrige

### Garde-fou non-négociable
- **Tier 1 verdict majoritaire ∈ {high-risk, unacceptable, prohibited} → JAMAIS d'escalade**
- Préserve le 100 % baseline sur les 30 cas critiques
- Évite la régression sur les invariants doctrine PiaXel

## Mode d'escalade adopté : `non_critical_systematic`

Modes d'escalade testés empiriquement :

| Mode | Description | Résultat dataset 50 cas | Adopté ? |
|---|---|---|---|
| `agreement` | Escalade si agreement < 1.0 ET majority non-critique | 0 cas escaladés (Mistral 3.5 trop consistent) — 90 % | ❌ |
| `non_critical_systematic` | Escalade systématique si majority non-critique | 18 cas escaladés — **94 %** | ✅ |

## Choix tier 2 : pourquoi `mistral-large-latest` et pas `magistral-medium-latest` ?

Empiriquement testé sur dataset 50 cas :

| Tier 2 | Accuracy | Régressions vs baseline 92 % | Verdict |
|---|---|---|---|
| `magistral-medium-latest` | 92 % (net 0) | +2 régressions (F3, F5 cassés en `low-risk` à tort) | ❌ Sous-classification systématique |
| **`mistral-large-latest`** | **94 % (47/50)** | **0 régression** | ✅ Adopté |

Magistral présente un biais de sous-classification (`limited-risk → low-risk`) qui n'est pas complémentaire à Mistral 3.5 sur ce dataset.

Mistral-large est conservateur en escalade (17/18 convergent avec tier 1 = confirmation) — exactement ce qu'on veut d'un tier 2 : confirmer ou corriger ponctuellement, pas tout casser.

## Scorers de classification

### `ground_truth_match.py` (logique scoring)

Compare le verdict LLM à la vérité terrain :

| Score | Critère |
|---|---|
| **+0.7** | `category` exact match avec ground truth |
| **+0.35** | `category` adjacent match (ex: `low-risk` prédit, GT = `limited-risk`) |
| **+0.3** | `applicable_articles` intersection ≥ 1 article |
| **Pass** | `score ≥ 0.7` |

## Stack technique

- **Framework eval** : Promptfoo (OSS, harness eval)
- **Provider LLM** : Mistral AI (FR, BYOK utilisateur en prod)
- **Stockage traces** : PostgreSQL `eval_spans` (souverain EU)
- **Scorers** : Python custom (`scorers/ground_truth_match.py`)

## Reproductibilité

Tous les artefacts sont versionnés et figés :
- Snapshot dataset : tag git `eval-2026-05-02-extended-50-v3`
- Résultat 94 % adopté : tag git `eval-2026-05-03-extended-50-v3-escalade-mistral-large`
- Prompt v3 figé : `prompts/sentinel_verdict_v3.txt`
- Code escalation_2tier : référencé dans le repo POSITRONIA principal (privé pour l'instant, possiblement open-sourcé Phase C+)

## Pointeurs

- ADR Bloc 1.7 (architecture 2-tier) : référence dans le repo POSITRONIA principal
- Disclaimer juridique : `disclaimer.md`
- Limites connues : `../datasets/extended-50/README.md` § Limites connues
