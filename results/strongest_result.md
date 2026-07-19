> **STATUT DE SOURCE — RELEASE CORRECTIVE v2.** Le PDF historique de 22 pages affirme les résultats Jordan et absorption. Les deux sources TeX exactes appelées par `main_report.tex` sont absentes de toutes les archives inspectées. Cette arborescence ne les reconstruit pas silencieusement et n’est donc pas présentée comme une reproduction TeX intégrale.

# Résultats les plus forts — deuxième campagne

## 1. Matrice multiplicative

Pour `n >= 2`, soit

\[
(K_n)_{b,c}=\#\{a\pmod n:ab\equiv c\pmod n\}.
\]

### Forme entière

**[THÉORÈME PROUVÉ]**

\[
K_n\sim_{\mathbb Z}\operatorname{diag}(d:d\mid n)\oplus0_{n-\tau(n)}.
\]

Si `n=prod p_i^{a_i}` et `t=tau(n)`, les invariants de Smith non nuls sont

\[
s_k=\prod_i p_i^{\left\lfloor (k-1)(a_i+1)/t\right\rfloor},
\qquad 1\le k\le t.
\]

La forme de Smith est **[NOUVEAUTÉ NON VÉRIFIÉE]**.

### Spectre

**[CONNU]** Par spécialisation d'un théorème général d'Ayyer–Steinberg,

\[
\chi_{K_n}(X)=X^{n-\tau(n)}\prod_{d\mid n}(X-d\varphi(n/d)).
\]

Le premier rapport classait cette formule comme nouveauté non vérifiée; la deuxième campagne corrige explicitement ce statut.

## 2. Forme de Jordan complète

Écrivons `n=prod_{p|n} p^{a_p}`. Pour `S` sous-ensemble des facteurs premiers, posons

\[
\lambda_S=n\prod_{p\in S}\left(1-\frac1p\right),\qquad
D_S=\sum_{p\in S}(a_p-1),
\]

et

\[
\prod_{p\in S}(1+z+\cdots+z^{a_p-1})=\sum_j c_{S,j}z^j,
\qquad c_{S,-1}=0.
\]

**[THÉORÈME PROUVÉ]** Sur `C`,

\[
K_n\simeq J_1(0)^{\oplus(n-\tau(n))}
\oplus
\bigoplus_S\bigoplus_{0\le j\le\lfloor D_S/2\rfloor}
J_{D_S-2j+1}(\lambda_S)^{\oplus(c_{S,j}-c_{S,j-1})}.
\]

Conséquences exactes :

- `K_n` est diagonalisable si et seulement si `n` est sans facteur carré;
- la taille maximale d'un bloc non nul est `1+Omega(n)-omega(n)`;
- la seconde valeur propre de `K_n/n` est `1-1/P+(n)`;
- le polynôme minimal est explicite.

Statut : **[NOUVEAUTÉ NON VÉRIFIÉE]**. Le produit tensoriel de blocs est connu; l'application exacte à cette marche n'a pas été retrouvée dans les sources examinées.

## 3. Loi exacte du temps d'absorption

Soit `T_n` le premier temps où le produit de résidus uniformes indépendants devient nul modulo `n`.

Pour `p^a || n`, définissons

\[
r_p=1-1/p,\qquad
Q_{p,a}(t)=\sum_{j=0}^{a-1}\binom{t+j-1}{j}p^{-j}.
\]

**[THÉORÈME PROUVÉ]**

\[
\Pr(T_n\le t)=\prod_{p^a\Vert n}\left(1-r_p^tQ_{p,a}(t)\right).
\]

En particulier, `T_{p^a}` est une loi binomiale négative décalée :

\[
\Pr(T_{p^a}=m)=\binom{m+a-2}{a-1}p^{-a}(1-p^{-1})^{m-1}.
\]

La queue possède un dénominateur générateur réduit

\[
\prod_{\varnothing\ne S}(1-\rho_S z)^{D_S+1},
\]

et une récurrence minimale d'ordre

\[
2^{\omega(n)}-1+2^{\omega(n)-1}(\Omega(n)-\omega(n)).
\]

Donc l'ordre vaut `1` si et seulement si `n` est premier.

## 4. Intégralité : familles infinies et congruence bivariée

Soient `p != q` premiers et `alpha >= 1`.

**[THÉORÈME PROUVÉ]**

\[
\mathbb E[T_{p^\alpha q}]=\alpha(p-1)+1+
\frac{q^\alpha(q-1)}{(p+q-1)^\alpha},
\]

et cette valeur n'est jamais entière. Par symétrie, la conjecture de McNew est donc prouvée dès qu'un entier à deux facteurs premiers distincts possède un exposant égal à `1`.

Plus généralement, pour `alpha,beta >= 1`, posons

\[
D=p+q-1,\qquad m=\alpha+\beta-1,\qquad
C_{\alpha,\beta}=\binom{\alpha+\beta-2}{\alpha-1}.
\]

**[THÉORÈME PROUVÉ]**

\[
D^m\,\mathbb E[T_{p^\alpha q^\beta}]\in\mathbb Z,
\qquad
D^m\,\mathbb E[T_{p^\alpha q^\beta}]
\equiv-C_{\alpha,\beta}p^\beta q^\alpha\pmod D.
\]

Cette congruence donne une obstruction suffisante à l'intégralité. En particulier, si `p<q` et

\[
p+q-1>C_{\alpha,\beta}p^\beta,
\]

alors l'espérance n'est pas entière.

**[THÉORÈME PROUVÉ]** Si `p<q` et `beta>=1`,

\[
\mathbb E[T_{p^2q^\beta}]
=\beta(q-1)+1+
\frac{p^{\beta-1}(p-1)}{D^{\beta+1}}
\bigl(D[\beta(p-1)+2p]-\beta p(p-1)\bigr),
\]

et cette valeur n'est jamais entière. Cela couvre notamment tous les `p^2q^2` à premiers distincts.

**[CALCUL EXACT]**

- formule bivariée et congruence : 3 300 quadruplets exacts;
- famille `p^2q^beta`, `p<q` : 37 920 cas exacts;
- pour tous les `2 <= n <= 1 000 000`, les 78 734 espérances entières sont exactement les 78 734 puissances premières de l'intervalle.

Les calculs finis ne prouvent pas la conjecture générale. Les régimes équilibrés non couverts restent ouverts.

## Audit anti-tautologie

La définition de la matrice et de la marche n'utilise ni test de primalité ni factorisation. La preuve révèle cependant les classes de PGCD et les facteurs premiers. Les formules fermées, y compris les congruences à deux premiers, supposent la factorisation connue. Elles sont donc des descriptions structurelles factorisées, non des algorithmes de primalité ou de factorisation plus rapides.
