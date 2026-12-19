$ErrorActionPreference = "Stop"
$repoRoot = Split-Path -Parent $PSScriptRoot
$mobilePath = Join-Path $repoRoot "apps/mobile"

if (-not (Get-Command flutter -ErrorAction SilentlyContinue)) {
    throw "Flutter SDK was not found on PATH. Install Flutter and reopen PowerShell."
}

Push-Location $mobilePath
try {
    flutter create --platforms=android,ios --org com.englishlearning --project-name englishlearning_mobile --no-pub .
    if ($LASTEXITCODE -ne 0) {
        throw "Flutter platform bootstrap failed with exit code $LASTEXITCODE."
    }
}
finally {
    Pop-Location
}
