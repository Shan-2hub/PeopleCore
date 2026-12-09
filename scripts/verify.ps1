$ErrorActionPreference = 'Stop'
Write-Host 'Checking PeopleCore service health…'
$checks = @(
  'http://localhost:3017',
  'http://localhost:4017/api/v1/health',
  'http://localhost:8017/health',
  'http://localhost:8018/health'
)
foreach ($url in $checks) {
  try { $response = Invoke-WebRequest -Uri $url -TimeoutSec 8 -UseBasicParsing; Write-Host "$($response.StatusCode) $url" }
  catch { Write-Warning "Unavailable: $url — $($_.Exception.Message)" }
}
