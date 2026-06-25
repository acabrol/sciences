param(
    [string]$Python = "python",
    [string]$Extras = "all"
)

$ErrorActionPreference = "Stop"

& $Python -m venv .venv
& .\.venv\Scripts\python.exe -m pip install --upgrade pip
& .\.venv\Scripts\python.exe -m pip install -e ".[$Extras]"

Write-Host "Environnement prêt."
Write-Host "Activation : .\.venv\Scripts\Activate.ps1"
Write-Host "Vérification : mathlab doctor"
