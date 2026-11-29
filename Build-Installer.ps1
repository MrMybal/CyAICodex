param(
    [string]$EnginePath = $env:CYINSTALLER_ENGINE_DIR,
    [string]$SigningKey = $env:CYINSTALLER_SIGNING_KEY_PATH,
    [string]$Previous = '',
    [string]$Output = '',
    [switch]$SkipAppBuild
)
$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
if (-not $EnginePath) { throw 'Pass -EnginePath pointing to a trusted cyinstall.exe (or its directory), with cyinstall-ui.exe alongside it.' }
if (Test-Path -LiteralPath $EnginePath -PathType Container) { $EnginePath = Join-Path $EnginePath 'cyinstall.exe' }
$EnginePath = (Resolve-Path -LiteralPath $EnginePath).Path
$engineInfo = & $EnginePath --json info | ConvertFrom-Json
if ($LASTEXITCODE -ne 0 -or $engineInfo.protocol -ne 1 -or $engineInfo.engine_version -ne '0.1.0') { throw 'This integration expects trusted CyInstaller 0.1.0 / protocol 1.' }
if (-not (Test-Path -LiteralPath (Join-Path (Split-Path $EnginePath) 'cyinstall-ui.exe'))) { throw 'The corresponding cyinstall-ui.exe is required.' }
if (-not $SigningKey) { $SigningKey = Join-Path $env:LOCALAPPDATA 'CyAICodex\signing\cyinstaller\publisher.key' }
$SigningKey = (Resolve-Path -LiteralPath $SigningKey).Path
$repositoryPath = (Get-Item -LiteralPath $PSScriptRoot).FullName.TrimEnd('\') + '\'
if ($SigningKey.StartsWith($repositoryPath, [StringComparison]::OrdinalIgnoreCase)) { throw 'Keep the publisher private key outside the repository.' }
$version = & '.\.venv\Scripts\python.exe' -c 'from skills import __version__; print(__version__)'
if ($LASTEXITCODE -ne 0) { throw 'Cannot read application version.' }
if (-not $Output) { $Output = Join-Path $PSScriptRoot "dist\releases\v$version" }
& $EnginePath --json manifest validate '.cyinstaller\cyinstaller.json'
if ($LASTEXITCODE -ne 0) { throw 'Invalid CyInstaller manifest.' }
if (-not $SkipAppBuild) { & "$PSScriptRoot\Build-App.ps1" }
if (-not (Test-Path -LiteralPath 'dist\CyAICodex\Documentation\Documentation.html')) { throw 'Build the complete application and documentation first.' }
if (Test-Path -LiteralPath 'dist\CyAICodex\_cyinstall') { throw 'Do not fabricate _cyinstall in the application payload.' }
$releaseArguments = @('--json', 'release', '--manifest', '.cyinstaller\cyinstaller.json', '--changelog', 'CHANGELOG.md', '--app-dir', 'dist\CyAICodex', '--version', $version, '--out', $Output, '--key', $SigningKey)
if ($Previous) { $releaseArguments += @('--previous', (Resolve-Path -LiteralPath $Previous).Path) }
& $EnginePath @releaseArguments
if ($LASTEXITCODE -ne 0) { throw 'Signed CyInstaller release generation failed.' }
Write-Host "Signed offline/web setups, payload, engine, manifest, signatures and checksums: $Output"
Write-Host 'Publish every generated file together. Keep the same app.id and publisher key for future versions.'
