param(
    [string]$Python = "python",
    [string]$DeepEval = "deepeval",
    [string]$TestPath = "evaluations",
    [string]$ResultsFile = "tests/results/evaluation.json",
    [string]$ReportFile = "reports/evaluation-report.md"
)

$ErrorActionPreference = "Stop"

# Verify Python is installed.
if (-not (Get-Command $Python -ErrorAction SilentlyContinue)) {
    Write-Error "Python executable '$Python' was not found. Install Python 3.12+ first."
    exit 1
}

# Verify DeepEval is installed.
if (-not (Get-Command $DeepEval -ErrorAction SilentlyContinue)) {
    Write-Error "DeepEval executable '$DeepEval' was not found. Install it via 'pip install deepeval==4.3.6'."
    exit 1
}

# Enable live evaluations for this run.
$env:DEEPEVAL_RUN_LIVE = "1"
$env:DEEPEVAL_JUDGE_MODEL = if ($env:DEEPEVAL_JUDGE_MODEL) { $env:DEEPEVAL_JUDGE_MODEL } else { "gpt-4o-mini" }

# Verify DEEPEVAL_RUN_LIVE is enabled.
if ($env:DEEPEVAL_RUN_LIVE -notmatch "^(1|true|yes|on)$") {
    Write-Error "DEEPEVAL_RUN_LIVE must be enabled (1/true/yes/on) for live evaluations."
    exit 1
}

# Verify the evaluation provider key exists without printing it.
$apiKey = $env:OPENAI_API_KEY
if (-not $apiKey) {
    Write-Error "OpenAI API key is missing. Set OPENAI_API_KEY in the environment."
    exit 1
}

Write-Host "Running live LLM-as-a-judge evaluations via DeepEval..."
& $DeepEval test run $TestPath
$deepevalExitCode = $LASTEXITCODE
if ($deepevalExitCode -ne 0) {
    Write-Error "DeepEval evaluation run failed with exit code $deepevalExitCode."
    exit $deepevalExitCode
}

# Generate a report only from a real result file; never fabricate scores.
if (-not (Test-Path $ResultsFile)) {
    Write-Error "DeepEval result file not found: $ResultsFile. Report not generated."
    exit 1
}

Write-Host "Generating evaluation report from DeepEval results..."
& $Python scripts/generate_evaluation_report.py --results $ResultsFile --output $ReportFile
$reportExitCode = $LASTEXITCODE
if ($reportExitCode -ne 0) {
    Write-Error "Report generation failed with exit code $reportExitCode."
    exit $reportExitCode
}

Write-Host "Live LLM evaluation workflow completed successfully."
exit 0
" path">
C:\Users\Souq AL_Bostan\Projects\my-first-project\deepeval-llm-evaluation-portfolio\scripts\run_llm_evaluations.ps1