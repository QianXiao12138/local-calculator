# Build Calculator.exe (Windows)
$ErrorActionPreference = "Stop"
& "$PSScriptRoot\.venv\Scripts\pyinstaller.exe" --onefile --windowed --name Calculator "$PSScriptRoot\src\app.py"
Write-Host "Done: dist\Calculator.exe"
