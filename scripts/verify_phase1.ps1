# Run in PowerShell from the project root.
$ErrorActionPreference = 'Stop'
Write-Host "Installing development dependencies..." -ForegroundColor Cyan
py -m pip install -r requirements-dev.txt
if ($LASTEXITCODE -ne 0) { throw 'Package installation failed.' }
Write-Host "Running automated tests..." -ForegroundColor Cyan
py -m pytest
if ($LASTEXITCODE -ne 0) { throw 'Tests failed; fix them before presenting.' }
Write-Host "All automated checks passed. Start the app with: py app.py" -ForegroundColor Green
