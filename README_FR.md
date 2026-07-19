# Marche multiplicative modulo n

Ce dépôt contient les sources et contrôles exacts du projet consacré à la marche obtenue en multipliant successivement par des résidus uniformes modulo `n`.

> **Release corrective avec lacune de source.** Les fichiers exacts `theory/jordan_form.tex` et `theory/absorption_distribution.tex`, inclus par le rapport historique de 22 pages, sont absents de toutes les archives inspectées. Ils n'ont pas été reconstruits depuis le PDF. Les calculs finis peuvent être reproduits, mais le manuscrit historique ne peut pas être recompilé intégralement depuis cette arborescence.

## Non-claims

- Aucun générateur exact, naturel et efficace de tous les nombres premiers n'est revendiqué.
- Aucune absence d'antériorité n'est revendiquée pour les résultats dont la nouveauté n'a pas été vérifiée.
- Un balayage fini ne remplace pas une preuve générale.
- Le PDF historique est un asset immuable de release, pas une source.
- La CI corrective n'annonce pas une exécution de Wolfram Engine.

## Reproduction

```bash
python3 -m pip install -r requirements.txt
python3 scripts/verify_manifest.py
python3 scripts/verify_claims.py
python3 tests/test_source_gap.py
python3 verification/python_crosscheck.py
python3 verification/jordan_absorption_crosscheck.py
python3 tests/test_deterministic_certificate.py
python3 scripts/verify_manifest.py
```

Les certificats scientifiques excluent temps d'exécution, chemins absolus et versions volatiles. La télémétrie optionnelle est séparée.
