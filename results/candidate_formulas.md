# Vingt directions candidates

Les notes sont des priorités de recherche, non des probabilités objectives. Chaque direction est auditée contre la circularité.

## C01 — Opérateur moyen du monoïde multiplicatif

1. **Objet exact.** $K_n=\\sum_{a\\bmod n}T_a$, $T_ae_b=e_{ab}$
2. **Mécanisme pressenti.** La stratification par $\gcd(b,n)$ comprime exactement la table de multiplication.
3. **Résultat proche.** Représentations de monoïdes finis; aucune formule identique retrouvée.
4. **Risque de circularité.** Faible dans la définition; élevé après réduction à $\tau(n)$.
5. **Premiers calculs.** Rang, forme de Smith, polynôme caractéristique, Carmichael/puissances.
6. **Théorème visé.** Forme normale entière et spectre exact.
7. **Critère d’abandon.** Abandon si tout invariant se réduit sans structure à un test de diviseurs.
8. **Scores (nouveauté, profondeur, calculabilité, preuve, risque de redécouverte, valeur résiduelle).** [4, 5, 5, 5, 3, 5].

## C02 — Algèbre engendrée par les multiplications

1. **Objet exact.** $\\mathcal A_n=\\langle T_a:a\\in\\mathbb Z/n\\mathbb Z\\rangle\\subset M_n(\\mathbb Q)$
2. **Mécanisme pressenti.** Le radical et les blocs simples reflètent la décomposition CRT.
3. **Résultat proche.** Théorie des représentations de semi-groupes.
4. **Risque de circularité.** Faible, mais risque de redécouverte élevé.
5. **Premiers calculs.** Dimension, radical de Jacobson, idempotents centraux.
6. **Théorème visé.** Classification par facteurs premiers et puissances.
7. **Critère d’abandon.** Abandon si la classification standard des monoïdes cycliques donne tout immédiatement.
8. **Scores (nouveauté, profondeur, calculabilité, preuve, risque de redécouverte, valeur résiduelle).** [4, 5, 3, 3, 5, 5].

## C03 — Convolution du graphe de Cayley unitaire

1. **Objet exact.** $U_n(i,j)=1_{(i-j,n)=1}$
2. **Mécanisme pressenti.** Les valeurs propres sont des sommes de Ramanujan et voient le radical.
3. **Résultat proche.** Graphes de Cayley unitaires et graphes circulants intégraux.
4. **Risque de circularité.** Faible; résultat spectral largement connu.
5. **Premiers calculs.** Rang, spectre, énergie, nullité sur familles adversariales.
6. **Théorème visé.** Nouvel invariant secondaire, pas un critère nouveau.
7. **Critère d’abandon.** Abandon comme nouveauté si le spectre complet est déjà publié.
8. **Scores (nouveauté, profondeur, calculabilité, preuve, risque de redécouverte, valeur résiduelle).** [1, 3, 5, 5, 5, 3].

## C04 — Laplacien du graphe des diviseurs de zéro

1. **Objet exact.** $G_n$: sommets non nuls, $xy=0\\pmod n$
2. **Mécanisme pressenti.** Un corps n’a aucun diviseur de zéro non nul.
3. **Résultat proche.** Beck; Anderson--Livingston.
4. **Risque de circularité.** Moyen: la propriété est presque la définition d’un corps.
5. **Premiers calculs.** Spectre du Laplacien, composantes, diamètre, homologie de clique.
6. **Théorème visé.** Classification spectrale des puissances premières.
7. **Critère d’abandon.** Abandon si l’invariant ne dépasse pas le simple comptage des diviseurs de zéro.
8. **Scores (nouveauté, profondeur, calculabilité, preuve, risque de redécouverte, valeur résiduelle).** [2, 3, 4, 4, 5, 3].

## C05 — Défaut de Frobenius polynomial

1. **Objet exact.** $F_n(X)=(X+1)^n-X^n-1\\in(\\mathbb Z/n\\mathbb Z)[X]$
2. **Mécanisme pressenti.** Sur un corps de caractéristique $p$, Frobenius est un endomorphisme.
3. **Résultat proche.** Critère binomial classique; AKS.
4. **Risque de circularité.** Faible, mais nouveauté quasi nulle.
5. **Premiers calculs.** Coefficients, gcd, réductions modulo facteurs, degrés tronqués.
6. **Théorème visé.** Résultat négatif sur les versions tronquées.
7. **Critère d’abandon.** Abandon comme critère nouveau dès identification au critère binomial.
8. **Scores (nouveauté, profondeur, calculabilité, preuve, risque de redécouverte, valeur résiduelle).** [1, 5, 4, 5, 5, 5].

