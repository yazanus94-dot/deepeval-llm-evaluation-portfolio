param(
    [string]$DeepEval = "deepeval",
    [string]$TestPath = "evaluations",
    [string]$ResultsFile = "tests/results/evaluation.json",
    [string]$ReportFile = "reports/evaluation-report.md"
)

$ErrorActionPreference = "Stop"

Write-Host "Running live LLM-as-a-judge evaluations via DeepEval..."
$env:DEEPEVAL_RUN_LIVE = "1"
$env:DEEPEVAL_JUDGE_MODEL = "gpt-4o-mini"
& $DeepEval test run $TestPath
if ($LASTEXITCODE -ne 0) {
    Write-Error "DeepEval evaluation run failed with exit code $LASTEXITCODE."
    exit $LASTEXITCODE
}

Write-Host "Generating evaluation report from DeepEval results..."
& $Python scripts/generate_evaluation_report.py --results $ResultsFile --output $ReportFile
if ($LASTEXITCODE -ne 0) {
    exit $LASTEXITCODE
}

Write-Host "Live LLM evaluation workflow completed."
exit 0
