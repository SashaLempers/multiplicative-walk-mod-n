If[!ValueQ[$ProjectRoot], $ProjectRoot = DirectoryName[DirectoryName[$InputFileName]]];
certDir = FileNameJoin[{$ProjectRoot,"certificates"}];
CreateDirectory[certDir, CreateIntermediateDirectories->True];
If[!ValueQ[K], Get[FileNameJoin[{$ProjectRoot,"wolfram","01_generate_data.wl"}]]];

rankTiming = AbsoluteTiming[rankOK = And@@Table[MatrixRank[K[n]]==DivisorSigma[0,n],{n,2,80}]][[1]];
charTiming = AbsoluteTiming[charOK = And@@Table[
 Expand[Det[x IdentityMatrix[n]-K[n]]] ==
 Expand[x^(n-DivisorSigma[0,n]) Product[x-d EulerPhi[n/d],{d,Divisors[n]}]],
 {n,2,30}]][[1]];
smithTiming = AbsoluteTiming[smithOK = And@@Table[
 Select[Abs[Diagonal[SmithDecomposition[K[n]][[2]]]],#!=0&] == smithPrediction[n],
 {n,2,24}]][[1]];

result = <|"rankOK2to80"->rankOK,"charpolyOK2to30"->charOK,"smithOK2to24"->smithOK,
 "timingsSeconds"->{rankTiming,charTiming,smithTiming}|>;
Export[FileNameJoin[{certDir,"pattern_search_result.wl"}],result,"WL"];
Print[result];