## C06 — Échantillonnage scalaire du défaut de Frobenius

1. **Objet exact.** $F_n(t)=0$ pour $t$ dans un ensemble $S_n$
2. **Mécanisme pressenti.** Peut sembler approximer l’identité polynomiale à coût réduit.
3. **Résultat proche.** Tests de Fermat et pseudo-premiers.
4. **Risque de circularité.** Faible définitionnellement; faux positifs structurels.
5. **Premiers calculs.** Recherche active de Carmichael et premiers faux positifs.
6. **Théorème visé.** Théorème de non-existence pour toute famille scalaire.
7. **Critère d’abandon.** Abandon comme critère exact au premier faux positif infini.
8. **Scores (nouveauté, profondeur, calculabilité, preuve, risque de redécouverte, valeur résiduelle).** [2, 4, 5, 5, 4, 5].

## C07 — PGCD global des coefficients binomiaux

1. **Objet exact.** $g(n)=\\gcd_{1\\le k<n}\\binom nk$
2. **Mécanisme pressenti.** Les valuations binomiales distinguent les puissances premières.
3. **Résultat proche.** Théorème classique sur le PGCD binomial.
4. **Risque de circularité.** Faible, mais reformulation connue.
5. **Premiers calculs.** Calcul exact jusqu’à 300 et familles $p^a$.
6. **Théorème visé.** Classification complète des faux positifs.
7. **Critère d’abandon.** Abandon comme nouveauté si le théorème connu est retrouvé.
8. **Scores (nouveauté, profondeur, calculabilité, preuve, risque de redécouverte, valeur résiduelle).** [1, 3, 5, 5, 5, 4].

## C08 — Profils de rang de matrices de Pascal

1. **Objet exact.** $P_n=(\\binom{i+j}{i}\\bmod n)$ ou mineurs structurés
2. **Mécanisme pressenti.** Les identités de Lucas/Kummer changent selon le module.
3. **Résultat proche.** Matrices de Pascal modulaires, théorèmes de Lucas.
4. **Risque de circularité.** Moyen: les valuations peuvent cacher la factorisation.
5. **Premiers calculs.** Rangs sur $\mathbb F_q$, Smith sur $\mathbb Z$.
6. **Théorème visé.** Signature des puissances premières.
7. **Critère d’abandon.** Abandon si chaque profil est une conséquence directe de Lucas.
8. **Scores (nouveauté, profondeur, calculabilité, preuve, risque de redécouverte, valeur résiduelle).** [3, 4, 3, 3, 4, 4].

## C09 — Variété finie des idempotents

1. **Objet exact.** $E_n=\\{x:x^2=x\\pmod n\\}$
2. **Mécanisme pressenti.** Un corps a exactement deux idempotents.
3. **Résultat proche.** CRT et idempotents des anneaux finis.
4. **Risque de circularité.** Faible, mais les puissances premières imitent les premiers.
5. **Premiers calculs.** Comptage et graphes de transitions.
6. **Théorème visé.** Classification exacte des faux positifs.
7. **Critère d’abandon.** Abandon comme primalité dès les puissances premières.
8. **Scores (nouveauté, profondeur, calculabilité, preuve, risque de redécouverte, valeur résiduelle).** [1, 3, 5, 5, 5, 4].

## C10 — Graphe fonctionnel de la mise au carré

1. **Objet exact.** $x\\mapsto x^2\\pmod n$
2. **Mécanisme pressenti.** Cycles et arbres dépendent des groupes d’unités et des nilpotents.
3. **Résultat proche.** Dynamique arithmétique sur anneaux finis.
4. **Risque de circularité.** Moyen; invariant riche mais factorisation sous-jacente.
5. **Premiers calculs.** Cycles, profondeurs, entropie, spectre de transfert.
6. **Théorème visé.** Formules CRT et classification de rigidité.
7. **Critère d’abandon.** Abandon si les statistiques ne séparent pas des familles composées simples.
8. **Scores (nouveauté, profondeur, calculabilité, preuve, risque de redécouverte, valeur résiduelle).** [3, 4, 3, 3, 4, 4].

