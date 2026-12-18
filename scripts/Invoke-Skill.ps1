<#
.SYNOPSIS
PowerShell runner for standalone skill repository doc-readme-open-source-excellence.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/doc-readme-open-source-excellence'
)

$ErrorActionPreference = 'Stop'
$SkillId = '401'
$SkillSlug = 'doc-readme-open-source-excellence'
$RepoUrl = 'https://github.com/vbc-official/doc-readme-open-source-excellence.git'

$RequiredInputs = @(
    @{ Field = 'Project Name & One-Liner'; Detail = 'Exact package or repository name and a single-sentence statement of what problem it solves and for whom.' },
    @{ Field = 'Target Audience & Runtime'; Detail = 'Primary user persona (e.g., Node.js backend engineers) and supported OS, language, or runtime versions.' },
    @{ Field = 'Install & Quickstart Code'; Detail = 'Verified package manager commands and a minimal, self-contained runnable snippet with expected output.' },
    @{ Field = 'License & Community Links'; Detail = 'SPDX license identifier, issue tracker URL, and link to CONTRIBUTING.md or SECURITY.md if present.' }
)
$Checklist = @(
    'Complete `README.md` with hero block, prerequisites, install commands, quickstart, config table, and footer.',
    'Verified that every shell and code snippet runs cleanly on a fresh environment.',
    'Confirmed all relative links (`docs/`, `CONTRIBUTING.md`, `LICENSE`) resolve to existing files.',
    'Checked Markdown rendering for clean headings, fenced language tags, and ASCII-only punctuation.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Writing Clear, High-Adoption Open-Source READMEs and Quickstarts'
            Category = 'Technical & Business Writing'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
