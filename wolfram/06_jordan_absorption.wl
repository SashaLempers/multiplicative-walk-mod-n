(* Second campaign: full Jordan structure and absorption law. Exact arithmetic only. *)
ClearAll[K, B, matrixPower0, predictedBlocks, supportRows, observedBlocks,
  supportData, predictedMinimalPolynomial, nullity, nbPoly, ppSurvival,
  survivalClosed, momentSum, subsetTerm, expectedClosed, expectedRec,
  subsetGF, tailGF, predictedDen, ppPmf, semiprimeClosed,
  twoPrimeMinimum, twoPrimeClosed, smallerSquareClosed];

K[n_Integer?Positive] := Table[
  Count[Range[0, n - 1], a_ /; Mod[a b, n] == c],
  {b, 0, n - 1}, {c, 0, n - 1}
];

B[n_Integer?Positive] := Module[{ds = Divisors[n]},
  Table[d EulerPhi[n/e] Boole[Divisible[e, d]], {d, ds}, {e, ds}]
];

matrixPower0[M_, 0] := IdentityMatrix[Length[M]];
matrixPower0[M_, k_Integer?Positive] := MatrixPower[M, k];
nullity[M_] := Length[M] - MatrixRank[M];

predictedBlocks[alist_List] := Module[{deg, poly, coeff, half},
  If[alist === {}, Return[{1}]];
  deg = Total[alist - 1];
  poly = Expand[Times @@ (Sum[z^j, {j, 0, # - 1}] & /@ alist)];
  coeff = CoefficientList[poly, z];
  half = Floor[deg/2];
  Sort[Flatten@Table[
    ConstantArray[deg - 2 j + 1,
      coeff[[j + 1]] - If[j == 0, 0, coeff[[j]]]],
    {j, 0, half}], Greater]
];

supportRows[n_Integer?Positive] := Module[{fac = FactorInteger[n], ps, as},
  ps = fac[[All, 1]]; as = fac[[All, 2]];
  Table[Module[{sel, alist},
    sel = Flatten@Position[MemberQ[S, #] & /@ ps, True];
    alist = If[sel === {}, {}, as[[sel]]];
    <|"support" -> S,
      "lambda" -> n Times @@ ((# - 1)/# & /@ S),
      "alist" -> alist,
      "blocks" -> predictedBlocks[alist]|>
  ], {S, Subsets[ps]}]
];

observedBlocks[M_, lam_, max_Integer?Positive] := Module[{nu, q, counts},
  nu = Prepend[
    Table[nullity[matrixPower0[M - lam IdentityMatrix[Length[M]], k]],
      {k, 1, max}], 0];
  q = Differences[nu];
  counts = q - Append[Rest[q], 0];
  Sort[Flatten@Table[ConstantArray[k, counts[[k]]],
    {k, 1, Length[counts]}], Greater]
];

jordanChecks = Table[Module[{M = B[n], rows = supportRows[n]},
  <|"n" -> n,
    "ok" -> And @@ Table[
      observedBlocks[M, row["lambda"], Max[row["blocks"]]] === row["blocks"],
      {row, rows}]|>
], {n, 2, 500}];

supportData[n_Integer?Positive] := Module[{fac = FactorInteger[n], ps, as},
  ps = fac[[All, 1]]; as = fac[[All, 2]];
  Table[
    <|"support" -> S,
      "lambda" -> n Times @@ ((# - 1)/# & /@ S),
      "exponent" -> 1 + Total[Pick[as - 1, MemberQ[S, #] & /@ ps]]|>,
    {S, Subsets[ps]}]
];

predictedMinimalPolynomial[n_, x_] := Module[{sd = supportData[n]},
  Expand[If[n > DivisorSigma[0, n], x, 1]
    Times @@ (((x - #lambda)^#exponent) & /@ sd)]
];

fullKChecks = Table[Module[{A = K[n], mp, ann},
  mp = predictedMinimalPolynomial[n, x];
  ann = Total[MapIndexed[#1 matrixPower0[A, First[#2] - 1] &,
      CoefficientList[mp, x]]] === ConstantArray[0, {n, n}];
  <|"n" -> n, "minimalPolynomialAnnihilates" -> ann,
    "zeroSemisimple" -> nullity[A] == n - DivisorSigma[0, n]|>
], {n, 2, 40}];

nbPoly[t_, 0] := 1;
nbPoly[t_, r_Integer?Positive] := Product[t + j, {j, 0, r - 1}]/r!;
ppSurvival[p_Integer, a_Integer, t_Integer?NonNegative] :=
  ((p - 1)/p)^t Sum[nbPoly[t, r]/p^r, {r, 0, a - 1}];

ppPmf[p_Integer, a_Integer, m_Integer?Positive] :=
  Binomial[m + a - 2, a - 1] p^(-a) ((p - 1)/p)^(m - 1);

negativeBinomialChecks = And @@ Flatten@Table[
  Together[ppSurvival[p, a, m - 1] - ppSurvival[p, a, m]] ===
    ppPmf[p, a, m],
  {p, Prime[Range[1, 20]]}, {a, 1, 6}, {m, 1, 20}];

survivalClosed[n_Integer?Positive, t_Integer?NonNegative] :=
  Module[{fac = FactorInteger[n]},
    Together[1 - Times @@
      (1 - ppSurvival[#[[1]], #[[2]], t] & /@ fac)]];

momentSum[k_Integer?NonNegative, z0_] := Module[{u},
  Together[(Nest[(u D[#, u]) &, 1/(1 - u), k]) /. u -> z0]
];

subsetTerm[sub_List] := Module[{t, rho, poly, coeffs},
  rho = Times @@ (((#[[1]] - 1)/#[[1]]) & /@ sub);
  poly = Expand[Times @@
    (Sum[nbPoly[t, r]/#[[1]]^r, {r, 0, #[[2]] - 1}] & /@ sub)];
  coeffs = CoefficientList[poly, t];
  Together[Sum[coeffs[[k + 1]] momentSum[k, rho],
    {k, 0, Length[coeffs] - 1}]]
];

expectedClosed[n_Integer?Positive] := Module[{fac = FactorInteger[n]},
  Together[Total[
    (-1)^(Length[#] + 1) subsetTerm[#] & /@ Rest[Subsets[fac]]]]
];

expectedRec[1] = 0;
expectedRec[n_Integer?Positive] := expectedRec[n] = Together[
  (n + Total[EulerPhi[#] expectedRec[#] & /@
      Select[Divisors[n], 1 < # < n &]])/(n - EulerPhi[n])];

expectationChecks = And @@ Table[
  expectedClosed[n] === expectedRec[n], {n, 2, 500}];

distributionChecks = And @@ Table[
  Module[{M = K[n], row = UnitVector[n, 2]},
    And @@ Table[
      Together[1 - Part[row . MatrixPower[M/n, t], 1]] ===
        survivalClosed[n, t], {t, 1, 10}]],
  {n, 2, 40}];
timeZeroChecks = And @@ Table[survivalClosed[n, 0] === 1, {n, 2, 500}];

subsetGF[sub_List, z_] := Module[{t, rho, poly, coeffs},
  rho = Times @@ (((#[[1]] - 1)/#[[1]]) & /@ sub);
  poly = Expand[Times @@
    (Sum[nbPoly[t, r]/#[[1]]^r, {r, 0, #[[2]] - 1}] & /@ sub)];
  coeffs = CoefficientList[poly, t];
  Together[Sum[coeffs[[k + 1]] momentSum[k, rho z],
    {k, 0, Length[coeffs] - 1}]]
];

tailGF[n_Integer?Positive, z_] := Module[{fac = FactorInteger[n]},
  Together[Total[
    (-1)^(Length[#] + 1) subsetGF[#, z] & /@ Rest[Subsets[fac]]]]
];

predictedDen[n_Integer?Positive, z_] := Module[{fac = FactorInteger[n]},
  Expand[Times @@ Table[
    (1 - Times @@ (((#[[1]] - 1)/#[[1]]) & /@ sub) z)^(
      1 + Total[(#[[2]] - 1) & /@ sub]),
    {sub, Rest[Subsets[fac]]}]]
];

denominatorChecks = And @@ Table[
  Module[{den = Denominator[tailGF[n, z]], pred = predictedDen[n, z]},
    FreeQ[Together[den/pred], z]], {n, 2, 100}];


semiprimeClosed[p_Integer, a_Integer, q_Integer] :=
  Together[a (p - 1) + 1 + q^a (q - 1)/(p + q - 1)^a];

semiprimeCases = Flatten@Table[
  If[p == q, Nothing, {p, q, a}],
  {p, Prime[Range[1, 30]]}, {q, Prime[Range[1, 30]]}, {a, 1, 8}], 2];

semiprimeFormulaChecks = And @@ Table[
  With[{p = row[[1]], q = row[[2]], a = row[[3]]},
    expectedRec[p^a q] === semiprimeClosed[p, a, q] &&
      !IntegerQ[Together[q^a (q - 1)/(p + q - 1)^a]]],
  {row, semiprimeCases}];


(* Two-prime finite formula and controlled-denominator congruence. *)
twoPrimeMinimum[p_Integer, alpha_Integer?Positive,
    q_Integer, beta_Integer?Positive] := Module[
  {d = p + q - 1, r = (p - 1) (q - 1)},
  Together[
    p q/d
    + Sum[r q^i/d^(i + 1), {i, 1, alpha - 1}]
    + Sum[r p^j/d^(j + 1), {j, 1, beta - 1}]
    + Sum[
        Binomial[i, k] Binomial[j, k] r^(k + 1)
          p^(j - k) q^(i - k)/d^(i + j + 1),
        {i, 1, alpha - 1}, {j, 1, beta - 1},
        {k, 0, Min[i, j]}]
  ]
];

twoPrimeClosed[p_Integer, alpha_Integer?Positive,
    q_Integer, beta_Integer?Positive] := Together[
  alpha (p - 1) + 1 + beta (q - 1) + 1
    - twoPrimeMinimum[p, alpha, q, beta]
];

twoPrimeCases = Flatten@Table[
  If[p == q, Nothing, {p, q, alpha, beta}],
  {p, Prime[Range[1, 12]]}, {q, Prime[Range[1, 12]]},
  {alpha, 1, 5}, {beta, 1, 5}], 3];

twoPrimeFormulaAndCongruenceChecks = And @@ Table[
  With[{p = row[[1]], q = row[[2]], alpha = row[[3]], beta = row[[4]]},
    Module[{d, m, c, value, cleared},
      d = p + q - 1;
      m = alpha + beta - 1;
      c = Binomial[alpha + beta - 2, alpha - 1];
      value = twoPrimeClosed[p, alpha, q, beta];
      cleared = Together[d^m value];
      value === expectedClosed[p^alpha q^beta]
        && Denominator[cleared] === 1
        && Mod[Numerator[cleared] + c p^beta q^alpha, d] === 0
    ]
  ],
  {row, twoPrimeCases}];

(* Closed formula and non-integrality for p^2 q^beta when p<q. *)
smallerSquareClosed[p_Integer, q_Integer, beta_Integer?Positive] := Module[
  {d, bracket},
  d = p + q - 1;
  bracket = d (beta (p - 1) + 2 p) - beta p (p - 1);
  Together[
    beta (q - 1) + 1
      + p^(beta - 1) (p - 1) bracket/d^(beta + 1)]
];

smallerSquareCases = Flatten@Table[
  If[p < q, {p, q, beta}, Nothing],
  {p, Prime[Range[1, 80]]}, {q, Prime[Range[1, 80]]},
  {beta, 1, 12}], 2];

smallerSquareFormulaAndNonintegralityChecks = And @@ Table[
  With[{p = row[[1]], q = row[[2]], beta = row[[3]]},
    Module[{value = smallerSquareClosed[p, q, beta]},
      value === twoPrimeClosed[p, 2, q, beta] && Denominator[value] > 1
    ]
  ],
  {row, smallerSquareCases}];

secondCampaignSummary = <|
  "WolframVersion" -> $Version,
  "JordanCompressed2to500" -> And @@ (#["ok"] & /@ jordanChecks),
  "FullKMinimalPolynomial2to40" ->
    And @@ (#["minimalPolynomialAnnihilates"] & /@ fullKChecks),
  "FullKZeroSemisimple2to40" ->
    And @@ (#["zeroSemisimple"] & /@ fullKChecks),
  "ExpectationClosedEqualsRecurrence2to500" -> expectationChecks,
  "DistributionMatrix2to40Times1to10" -> distributionChecks,
  "DistributionTimeZero2to500" -> timeZeroChecks,
  "PrimePowerNegativeBinomial" -> negativeBinomialChecks,
  "TailDenominator2to100" -> denominatorChecks,
  "SemiprimeFormulaCases" -> Length[semiprimeCases],
  "SemiprimeFormulaAndNonintegrality" -> semiprimeFormulaChecks,
  "TwoPrimeCongruenceCases" -> Length[twoPrimeCases],
  "TwoPrimeFiniteFormulaAndCongruence" ->
    twoPrimeFormulaAndCongruenceChecks,
  "SmallerSquareCases" -> Length[smallerSquareCases],
  "SmallerSquareFormulaAndNonintegrality" ->
    smallerSquareFormulaAndNonintegralityChecks,
  "TwoPrimeExamples" -> Association@Table[
    ToString[{p, q, beta}] -> smallerSquareClosed[p, q, beta],
    {{p, q, beta}, {{2, 3, 2}, {2, 7, 5}, {3, 5, 3},
      {5, 11, 4}, {11, 13, 7}}}],
  "Examples" -> Association@Table[n -> <|
      "Jordan" -> supportRows[n],
      "Expectation" -> expectedClosed[n],
      "SurvivalAt5" -> survivalClosed[n, 5]|>,
    {n, {6, 12, 36, 72, 360}}]
|>;

Export[FileNameJoin[{$ProjectRoot, "certificates",
  "second_campaign_wolfram_checks.txt"}], secondCampaignSummary, "Text"];
Print[secondCampaignSummary];
