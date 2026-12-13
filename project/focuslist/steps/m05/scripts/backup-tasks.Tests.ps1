# Pester-Tests für backup-tasks.ps1
# Aufruf: pwsh -Command "Invoke-Pester scripts -Output Detailed"
Describe "backup-tasks" {
    BeforeEach {
        $script = Join-Path $PSScriptRoot "backup-tasks.ps1"
        $source = Join-Path $TestDrive "tasks.json"
        $target = Join-Path $TestDrive "backups"
        Set-Content -Path $source -Value '[{"id": 1}]'
    }

    It "legt eine Kopie mit gleichem Inhalt an" {
        $copy = & $script -Source $source -Target $target

        Test-Path $copy | Should -BeTrue
        Get-Content $copy | Should -Be '[{"id": 1}]'
    }

    It "bricht ab, wenn die Quelldatei fehlt" {
        { & $script -Source "gibt-es-nicht.json" -Target $target } | Should -Throw "Datei nicht gefunden*"
    }
}
