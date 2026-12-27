# PowerShell test script for Vercel deployment endpoints
# Usage: .\test_endpoints.ps1 -BaseUrl "https://your-app.vercel.app"

param(
    [string]$BaseUrl = "https://your-app.vercel.app"
)

Write-Host "🧪 Testing Vercel Deployment Endpoints" -ForegroundColor Cyan
Write-Host "======================================" -ForegroundColor Cyan
Write-Host "Base URL: $BaseUrl" -ForegroundColor Yellow
Write-Host ""

# Test root endpoint
Write-Host "1️⃣ Testing GET /" -ForegroundColor Green
Write-Host "----------------" -ForegroundColor Gray
try {
    $response = Invoke-RestMethod -Uri "$BaseUrl/" -Method Get -ErrorAction Stop
    $response | ConvertTo-Json -Depth 10
} catch {
    Write-Host "❌ Error: $_" -ForegroundColor Red
    Write-Host "Status Code: $($_.Exception.Response.StatusCode.value__)" -ForegroundColor Red
}
Write-Host ""

# Test health endpoint
Write-Host "2️⃣ Testing GET /health" -ForegroundColor Green
Write-Host "----------------------" -ForegroundColor Gray
try {
    $response = Invoke-RestMethod -Uri "$BaseUrl/health" -Method Get -ErrorAction Stop
    $response | ConvertTo-Json -Depth 10
} catch {
    Write-Host "❌ Error: $_" -ForegroundColor Red
    Write-Host "Status Code: $($_.Exception.Response.StatusCode.value__)" -ForegroundColor Red
}
Write-Host ""

# Test ping endpoint
Write-Host "3️⃣ Testing GET /ping" -ForegroundColor Green
Write-Host "--------------------" -ForegroundColor Gray
try {
    $response = Invoke-RestMethod -Uri "$BaseUrl/ping" -Method Get -ErrorAction Stop
    $response | ConvertTo-Json -Depth 10
} catch {
    Write-Host "❌ Error: $_" -ForegroundColor Red
    Write-Host "Status Code: $($_.Exception.Response.StatusCode.value__)" -ForegroundColor Red
}
Write-Host ""

# Test with status codes
Write-Host "4️⃣ Testing HTTP Status Codes" -ForegroundColor Green
Write-Host "------------------------------" -ForegroundColor Gray
try {
    $rootStatus = (Invoke-WebRequest -Uri "$BaseUrl/" -Method Get -UseBasicParsing -ErrorAction Stop).StatusCode
    Write-Host "Root endpoint: HTTP $rootStatus" -ForegroundColor $(if ($rootStatus -eq 200) { "Green" } else { "Red" })
} catch {
    Write-Host "Root endpoint: ❌ Failed" -ForegroundColor Red
}

try {
    $healthStatus = (Invoke-WebRequest -Uri "$BaseUrl/health" -Method Get -UseBasicParsing -ErrorAction Stop).StatusCode
    Write-Host "Health endpoint: HTTP $healthStatus" -ForegroundColor $(if ($healthStatus -eq 200) { "Green" } else { "Red" })
} catch {
    Write-Host "Health endpoint: ❌ Failed" -ForegroundColor Red
}

try {
    $pingStatus = (Invoke-WebRequest -Uri "$BaseUrl/ping" -Method Get -UseBasicParsing -ErrorAction Stop).StatusCode
    Write-Host "Ping endpoint: HTTP $pingStatus" -ForegroundColor $(if ($pingStatus -eq 200) { "Green" } else { "Red" })
} catch {
    Write-Host "Ping endpoint: ❌ Failed" -ForegroundColor Red
}

Write-Host ""
Write-Host "✅ Testing complete!" -ForegroundColor Green

