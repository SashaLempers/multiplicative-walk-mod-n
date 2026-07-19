$ProjectRoot = DirectoryName[DirectoryName[$InputFileName]];
SetDirectory[$ProjectRoot];
Print["Prime discovery project — Wolfram Language ", $Version];
$scripts = {
 "01_generate_data.wl", "02_search_patterns.wl", "03_test_candidates.wl",
 "04_counterexample_search.wl", "05_certification.wl", "06_jordan_absorption.wl"
};
Do[
  Print["BEGIN ", script];
  result = Quiet[Check[Get[FileNameJoin[{$ProjectRoot, "wolfram", script}]], $Failed]];
  If[result === $Failed, Print["FAILED ", script]; Exit[1]];
  Print["PASS ", script],
  {script, $scripts}
];
Print["Run completed."]; Exit[0];
