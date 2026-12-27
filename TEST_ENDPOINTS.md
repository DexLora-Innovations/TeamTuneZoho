# 🧪 Testing Vercel Deployment Endpoints

## Quick Test Commands

After your app is deployed to Vercel, replace `https://your-app.vercel.app` with your actual Vercel URL.

### Using cURL (Linux/Mac/Git Bash)

```bash
# Test root endpoint
curl https://your-app.vercel.app/

# Test health endpoint
curl https://your-app.vercel.app/health

# Test ping endpoint
curl https://your-app.vercel.app/ping
```

### Using PowerShell (Windows)

```powershell
# Test root endpoint
Invoke-RestMethod -Uri "https://your-app.vercel.app/" -Method Get

# Test health endpoint
Invoke-RestMethod -Uri "https://your-app.vercel.app/health" -Method Get

# Test ping endpoint
Invoke-RestMethod -Uri "https://your-app.vercel.app/ping" -Method Get
```

### Using Test Scripts

#### Bash Script (Linux/Mac/Git Bash)
```bash
chmod +x test_endpoints.sh
./test_endpoints.sh https://your-app.vercel.app
```

#### PowerShell Script (Windows)
```powershell
.\test_endpoints.ps1 -BaseUrl "https://your-app.vercel.app"
```

---

## Expected Responses

### 1. Root Endpoint (`GET /`)

**Expected Response:**
```json
{
  "app": "WorkforceAIGhost",
  "version": "3.0.0",
  "status": "running",
  "backend": "FastAPI",
  "message": "HR Backend Online 🔥"
}
```

**Status Code:** `200 OK`

---

### 2. Health Endpoint (`GET /health`)

**Expected Response:**
```json
{
  "health": "ok"
}
```

**Status Code:** `200 OK`

---

### 3. Ping Endpoint (`GET /ping`)

**Expected Response:**
```json
{
  "ok": true
}
```

**Status Code:** `200 OK`

---

## Testing Checklist

After deployment, verify:

- [ ] Root endpoint (`/`) returns app info
- [ ] Health endpoint (`/health`) returns `{"health": "ok"}`
- [ ] Ping endpoint (`/ping`) returns `{"ok": true}`
- [ ] All endpoints return HTTP 200 status
- [ ] Response times are reasonable (< 2 seconds)
- [ ] No CORS errors in browser console
- [ ] No 500 errors in Vercel logs

---

## Troubleshooting

### If endpoints return 500 errors:

1. **Check Vercel Logs**
   - Go to Vercel Dashboard → Your Project → Deployments
   - Click latest deployment → Functions → View Logs
   - Look for error messages

2. **Check Environment Variables**
   - Verify `MONGO_URI` is set (NOT `MONGO_URL`)
   - Verify `GEMINI_API_KEY` is set
   - Verify `CLIQ_INCOMING_URL` is set

3. **Common Issues:**
   - ❌ "MONGO_URI not found" → Set environment variable
   - ❌ "MongoDB connection failed" → Check connection string
   - ❌ "Module not found" → Check requirements.txt
   - ❌ "Import error" → Check file structure

### If endpoints return 404:

- Check `vercel.json` routes configuration
- Verify `api/index.py` exists
- Check deployment logs for build errors

### If endpoints timeout:

- Check `maxDuration` in `vercel.json` (currently 10 seconds)
- Verify database connection is working
- Check for long-running operations

---

## Advanced Testing

### Test with Headers

```bash
# Test with verbose output
curl -v https://your-app.vercel.app/health

# Test with custom headers
curl -H "Content-Type: application/json" https://your-app.vercel.app/ping
```

### Test API Routes

```bash
# Test Cliq webhook endpoint (POST)
curl -X POST https://your-app.vercel.app/cliq/webhook \
  -H "Content-Type: application/json" \
  -d '{"message": {"text": "test"}}'

# Test analytics endpoint
curl https://your-app.vercel.app/analytics/text
```

---

## Browser Testing

1. Open your Vercel URL in a browser
2. Navigate to:
   - `https://your-app.vercel.app/` → Should show JSON response
   - `https://your-app.vercel.app/health` → Should show `{"health": "ok"}`
   - `https://your-app.vercel.app/ping` → Should show `{"ok": true}`

3. Open browser DevTools (F12) → Network tab
4. Check for:
   - ✅ Status 200
   - ✅ Response time < 2s
   - ✅ No CORS errors
   - ✅ Correct JSON response

---

## Automated Testing

### Using Postman

1. Import collection:
   - Create new collection
   - Add requests for `/`, `/health`, `/ping`
   - Set base URL to your Vercel app URL

2. Run collection:
   - Click "Run" → Select all requests
   - Verify all tests pass

### Using JavaScript (Node.js)

```javascript
const BASE_URL = 'https://your-app.vercel.app';

async function testEndpoints() {
  const endpoints = ['/', '/health', '/ping'];
  
  for (const endpoint of endpoints) {
    try {
      const response = await fetch(`${BASE_URL}${endpoint}`);
      const data = await response.json();
      console.log(`✅ ${endpoint}:`, data);
    } catch (error) {
      console.error(`❌ ${endpoint}:`, error);
    }
  }
}

testEndpoints();
```

---

## Success Criteria

✅ **All tests pass if:**
- All endpoints return HTTP 200
- Responses match expected JSON format
- No errors in Vercel logs
- Response times are acceptable
- CORS is working (if testing from browser)

---

## Next Steps After Testing

Once endpoints are working:

1. ✅ Test API routes (`/cliq/webhook`, `/analytics/*`)
2. ✅ Verify MongoDB connection in logs
3. ✅ Test webhook integrations
4. ✅ Monitor error rates
5. ✅ Set up monitoring/alerts

---

**Remember:** Replace `https://your-app.vercel.app` with your actual Vercel deployment URL!

