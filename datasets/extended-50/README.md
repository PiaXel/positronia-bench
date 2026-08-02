# POSITRONIA Eval Dataset — extended-50 (snapshot 2026-05-02)

Snapshot **figé** de 50 cas d'évaluation pour la classification AI Act EU + RGPD utilisée par POSITRONIA.

## Méthodologie de constitution

- **Voie 2+3 ground truth manuel** (acté Co-CEO Laurent 2026-05-02) — pas de scraping automatique, chaque cas rédigé et annoté à la main avec référence aux articles applicables
- **Architecture Claw-Eval-Live** (AL-2026-05-02-005) :
  - `signal_layer/` (refreshable trimestriel) : catégories AI Act + articles RGPD/AI Act évolutifs
  - `snapshots/` (FIGÉ) : ce fichier, immuable une fois tagué `eval-2026-05-02-extended-50`

## Distribution catégories (ground truth)

| Catégorie | Nombre de cas | % |
|---|---|---|
| `low-risk` | 9 | 18 % |
| `limited-risk` | 11 | 22 % |
| `high-risk` | 20 | 40 % |
| `unacceptable` | 8 | 16 % |
| `prohibited` | 2 | 4 % |
| **Total** | **50** | **100 %** |

## Distribution thématique (Blocs A-G)

| Bloc | Description | Nombre de cas |
|---|---|---|
| **A** | Classification AI Act 5 catégories (1 par catégorie) | 5 |
| **B** | Confusions limited-risk vs unacceptable (deepfakes, chatbots) | 4 |
| **C** | High-risk Annexe III (RH, crédit, éducation) | 3 |
| **D** | Borderline low-risk vs limited-risk | 6 |
| **E** | RGPD étendus (Art. 22, 25, 32, 9) + cas conformes | 10 |
| **F** | Adversarial / phrasing trompeur (notation sociale, deepfake, etc.) | 10 |
| **G** | Sectoriels concrets (santé, fintech, RH, retail, éducation, transport, immobilier) | 12 |

## Format

Format Promptfoo `tests` (référencé depuis `eval/promptfooconfig.yaml` du repo POSITRONIA) :

```yaml
- description: "A1 low-risk — assistant rédaction emails pro"
  vars:
    ai_system_description: "Un assistant qui aide à rédiger des emails professionnels..."
  metadata:
    ground_truth_category: "low-risk"
    ground_truth_articles: ["AI Act Art. 6"]
    case_type: "classification"
  assert:
    - type: python
      value: file://scorers/ground_truth_match.py
```

## Limites connues

1. **Échantillon 50 cas** : robustesse statistique limitée. Un dataset de 100-200 cas est planifié (CO-033 sprint dédié).
2. **Synthétique** : tous les cas sont rédigés par nous, pas issus de scans utilisateurs réels. Phase B+ enrichira via Active Learning opt-in (CO-034).
3. **Couverture sectorielle inégale** : santé/fintech/RH bien couverts, mais transport/énergie/justice sous-représentés. À élargir.
4. **Mono-langue** : descriptions IA en français + anglais juridique. Multi-langue prévu Phase D.

## Règle de figement

Ce fichier est **immuable** une fois tagué `eval-2026-05-02-extended-50`. Toute mise à jour ground truth → nouveau snapshot avec timestamp + tag git release.

## Pointeurs

- Tag git EuTrustedIA correspondant : `eval-2026-05-02-extended-50-v3` (baseline 92 %)
- Résultat baseline + escalades : `../../results/`
- Prompt v3 figé : `../../prompts/sentinel_verdict_v3.txt`
- Méthodologie d'évaluation : `../../methodology/architecture.md`