## C11 — Polynôme des ordres multiplicatifs

1. **Objet exact.** $O_n(z)=\\sum_{a\\in(\\mathbb Z/n\\mathbb Z)^*}z^{\\operatorname{ord}_n(a)}$
2. **Mécanisme pressenti.** Le groupe multiplicatif est cyclique pour tout premier.
3. **Résultat proche.** Classification des modules à racines primitives.
4. **Risque de circularité.** Élevé: nécessite déjà les unités et des ordres.
5. **Premiers calculs.** Histogrammes exacts sur premiers, puissances, Carmichael.
6. **Théorème visé.** Critère de cyclicité renforcé.
7. **Critère d’abandon.** Abandon si les modules $2,4,p^a,2p^a$ donnent tous les faux positifs connus.
8. **Scores (nouveauté, profondeur, calculabilité, preuve, risque de redécouverte, valeur résiduelle).** [2, 4, 2, 4, 5, 3].

## C12 — Matrice d’incidence des résidus de puissances

1. **Objet exact.** $R_{m,n}(a,b)=1_{\\exists x:x^m=a-b}$
2. **Mécanisme pressenti.** Sur un corps, les fibres sont contrôlées par $\gcd(m,p-1)$.
3. **Résultat proche.** Sommes de caractères et graphes de Paley généralisés.
4. **Risque de circularité.** Moyen.
5. **Premiers calculs.** Rangs, spectres, énergies pour plusieurs $m$.
6. **Théorème visé.** Rigidité simultanée en $m$.
7. **Critère d’abandon.** Abandon si un petit ensemble de puissances premières produit les mêmes profils.
8. **Scores (nouveauté, profondeur, calculabilité, preuve, risque de redécouverte, valeur résiduelle).** [3, 4, 3, 3, 4, 4].

## C13 — Complexe d’annihilation

1. **Objet exact.** Faces $S$ telles que $\\prod_{x\\in S}x=0\\pmod n$
2. **Mécanisme pressenti.** Les nilpotents et diviseurs de zéro créent une topologie combinatoire.
3. **Résultat proche.** Complexes associés aux anneaux; graphes de diviseurs de zéro.
4. **Risque de circularité.** Faible, mais taille exponentielle.
5. **Premiers calculs.** Homologie pour petits $n$, filtrations par longueur.
6. **Théorème visé.** Formule d’Euler/Betti via facteurs premiers.
7. **Critère d’abandon.** Abandon si le coût interdit toute validation ou si l’homologie est triviale.
8. **Scores (nouveauté, profondeur, calculabilité, preuve, risque de redécouverte, valeur résiduelle).** [4, 4, 1, 2, 3, 4].

## C14 — Défaut de carré latin de la table multiplicative

1. **Objet exact.** $L_n(a,b)=ab\\pmod n$ et profil des collisions par ligne/colonne
2. **Mécanisme pressenti.** Toutes les lignes non nulles d’un corps sont des permutations.
3. **Résultat proche.** Quasigroupes, carrés latins, anneaux finis.
4. **Risque de circularité.** Élevé: presque équivalent aux inversibles.
5. **Premiers calculs.** Distribution des tailles d’images et collisions.
6. **Théorème visé.** Compression naturelle sans compter explicitement les unités.
7. **Critère d’abandon.** Abandon si l’invariant est exactement $\varphi(n)$ ou $\tau(n)$.
8. **Scores (nouveauté, profondeur, calculabilité, preuve, risque de redécouverte, valeur résiduelle).** [2, 3, 5, 5, 5, 3].

## C15 — Profil cyclotomique modulo $n$

1. **Objet exact.** $\\Phi_m(X)$ dans $(\\mathbb Z/n\\mathbb Z)[X]$
2. **Mécanisme pressenti.** La factorisation sur un corps est gouvernée par les ordres.
3. **Résultat proche.** Polynômes cyclotomiques sur corps finis.
4. **Risque de circularité.** Moyen; factoriser modulo composé est délicat.
5. **Premiers calculs.** Degrés, nilpotents, résultants pour petits $m$.
6. **Théorème visé.** Critère simultané sur une famille finie de $m$.
7. **Critère d’abandon.** Abandon si des pseudo-corps satisfont tout profil borné.
8. **Scores (nouveauté, profondeur, calculabilité, preuve, risque de redécouverte, valeur résiduelle).** [3, 5, 2, 2, 4, 4].

