# Builds the package to upload to the Microsoft Store. It isn't signed, because the Store does that.
# Usage: powershell -ExecutionPolicy Bypass -File store\build.ps1
#Requires -Version 5.1
$ErrorActionPreference = 'Stop'

$root = Split-Path $PSScriptRoot
$project = "$root\src\Codewood"
[xml]$manifest = Get-Content "$project\Package.appxmanifest" -Encoding UTF8
$identity = $manifest.Package.Identity
if ($identity.Publisher -eq 'CN=Codewood') {
    Write-Warning 'The Store will refuse this package: Package.appxmanifest does not have the identity from Partner Center yet. See store\README.md.'
}

$output = "$PSScriptRoot\output"
if (Test-Path $output) { Remove-Item $output -Recurse -Force }
New-Item -ItemType Directory "$output\packages" | Out-Null

foreach ($platform in 'x64', 'x86', 'ARM64') {
    dotnet publish $project -c Release -r "win-$($platform.ToLower())" --self-contained -p:Platform=$platform `
        -p:GenerateAppxPackageOnBuild=true -p:AppxBundle=Never -p:AppxPackageDir="$output\$platform\" -p:AppxPackageSigningEnabled=false
    if ($LASTEXITCODE) { throw "The app could not be built for $platform." }
    $package = @(Get-ChildItem "$output\$platform" -Recurse -Filter *.msix | Where-Object FullName -NotMatch 'Dependencies')
    if ($package.Count -ne 1) { throw "Expected 1 package for $platform, but there are $($package.Count)." }
    Move-Item $package[0].FullName "$output\packages\Codewood_$platform.msix"
    Remove-Item "$output\$platform" -Recurse -Force
}

# One file for all kinds of computers.
[xml]$csproj = Get-Content "$project\Codewood.csproj" -Encoding UTF8
$version = ($csproj.Project.ItemGroup.PackageReference | Where-Object Include -eq 'Microsoft.Windows.SDK.BuildTools').Version
$packages = (dotnet nuget locals global-packages --list) -replace '^global-packages: ', ''
$tool = Get-ChildItem "$packages\microsoft.windows.sdk.buildtools\$version\bin" -Recurse -Filter makeappx.exe | Where-Object FullName -Match '\\x64\\' | Select-Object -First 1
& $tool.FullName bundle /d "$output\packages" /p "$output\Codewood_$($identity.Version).msixbundle" /bv $identity.Version
if ($LASTEXITCODE) { throw 'The packages could not be put together.' }

Write-Host "Upload $output\Codewood_$($identity.Version).msixbundle to Partner Center."
