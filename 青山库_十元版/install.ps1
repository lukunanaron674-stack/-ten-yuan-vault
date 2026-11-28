param([Parameter(Mandatory=$true)][string]$Target,[Parameter(Mandatory=$true)][string]$OriginalVault)
$ErrorActionPreference='Stop'
$src=$PSScriptRoot
$targetFull=[IO.Path]::GetFullPath($Target)
$originalFull=[IO.Path]::GetFullPath($OriginalVault)
if($targetFull -eq $originalFull -or $targetFull.StartsWith($originalFull.TrimEnd('\')+'\',[StringComparison]::OrdinalIgnoreCase)){throw 'Target must be isolated'}
if(Test-Path $targetFull){throw 'Target exists; do not overwrite'}
$rw=Join-Path $originalFull '.obsidian/plugins/relation-weaver'
if(!(Test-Path (Join-Path $rw 'main.js'))){throw 'Original Relation Weaver plugin missing'}
New-Item -ItemType Directory -Path $targetFull | Out-Null
Copy-Item (Join-Path $src '01_青山十元') $targetFull -Recurse
Copy-Item (Join-Path $src '青山十元数据.json') $targetFull
Copy-Item (Join-Path $src '问题状态总树.canvas') $targetFull
$plugins=Join-Path $targetFull '.obsidian/plugins'
New-Item -ItemType Directory -Path $plugins -Force|Out-Null
$rwTarget=Join-Path $plugins 'relation-weaver'
New-Item -ItemType Directory -Path $rwTarget|Out-Null
foreach($name in @('main.js','manifest.json','styles.css')){if(Test-Path (Join-Path $rw $name)){Copy-Item (Join-Path $rw $name) $rwTarget}}
Copy-Item (Join-Path $src 'plugin') (Join-Path $plugins 'qingshan-tenyuan-companion') -Recurse
@('relation-weaver','qingshan-tenyuan-companion')|ConvertTo-Json|Set-Content -Encoding UTF8 (Join-Path $targetFull '.obsidian/community-plugins.json')
Write-Host 'Isolated vault prepared. Open in Obsidian, trust plugins, set Relation Weaver charFolder to 01_青山十元 and verify parser.'
