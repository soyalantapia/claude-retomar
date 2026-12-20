# Installs (or updates) the retomar skill for Claude Code on Windows.
#
# One command, in PowerShell:
#   irm https://raw.githubusercontent.com/soyalantapia/claude-retomar/main/install.ps1 | iex
$ErrorActionPreference = 'Stop'

$Repo = 'https://raw.githubusercontent.com/soyalantapia/claude-retomar/main'
$Base = if ($env:CLAUDE_CONFIG_DIR) { $env:CLAUDE_CONFIG_DIR } else { Join-Path $HOME '.claude' }
$Dest = Join-Path $Base 'skills\retomar'

$Py = $null
foreach ($candidate in @('py', 'python', 'python3')) {
    if (Get-Command $candidate -ErrorAction SilentlyContinue) {
        & $candidate -c 'import sys; sys.exit(0 if sys.version_info >= (3, 8) else 1)' 2>$null
        if ($LASTEXITCODE -eq 0) { $Py = $candidate; break }
    }
}
if (-not $Py) {
    Write-Host 'Falta Python 3.8 o mas nuevo. Instalalo desde https://www.python.org/downloads/ y en la primera pantalla tilda "Add python.exe to PATH". Despues volve a correr esto.'
    Write-Host 'retomar needs Python 3.8+ (tick "Add python.exe to PATH" when installing).'
    exit 1
}

New-Item -ItemType Directory -Force -Path $Dest | Out-Null
$Tmp = Join-Path ([System.IO.Path]::GetTempPath()) ('retomar-' + [guid]::NewGuid())
New-Item -ItemType Directory -Path $Tmp | Out-Null
Invoke-WebRequest "$Repo/skill/retomar/retomar.py" -OutFile (Join-Path $Tmp 'retomar.py') -UseBasicParsing
Invoke-WebRequest "$Repo/skill/retomar/SKILL.md" -OutFile (Join-Path $Tmp 'SKILL.md') -UseBasicParsing
& $Py -m py_compile (Join-Path $Tmp 'retomar.py')
if ($LASTEXITCODE -ne 0) { Write-Host 'El archivo bajado no funciona: no se instalo nada. / The downloaded file does not run.'; exit 1 }
Copy-Item (Join-Path $Tmp 'retomar.py') $Dest -Force
$Skill = Join-Path $Dest 'SKILL.md'
if ((Test-Path $Skill) -and -not (Select-String -Path $Skill -Pattern 'retomar:managed' -Quiet)) {
    Write-Host 'Deje tu SKILL.md personalizado como estaba. / Keeping your customized SKILL.md.'
} else {
    Copy-Item (Join-Path $Tmp 'SKILL.md') $Dest -Force
}
Remove-Item $Tmp -Recurse -Force

Write-Host ''
Write-Host "retomar quedo instalado en $Dest  /  retomar is installed"
Write-Host 'Cerra y volve a abrir Claude Code, abri un chat NUEVO y escribi /retomar'
Write-Host 'Close and reopen Claude Code, open a NEW chat and type /retomar'
Write-Host 'Se actualiza solo una vez por dia. Para apagarlo: RETOMAR_NO_UPDATE=1'
