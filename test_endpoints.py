#!/usr/bin/env python3
"""
Test script for Vercel deployment endpoints.
Usage: python test_endpoints.py https://your-app.vercel.app
"""
import sys
import json
import requests
from typing import Optional

def test_endpoint(url: str, endpoint: str, expected_status: int = 200) -> bool:
    """Test a single endpoint."""
    full_url = f"{url.rstrip('/')}{endpoint}"
    try:
        response = requests.get(full_url, timeout=10)
        
        print(f"\n{'='*60}")
        print(f"Testing: {endpoint}")
        print(f"URL: {full_url}")
        print(f"Status: {response.status_code}")
        
        if response.status_code == expected_status:
            print("✅ Status: PASS")
            try:
                data = response.json()
                print("Response:")
                print(json.dumps(data, indent=2))
            except:
                print(f"Response: {response.text}")
            return True
        else:
            print(f"❌ Status: FAIL (expected {expected_status}, got {response.status_code})")
            print(f"Response: {response.text}")
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Error: {e}")
        return False


def main():
    """Run all endpoint tests."""
    base_url = sys.argv[1] if len(sys.argv) > 1 else "https://your-app.vercel.app"
    
    print("🧪 Testing Vercel Deployment Endpoints")
    print("="*60)
    print(f"Base URL: {base_url}")
    
    results = []
    
    # Test root endpoint
    results.append(("GET /", test_endpoint(base_url, "/")))
    
    # Test health endpoint
    results.append(("GET /health", test_endpoint(base_url, "/health")))
    
    # Test ping endpoint
    results.append(("GET /ping", test_endpoint(base_url, "/ping")))
    
    # Summary
    print("\n" + "="*60)
    print("📊 Test Summary")
    print("="*60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for endpoint, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status}: {endpoint}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! Deployment is working correctly.")
        return 0
    else:
        print(f"\n⚠️ {total - passed} test(s) failed. Check your deployment.")
        return 1


if __name__ == "__main__":
    sys.exit(main())

