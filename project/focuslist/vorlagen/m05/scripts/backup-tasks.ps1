# Sichert die Aufgabendatei mit Zeitstempel und gibt den Pfad der Kopie aus.
# Aufruf: pwsh scripts/backup-tasks.ps1 -Source data/tasks.json -Target backups
param(
    [string]$Source = "data/tasks.json",
    [string]$Target = "backups"
)

if (-not (Test-Path $Source)) {
    throw "Datei nicht gefunden: $Source"
}

New-Item -ItemType Directory -Force -Path $Target | Out-Null
$name = (Get-Item $Source).BaseName
$stamp = Get-Date -Format "yyyyMMdd-HHmmss"
$copy = Join-Path $Target "$name-$stamp.json"
Copy-Item $Source $copy
Write-Output $copy
