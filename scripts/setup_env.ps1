# Create (or recreate) the project virtual environment in .venv and install requirements.txt.
# Usage (PowerShell, from anywhere): .\scripts\setup_env.ps1 [-Recreate]
param(
    [switch]$Recreate
)
$ErrorActionPreference = "Stop"

$RepoRoot = Split-Path -Parent $PSScriptRoot
$VenvDir = Join-Path $RepoRoot ".venv"
$MinVersion = [Version]"3.10"

# Find a Python interpreter: the "py" launcher first, then python
$Py = $null
foreach ($candidate in @("py", "python", "python3")) {
    if (Get-Command $candidate -ErrorAction SilentlyContinue) { $Py = $candidate; break }
}
if (-not $Py) {
    Write-Error "Python not found. Install Python $MinVersion+ from python.org (tick 'Add to PATH')."
}

# Check the version
$VersionText = & $Py -c "import sys; print('.'.join(map(str, sys.version_info[:2])))"
if ([Version]$VersionText -lt $MinVersion) {
    Write-Error "Python $MinVersion+ required, found $VersionText."
}
Write-Host "Using Python $VersionText ($Py)"

# Create the environment
if ((Test-Path $VenvDir) -and $Recreate) {
    Write-Host "Removing existing $VenvDir"
    Remove-Item -Recurse -Force $VenvDir
}
if (-not (Test-Path $VenvDir)) {
    Write-Host "Creating virtual environment in $VenvDir"
    & $Py -m venv $VenvDir
} else {
    Write-Host "Reusing existing $VenvDir (pass -Recreate to rebuild it)"
}

$VPy = Join-Path $VenvDir "Scripts\python.exe"
Write-Host "Upgrading pip"
& $VPy -m pip install --upgrade pip --quiet
Write-Host "Installing requirements.txt"
& $VPy -m pip install -r (Join-Path $RepoRoot "requirements.txt")
if ($LASTEXITCODE -ne 0) { Write-Error "pip install failed." }

Write-Host ""
Write-Host "Done. Activate the environment with:"
Write-Host "    .\.venv\Scripts\Activate.ps1"
