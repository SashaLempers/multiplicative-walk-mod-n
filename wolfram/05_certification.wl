If[!ValueQ[$ProjectRoot], $ProjectRoot = DirectoryName[DirectoryName[$InputFileName]]];
If[!ValueQ[K], Get[FileNameJoin[{$ProjectRoot,"wolfram","01_generate_data.wl"}]]];
certDir = FileNameJoin[{$ProjectRoot,"certificates"}];
CreateDirectory[certDir, CreateIntermediateDirectories->True];

modCases = Flatten[Table[Module[{m=K[n],ds=Divisors[n]},
 <|"n"->n,"q"->q,
 "rankOK"->(MatrixRank[m,Modulus->q]==DivisorSigma[0,n]),
 "momentsOK"->And@@Table[Mod[Tr[MatrixPower[m,k]]-Total[(# EulerPhi[n/#])^k& /@ ds],q]==0,{k,1,4}]|>],
 {n,{30,36,48,60}},{q,{101,103,107}}],1];
Export[FileNameJoin[{certDir,"modular_checks.wl"}],modCases,"WL"];

files = Select[FileNames["*",$ProjectRoot,Infinity],FileType[#]===File && !StringEndsQ[#,"hashes.sha256"]&];
hashes = SortBy[{StringReplace[#, $ProjectRoot<>$PathnameSeparator->""],IntegerString[FileHash[#,"SHA256"],16,64]}& /@ files,First];
Export[FileNameJoin[{certDir,"wolfram_hashes.tsv"}],Prepend[hashes,{"file","sha256"}],"TSV"];
Print[modCases];
