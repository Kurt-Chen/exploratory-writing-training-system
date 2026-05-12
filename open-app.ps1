param(
  [switch]$NoPrompt
)

$ErrorActionPreference = "Stop"

$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$port = 5173
$url = "http://localhost:$port"

function Test-AppPort {
  try {
    $response = Invoke-WebRequest -UseBasicParsing -Uri $url -TimeoutSec 2
    return $response.StatusCode -eq 200
  } catch {
    return $false
  }
}

if (-not (Test-AppPort)) {
  $node = "C:\Program Files\nodejs\node.exe"
  if (-not (Test-Path -LiteralPath $node)) {
    $node = "node"
  }

  Start-Process -FilePath $node -ArgumentList "server.mjs" -WorkingDirectory $root -WindowStyle Hidden
  Start-Sleep -Seconds 1
}

if (-not (Test-AppPort)) {
  throw "App did not start on $url"
}

if (-not $NoPrompt) {
  Start-Process $url
}

Write-Host "Exploratory Writing Trainer is running at $url"
