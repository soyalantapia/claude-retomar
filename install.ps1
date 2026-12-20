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
    Write-Host 'retomar needs Python 3.8 or newer. Install it from https://www.python.org/downloads/ and run this again.'
    exit 1
}

New-Item -ItemType Directory -Force -Path $Dest | Out-Null
$Tmp = Join-Path ([System.IO.Path]::GetTempPath()) ('retomar-' + [guid]::NewGuid())
New-Item -ItemType Directory -Path $Tmp | Out-Null
Invoke-WebRequest "$Repo/skill/retomar/retomar.py" -OutFile (Join-Path $Tmp 'retomar.py') -UseBasicParsing
Invoke-WebRequest "$Repo/skill/retomar/SKILL.md" -OutFile (Join-Path $Tmp 'SKILL.md') -UseBasicParsing
& $Py -m py_compile (Join-Path $Tmp 'retomar.py')
if ($LASTEXITCODE -ne 0) { Write-Host 'The downloaded file does not run. Nothing was installed.'; exit 1 }
Copy-Item (Join-Path $Tmp '*') $Dest -Force
Remove-Item $Tmp -Recurse -Force

Write-Host ''
Write-Host "retomar is installed in $Dest"
Write-Host 'Open any Claude Code chat and type:  /retomar'
Write-Host 'It updates itself from GitHub once a day. To turn that off, set RETOMAR_NO_UPDATE=1'
