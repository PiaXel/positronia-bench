#!/usr/bin/env python3
"""Sépare le snapshot 125 en train / validation / test — 60 / 20 / 20.

POURQUOI CE DÉCOUPAGE EXISTE
Sous 100 cas, il n'a pas de sens : les mêmes exemples servent à calibrer les invites
ET à mesurer, et le score publié est un score de *fit*, pas de généralisation. C'est
exactement ce que le référentiel EUDAI reproche aux plateformes qui publient une
accuracy sans dire sur quoi elle est mesurée. Le palier de 125 cas existe pour rendre
cette séparation possible — pas pour faire un plus gros chiffre.

DÉTERMINISTE PAR CONSTRUCTION
Aucun tirage aléatoire : l'appartenance d'un cas à un lot est dérivée du SHA-256 de sa
description. Rejouer ce script sur le même snapshot redonne exactement les mêmes lots,
sur n'importe quelle machine et sans graine à transmettre. Un split non reproductible
rendrait toute comparaison entre deux mesures ininterprétable.

STRATIFIÉ PAR CATÉGORIE
Le découpage est fait catégorie par catégorie, pour qu'aucun lot ne se retrouve sans
`prohibited` (2 cas seulement) ou saturé de `low-risk`. Un lot de test qui ne
contiendrait pas les cas rares mesurerait autre chose que ce qu'on croit.
"""

from __future__ import annotations

import hashlib
import sys
from collections import defaultdict
from pathlib import Path

import yaml

SPLITS = (("train", 0.60), ("validation", 0.20), ("test", 0.20))


def bucket(description: str) -> float:
    """Position stable dans [0, 1), dérivée de la description du cas."""
    digest = hashlib.sha256(description.encode("utf-8")).hexdigest()
    return int(digest[:8], 16) / 0xFFFFFFFF


def main() -> int:
    snapshot = Path(sys.argv[1])
    out_dir = snapshot.parent
    cases = yaml.safe_load(snapshot.read_text(encoding="utf-8"))

    by_category: dict[str, list] = defaultdict(list)
    for case in cases:
        by_category[case["metadata"]["ground_truth_category"]].append(case)

    assigned: dict[str, list] = {name: [] for name, _ in SPLITS}

    for category, group in sorted(by_category.items()):
        # Tri par position stable : deux cas de même catégorie tombent toujours dans
        # le même ordre, donc toujours dans le même lot.
        ordered = sorted(group, key=lambda c: bucket(c["description"]))
        total = len(ordered)
        start = 0
        for index, (name, share) in enumerate(SPLITS):
            # Le dernier lot ramasse le reste : la somme fait toujours `total`,
            # aucun cas ne peut disparaître dans un arrondi.
            end = total if index == len(SPLITS) - 1 else start + round(total * share)
            assigned[name].extend(ordered[start:end])
            start = end

    written = 0
    for name, _ in SPLITS:
        group = assigned[name]
        written += len(group)
        target = out_dir / f"{name}.yaml"
        header = (
            f"# Lot « {name} » — dérivé de {snapshot.name}, découpage déterministe 60/20/20.\n"
            f"# {len(group)} cas. NE PAS ÉDITER À LA MAIN : régénérer avec\n"
            f"#   python3 tools/split_snapshot.py datasets/extended-125/{snapshot.name}\n"
            + (
                "#\n# ⚠️ LOT DE TEST — il ne doit servir QU'À la mesure finale publiée.\n"
                "# L'utiliser pour calibrer une invite invaliderait le chiffre qu'il produit.\n"
                if name == "test"
                else ""
            )
            + "\n"
        )
        target.write_text(
            header + yaml.safe_dump(group, allow_unicode=True, sort_keys=False),
            encoding="utf-8",
        )
        counts = defaultdict(int)
        for case in group:
            counts[case["metadata"]["ground_truth_category"]] += 1
        print(f"{name:11s} : {len(group):3d} cas · {dict(sorted(counts.items()))}")

    # Fail-loud : un cas perdu dans un arrondi fausserait toute mesure ultérieure.
    if written != len(cases):
        print(f"❌ {written} cas répartis pour {len(cases)} en entrée", file=sys.stderr)
        return 1

    print(f"\n✅ {written}/{len(cases)} cas répartis, aucun perdu")
    return 0


if __name__ == "__main__":
    sys.exit(main())
