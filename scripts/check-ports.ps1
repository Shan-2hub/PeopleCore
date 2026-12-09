$ports = @(3017,4017,8017,8018,5447,6397)
$used = Get-NetTCPConnection -State Listen -ErrorAction SilentlyContinue | Where-Object { $ports -contains $_.LocalPort } | Select-Object -ExpandProperty LocalPort -Unique
if ($used) { Write-Host "Ports already in use: $($used -join ', ')" -ForegroundColor Yellow; Write-Host 'Change the corresponding host port values in .env before docker compose up.' } else { Write-Host 'PeopleCore host ports are available.' -ForegroundColor Green }
