$ErrorActionPreference = "Stop"

$Root = Split-Path -Parent $PSScriptRoot
$Python = $env:AI_STUDENT_PYTHON
if (-not $Python) {
    $Python = "python"
}

Push-Location $Root
try {
    & $Python -m PyInstaller --noconfirm --clean --onefile --windowed `
        --name "ai学生_v5" `
        --distpath "artifacts" `
        --workpath "build/v5" `
        --specpath "build/v5" `
        "ai_student_v5.py"
}
finally {
    Pop-Location
}
