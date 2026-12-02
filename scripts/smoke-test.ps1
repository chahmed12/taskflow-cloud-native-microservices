$ErrorActionPreference = 'Stop'
$base = 'http://localhost:8080'

function Invoke-Json($method, $url, $body=$null) {
  $params = @{ Method=$method; Uri=$url; TimeoutSec=10 }
  if ($body) { $params.ContentType='application/json'; $params.Body=$body }
  return Invoke-RestMethod @params
}

Write-Host "== Health checks =="
Invoke-Json GET "$base/health" | ConvertTo-Json -Compress
Invoke-Json GET "$base/users/health" | ConvertTo-Json -Compress
Invoke-Json GET "$base/tasks/health" | ConvertTo-Json -Compress

Write-Host "== Create user =="
$user = Invoke-Json POST "$base/users/users" '{"name":"Alice","email":"alice@example.com"}'
$user | ConvertTo-Json -Compress

Write-Host "== Create task =="
$taskBody = @{ title='Préparer démo'; owner_id=$user.id; status='todo' } | ConvertTo-Json -Compress
$task = Invoke-Json POST "$base/tasks/tasks" $taskBody
$task | ConvertTo-Json -Compress

Write-Host "== List =="
Invoke-Json GET "$base/users/users" | ConvertTo-Json -Compress
Invoke-Json GET "$base/tasks/tasks" | ConvertTo-Json -Compress

Write-Host "SMOKE TEST OK"