#!/bin/bash
# Test script for Vercel deployment endpoints
# Usage: ./test_endpoints.sh https://your-app.vercel.app

BASE_URL="${1:-https://your-app.vercel.app}"

echo "🧪 Testing Vercel Deployment Endpoints"
echo "======================================"
echo "Base URL: $BASE_URL"
echo ""

# Test root endpoint
echo "1️⃣ Testing GET /"
echo "----------------"
curl -s "$BASE_URL/" | python -m json.tool 2>/dev/null || curl -s "$BASE_URL/"
echo ""
echo ""

# Test health endpoint
echo "2️⃣ Testing GET /health"
echo "----------------------"
curl -s "$BASE_URL/health" | python -m json.tool 2>/dev/null || curl -s "$BASE_URL/health"
echo ""
echo ""

# Test ping endpoint
echo "3️⃣ Testing GET /ping"
echo "--------------------"
curl -s "$BASE_URL/ping" | python -m json.tool 2>/dev/null || curl -s "$BASE_URL/ping"
echo ""
echo ""

# Test with verbose output
echo "4️⃣ Testing with verbose output"
echo "------------------------------"
echo "Root endpoint status:"
curl -s -o /dev/null -w "HTTP Status: %{http_code}\n" "$BASE_URL/"
echo "Health endpoint status:"
curl -s -o /dev/null -w "HTTP Status: %{http_code}\n" "$BASE_URL/health"
echo "Ping endpoint status:"
curl -s -o /dev/null -w "HTTP Status: %{http_code}\n" "$BASE_URL/ping"
echo ""

echo "✅ Testing complete!"

