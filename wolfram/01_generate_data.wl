If[!ValueQ[$ProjectRoot], $ProjectRoot = DirectoryName[DirectoryName[$InputFileName]]];
rawDir = FileNameJoin[{$ProjectRoot,"data","raw"}];
CreateDirectory[rawDir, CreateIntermediateDirectories->True];

ClearAll[K, unitaryCayley, binomialGCD, idempotentCount, smithPrediction];
K[n_Integer?Positive] := Table[Count[Range[0,n-1], a_ /; Mod[a b,n]==c], {b,0,n-1},{c,0,n-1}];
unitaryCayley[n_Integer?Positive] := Table[Boole[CoprimeQ[i-j,n]],{i,0,n-1},{j,0,n-1}];
binomialGCD[n_Integer?Positive] := Apply[GCD, Table[Binomial[n,k],{k,1,n-1}]];
idempotentCount[n_Integer?Positive] := Count[Range[0,n-1],x_/;Mod[x^2-x,n]==0];
smithPrediction[n_Integer?Positive] := Module[{fac=FactorInteger[n],t=DivisorSigma[0,n]},
 Table[Times@@(#[[1]]^Floor[(k-1)(#[[2]]+1)/t]& /@ fac),{k,t}]
];

kData = Prepend[
 Table[{n,PrimeQ[n],FactorInteger[n],DivisorSigma[0,n],If[n<=80,MatrixRank[K[n]],Missing["NotComputed"]],
   smithPrediction[n],Table[d EulerPhi[n/d],{d,Divisors[n]}]},{n,2,200}],
 {"n","primeLabel","factorization","tau","directRankUpTo80","smithPrediction","nonzeroEigenvalues"}
];
Export[FileNameJoin[{rawDir,"wolfram_k_operator_summary.csv"}],kData];

unitaryData = Prepend[Table[{n,PrimeQ[n],Times @@ (First /@ FactorInteger[n]),If[n<=100,MatrixRank[unitaryCayley[n]],Missing["NotComputed"]]},{n,2,150}],
 {"n","primeLabel","radical","directRankUpTo100"}];
Export[FileNameJoin[{rawDir,"wolfram_unitary_summary.csv"}],unitaryData];

binData = Prepend[Table[{n,PrimeQ[n],binomialGCD[n],FactorInteger[n]},{n,2,300}],
 {"n","primeLabel","gcdMiddleBinomials","factorization"}];
Export[FileNameJoin[{rawDir,"wolfram_binomial_gcd.csv"}],binData];

idemData = Prepend[Table[{n,PrimeQ[n],idempotentCount[n],2^Length[FactorInteger[n]]},{n,2,400}],
 {"n","primeLabel","idempotentCount","twoPowerOmega"}];
Export[FileNameJoin[{rawDir,"wolfram_idempotents.csv"}],idemData];
