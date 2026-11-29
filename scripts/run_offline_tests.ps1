param(
    [string]$Python = "python",
    [string]$ResultsFile = "reports/offline-tests.json",
    [string]$ReportFile = "reports/evaluation-report.md"
)

$ErrorActionPreference = "Stop"

Write-Host "Running offline deterministic support-RAG evaluation tests..."
& $Python -m pytest tests/ -q --json-report --json-report-file=$ResultsFile
if ($LASTEXITCODE -ne 0) {
    Write-Error "Offline pytest run failed with exit code $LASTEXITCODE."
    exit $LASTEXITCODE
}

Write-Host "Generating evaluation report from offline results..."
& $Python scripts/generate_evaluation_report.py --results $ResultsFile --output $ReportFile
if ($LASTEXITCODE -ne 0) {
    exit $LASTEXITCODE
}

Write-Host "Offline evaluation run completed successfully."
exit 0