## C16 — Noyau d’évaluation des fonctions polynomiales

1. **Objet exact.** $\\ker(\\mathbb Z/n\\mathbb Z[X]_{<d}\\to(\\mathbb Z/n\\mathbb Z)^{n})$
2. **Mécanisme pressenti.** Sur un corps, un polynôme de degré $<p$ nul partout est nul.
3. **Résultat proche.** Anneaux de polyfonctions sur $\mathbb Z/n\mathbb Z$.
4. **Risque de circularité.** Faible; proximité bibliographique forte.
5. **Premiers calculs.** Smith des matrices de Vandermonde, polynômes nuls.
6. **Théorème visé.** Seuil minimal de non-injectivité.
7. **Critère d’abandon.** Abandon si la théorie des polyfonctions donne déjà la formule complète.
8. **Scores (nouveauté, profondeur, calculabilité, preuve, risque de redécouverte, valeur résiduelle).** [3, 4, 3, 4, 4, 4].

## C17 — Matrices de Hankel de Möbius

1. **Objet exact.** $H_N=(\\mu(i+j))_{i,j<N}$ ou versions modulo $n$
2. **Mécanisme pressenti.** Les annulations de Möbius peuvent révéler une rigidité multiplicative.
3. **Résultat proche.** Matrices arithmétiques et problèmes de corrélation de Möbius.
4. **Risque de circularité.** Élevé: la fonction $\mu$ encode la factorisation globale.
5. **Premiers calculs.** Rangs exacts, déterminants, récurrences.
6. **Théorème visé.** Identité finie ou borne de rang.
7. **Critère d’abandon.** Abandon si seule une statistique aléatoire sans mécanisme apparaît.
8. **Scores (nouveauté, profondeur, calculabilité, preuve, risque de redécouverte, valeur résiduelle).** [2, 5, 3, 1, 3, 3].

## C18 — Toeplitz de von Mangoldt et corrélations

1. **Objet exact.** $T_N=(\\Lambda(i-j))$ avec pondérations
2. **Mécanisme pressenti.** Le spectre relie corrélations additives et distribution des premiers.
3. **Résultat proche.** Méthodes analytiques classiques; problèmes profonds ouverts.
4. **Risque de circularité.** Très élevé: $\Lambda$ encode déjà les premiers.
5. **Premiers calculs.** Spectres exacts petits, identités de trace.
6. **Théorème visé.** Borne ou identité moyenne nouvelle.
7. **Critère d’abandon.** Abandon pour objectif de génération non circulaire.
8. **Scores (nouveauté, profondeur, calculabilité, preuve, risque de redécouverte, valeur résiduelle).** [1, 5, 2, 1, 5, 3].

## C19 — Détecteurs par partitions et formes modulaires

1. **Objet exact.** Congruences de $p(n)$ ou de fonctions quasimodulaires indexées par $n$
2. **Mécanisme pressenti.** Des identités récentes isolent exactement les indices premiers.
3. **Résultat proche.** Critère par partitions publié en 2024.
4. **Risque de circularité.** Faible dans l’objet, mais coût et redécouverte élevés.
5. **Premiers calculs.** Réimplémentation, variantes de poids/niveau.
6. **Théorème visé.** Nouvelle famille modulaire avec preuve.
7. **Critère d’abandon.** Abandon si toute variante est une spécialisation connue.
8. **Scores (nouveauté, profondeur, calculabilité, preuve, risque de redécouverte, valeur résiduelle).** [2, 5, 3, 2, 5, 4].

## C20 — Dynamique quadratique paramétrée

1. **Objet exact.** $x_{k+1}=x_k^2+x_k+1\\pmod n$ et opérateur de transfert
2. **Mécanisme pressenti.** Les corps excluent certains embranchements liés aux diviseurs de zéro.
3. **Résultat proche.** Dynamique polynomiale finie.
4. **Risque de circularité.** Faible, risque de coïncidences élevé.
5. **Premiers calculs.** Périodes, arbres, trace de l’opérateur, CRT.
6. **Théorème visé.** Dichotomie exacte ou famille infinie de contre-exemples.
7. **Critère d’abandon.** Abandon si les signatures ne survivent pas aux Carmichael et puissances.
8. **Scores (nouveauté, profondeur, calculabilité, preuve, risque de redécouverte, valeur résiduelle).** [4, 4, 3, 2, 3, 4].
