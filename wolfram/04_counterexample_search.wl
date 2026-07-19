If[!ValueQ[$ProjectRoot], $ProjectRoot = DirectoryName[DirectoryName[$InputFileName]]];
ceDir = FileNameJoin[{$ProjectRoot,"data","counterexamples"}];
CreateDirectory[ceDir, CreateIntermediateDirectories->True];

ClearAll[korseltQ,scalarFrobeniusQ];
korseltQ[n_Integer?Positive] := Module[{f=FactorInteger[n]},
 Length[f]>=3 && And@@Thread[f[[All,2]]==1] && And@@(Divisible[n-1,#-1]& /@ f[[All,1]])
];
scalarFrobeniusQ[n_Integer?Positive,m_Integer?Positive] :=
 And@@Table[Mod[PowerMod[j+1,n,n]-PowerMod[j,n,n]-1,n]==0,{j,1,m}];

carmichael = Select[Range[4,100000],korseltQ];
firstFalse = Table[{m,SelectFirst[Range[4,200000],CompositeQ[#]&&scalarFrobeniusQ[#,m]&,Missing["NotFound"]]},{m,1,8}];
Export[FileNameJoin[{ceDir,"wolfram_carmichael_up_to_100000.csv"}],Prepend[List/@carmichael,{"n"}]];
Export[FileNameJoin[{ceDir,"wolfram_first_scalar_false_positives.csv"}],Prepend[firstFalse,{"samples","firstComposite"}]];
Print[<|"CarmichaelCount"->Length[carmichael],"FirstFalsePositives"->firstFalse|>];
