If[!ValueQ[$ProjectRoot], $ProjectRoot = DirectoryName[DirectoryName[$InputFileName]]];
If[!ValueQ[K], Get[FileNameJoin[{$ProjectRoot,"wolfram","01_generate_data.wl"}]]];

rankK = And@@Table[MatrixRank[K[n]]==DivisorSigma[0,n],{n,2,80}];
rankUnitary = And@@Table[MatrixRank[unitaryCayley[n]]==Times @@ (First /@ FactorInteger[n]),{n,2,100}];
binomialKnown = And@@Table[
 binomialGCD[n] == If[Length[FactorInteger[n]]==1,FactorInteger[n][[1,1]],1],{n,2,180}];
idempotentKnown = And@@Table[idempotentCount[n]==2^Length[FactorInteger[n]],{n,2,300}];

Print[<|"KRank"->rankK,"UnitaryRank"->rankUnitary,"BinomialGCD"->binomialKnown,"Idempotents"->idempotentKnown|>];
