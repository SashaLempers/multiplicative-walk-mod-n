# Cartographie ciblée de l'existant

## Statut et portée

Cette cartographie sert à empêcher les fausses annonces de nouveauté. Elle n'est pas une revue exhaustive de toute la théorie des nombres premiers. Les références ont été choisies pour auditer les familles effectivement explorées dans ce projet.

| Famille | Réalisation réelle | Information encodée / coût | Limite pour la mission |
|---|---|---|---|
| Formules de Mills | Une constante $A$ existe avec $\lfloor A^{3^n}\rfloor$ premier. | La détermination effective de la constante dépend de premiers antérieurs et de résultats sur les intervalles courts. | Génération existentielle, pas un mécanisme non circulaire efficace. |
| Formules de Willans / Wilson | Expressions finies pour $p_n$ utilisant Wilson, planchers et sommes. | Le test de Wilson est exact mais coûteux; les planchers agrègent un indicateur de primalité. | Forme fermée sans gain algorithmique. |
| Polynômes à valeurs premières | Certains polynômes prennent souvent des valeurs premières; aucune polynôme non constant entier ne donne uniquement des premiers sur tous les entiers. | Phénomène de valeurs, non énumération exacte ordonnée. | Les sorties composées persistent; interpolation interdite. |
| Représentations diophantiennes | L'ensemble des premiers est projection de l'ensemble positif d'un polynôme explicite. | Théorème d'existence / représentation logique, énorme dimension et recherche existentielle. | Exact mais non générateur naturel et non efficace. |
| Critères binomiaux / Frobenius | $n$ premier ssi $(X+1)^n=X^n+1$ dans $(\mathbb Z/n\mathbb Z)[X]$. | Tous les coefficients intermédiaires doivent s'annuler; AKS réduit le travail par une identité modulo un polynôme. | Déjà classique; les évaluations scalaires ont des Carmichael comme faux positifs. |
| Tests de Fermat, Euler, Lucas | Tests rapides avec témoins et pseudo-premiers. | Structure des groupes d'unités; exactitude seulement après conditions supplémentaires. | Les pseudo-premiers et Carmichael réfutent les versions universelles naïves. |
| Graphes de Cayley unitaires | Spectre donné par des sommes de Ramanujan; rang relié à $\operatorname{rad}(n)$. | Utilise la relation d'inversibilité modulo $n$. | Structure élégante mais spectre connu et critère de primalité non nouveau. |
| Graphes de diviseurs de zéro | Un anneau est traduit en graphe via $xy=0$. | L'absence de sommets non nuls équivaut pratiquement à être un domaine. | Proche d'une tautologie de corps; littérature abondante. |
| Matrices de Pascal / Lucas | Rangs et zéros modulaires contrôlés par les chiffres en base $p$. | Valuations $p$-adiques et factorisation du module. | Risque de reformulation directe des théorèmes de Lucas/Kummer. |
| Ordres multiplicatifs | Les unités de $\mathbb F_p$ forment un groupe cyclique. | Trouver les unités et leurs ordres peut déjà coûter cher; d'autres modules ont un groupe cyclique. | Faux positifs $2,4,p^a,2p^a$ pour la seule cyclicité. |
| Idempotents | Le nombre d'idempotents de $\mathbb Z/n\mathbb Z$ vaut $2^{\omega(n)}$. | Décomposition CRT; ne voit pas les exposants. | Toutes les puissances premières composées imitent les premiers. |
| Dynamique modulaire | Les graphes fonctionnels se décomposent par CRT. | Invariants riches, mais généralement déterminés par la factorisation. | Bon terrain pour identités structurelles, mauvais pour une génération efficace. |
| Fonctions génératrices / produits eulériens | Les premiers sont les facteurs atomiques des produits eulériens. | L'information première est souvent déjà dans les coefficients ou le produit. | Circularité fréquente; singularités difficiles à exploiter exactement. |
| Zéros de fonctions $L$ | Les formules explicites relient zéros et distribution des premiers. | Localisation globale/asymptotique; calcul analytique de haute précision. | Pas de générateur exact simple sans travail comparable. |
| Partitions / formes modulaires | Des identités exactes récentes détectent les indices premiers. | Structure modulaire réelle, mais calcul des coefficients et antériorité récente. | Piste féconde, mais pas une nouveauté à réannoncer. |

## Liste noire opérationnelle

Sont exclus comme résultats principaux : interpolation sur une liste de premiers; constante qui encode la suite; fonction plancher construite à partir d'un indicateur; recherche du prochain entier satisfaisant `PrimeQ`; série dont les coefficients sont l'indicatrice des premiers; test scalaire de Fermat présenté comme exact; Wilson présenté comme algorithme efficace; matrice dont les entrées sont elles-mêmes `PrimeQ`; simple comptage des diviseurs déguisé sans nouvelle structure; ajustement statistique sans preuve; revendication de nouveauté fondée sur une seule recherche lexicale.

## Requêtes d'antériorité pour le résultat principal

Les recherches effectuées ont combiné les expressions suivantes, en anglais et en français : `matrix multiplication modulo n number of solutions ab=c rank tau(n)`, `sum of multiplication maps modulo n matrix`, `multiplicative monoid Z/nZ characteristic polynomial`, `d phi(n/d) eigenvalues matrix`, `Smith normal form multiplication table modulo n`, `regular representation multiplicative monoid Z/nZ spectrum`. Aucun résultat exactement équivalent au théorème principal n'a été identifié dans les sources effectivement examinées. Ce constat est étiqueté **[NOUVEAUTÉ NON VÉRIFIÉE]**, non comme une preuve d'absence d'antériorité.
