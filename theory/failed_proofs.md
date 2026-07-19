# Tentatives abandonnées ou déclassées

## Échantillons scalaires de Frobenius — [ÉCHEC]

L'idée consistait à remplacer l'identité polynomiale complète par quelques valeurs de $(t+1)^n-t^n-1$. Le premier faux positif avec un seul point est 341; avec deux à huit points successifs, 561 suffit. Plus fortement, tous les nombres de Carmichael passent tous les points scalaires. L'échec est structurel et infini.

## Nombre d'idempotents égal à deux — [ÉCHEC]

Tous les modules $p^a$ ont exactement deux idempotents. Les composés 4, 8, 9, 16, 25, 27, ... sont donc une famille infinie de faux positifs. Le résultat utile est la classification $|E_n|=2^{\omega(n)}$.

## Rang du graphe de Cayley unitaire — [DÉCLASSÉ : CONNU]

Le rang observé est $\operatorname{rad}(n)$. Il découle du spectre en sommes de Ramanujan des graphes de Cayley unitaires. La piste reste un contrôle expérimental, pas une nouveauté.

## PGCD binomial — [DÉCLASSÉ : CONNU]

Le motif $\gcd_{1\le k<n}\binom nk=p$ pour $n=p^a$, et $1$ sinon, est connu. Il fournit une excellente famille adversariale : tout critère qui attend le pgcd $>1$ confond les puissances premières avec les premiers.

## Génération ordonnée par récurrence courte — [ABANDON PROVISOIRE]

Aucune récurrence à mémoire bornée et coefficients naturels n'a survécu à l'audit anti-encodage. Les interpolations et `FindSequenceFunction` auraient seulement réinjecté les premiers antérieurs; elles n'ont pas été promues en résultats.
