# Environment Variables Checklist for Vercel Deployment

## Complete Environment Variables Analysis

This document lists ALL environment variables required and optional for the WorkforceAIGhost FastAPI application.

---

## ✅ REQUIRED Environment Variables (MUST SET)

These variables are **mandatory** and will cause runtime errors if missing:

### 1. `MONGO_URI` ⚠️ CRITICAL
- **Purpose**: MongoDB Atlas connection string
- **Used in**: `app/utils/config.py`, `app/database/mongo.py`
- **Format**: `mongodb+srv://<username>:<password>@<cluster>/<database>`
- **Example**: 
  ```
  MONGO_URI=mongodb+srv://<username>:<password>@<cluster>/<database>
  ```
- **Note**: Database name can be extracted from URI or defaults to "workforceai"
- **Status**: ⚠️ **MISSING** - You mentioned `MONGO_URL` but code expects `MONGO_URI`

### 2. `GEMINI_API_KEY` ⚠️ CRITICAL
- **Purpose**: Google Gemini AI API key for HR analysis features
- **Used in**: `app/utils/config.py`, `app/services/gemini_service.py`
- **Format**: String (API key from Google AI Studio)
- **Example**: 
  ```
  GEMINI_API_KEY=your_gemini_api_key_here
  ```
- **Status**: ⚠️ **MISSING** - Required for all AI features

### 3. `CLIQ_INCOMING_URL` ⚠️ CRITICAL
- **Purpose**: Zoho Cliq incoming webhook URL for sending alerts
- **Used in**: `app/utils/config.py`, `app/services/cliq_service.py`, `app/services/py_cliq_service.py`
- **Format**: HTTPS URL
- **Example**: 
  ```
  CLIQ_INCOMING_URL=https://cliq.zoho.com/incomingwebhook/xxxxx/xxxxx-xxxx-xxxx-xxxx-xxxxx
  ```
- **Status**: ⚠️ **MISSING** - Required for webhook alerts

---

## 🔧 OPTIONAL Environment Variables (Recommended)

These have defaults but can be customized:

### 4. `APP_NAME`
- **Purpose**: Application name for logging
- **Default**: `"WorkforceAIGhost"`
- **Used in**: `app/utils/config.py`
- **Required**: ❌ No (has default)
- **Recommendation**: Set if you want custom branding

### 5. `APP_VERSION`
- **Purpose**: Application version for logging
- **Default**: `"1.0.0"`
- **Used in**: `app/utils/config.py`
- **Required**: ❌ No (has default)
- **Recommendation**: Set to match your actual version

### 6. `DEBUG`
- **Purpose**: Enable debug mode
- **Default**: `false`
- **Used in**: `app/utils/config.py`
- **Required**: ❌ No (has default)
- **Recommendation**: Set to `true` for development, `false` for production

---

## ❌ NOT REQUIRED (Hardcoded or Not Used)

### CORS Settings
- **Status**: Hardcoded in `app/main.py`
- **Value**: `allow_origins=["*"]` (allows all origins)
- **Action**: No env var needed - currently allows all origins
- **Note**: If you need to restrict origins, you would need to modify `app/main.py` and add `CORS_ORIGINS` env var

### Database Name
- **Status**: Extracted from `MONGO_URI` or defaults to `"workforceai"`
- **Action**: No separate `MONGO_DB` or `DATABASE_NAME` env var needed
- **Note**: Database name is parsed from the URI connection string

### Authentication/Security
- **Status**: No JWT, SECRET_KEY, or authentication found in codebase
- **Action**: No auth-related env vars needed
- **Note**: Application uses webhook-based authentication via Zoho Cliq

---

## 🚨 CRITICAL ISSUE FOUND

### Variable Name Mismatch
- **You mentioned**: `MONGO_URL` 
- **Code expects**: `MONGO_URI`
- **Impact**: ⚠️ **WILL CAUSE RUNTIME ERROR**
- **Fix**: Use `MONGO_URI` (not `MONGO_URL`) in Vercel dashboard

---

## 📋 Vercel Deployment Checklist

### Step 1: Set Required Variables
Go to Vercel Dashboard → Your Project → Settings → Environment Variables

Add these **3 REQUIRED** variables:

```
MONGO_URI=mongodb+srv://<username>:<password>@<cluster>/<database>
GEMINI_API_KEY=your_gemini_api_key_here
CLIQ_INCOMING_URL=https://cliq.zoho.com/incomingwebhook/your_webhook_token
```

### Step 2: Set Optional Variables (Recommended)
```
APP_NAME=WorkforceAIGhost
APP_VERSION=3.0.0
DEBUG=false
```

### Step 3: Apply to All Environments
- ✅ Production
- ✅ Preview
- ✅ Development

---

## 🔍 Verification Steps

### 1. Check Current Variables
In Vercel Dashboard, verify you have:
- ✅ `MONGO_URI` (NOT `MONGO_URL`)
- ✅ `GEMINI_API_KEY`
- ✅ `CLIQ_INCOMING_URL`

### 2. Test Deployment
After setting variables, deploy and check logs for:
- ✅ "✅ MongoDB connected (lazy init)"
- ✅ "✅ Successfully connected to MongoDB Atlas!"
- ❌ "❌ MongoDB connection failed" (if MONGO_URI is wrong)

### 3. Test Endpoints
- `GET /health` - Should return `{"health": "ok"}`
- `GET /ping` - Should return `{"ok": true}`
- `POST /alerts/test` - Should send test alert to Cliq

---

## 📝 Environment Variables Summary Table

| Variable | Required | Default | Used In | Status |
|----------|----------|---------|---------|--------|
| `MONGO_URI` | ✅ YES | None | `config.py`, `mongo.py` | ⚠️ **MISSING/WRONG NAME** |
| `GEMINI_API_KEY` | ✅ YES | None | `config.py`, `gemini_service.py` | ⚠️ **MISSING** |
| `CLIQ_INCOMING_URL` | ✅ YES | None | `config.py`, `cliq_service.py` | ⚠️ **MISSING** |
| `APP_NAME` | ❌ No | `"WorkforceAIGhost"` | `config.py` | Optional |
| `APP_VERSION` | ❌ No | `"1.0.0"` | `config.py` | Optional |
| `DEBUG` | ❌ No | `false` | `config.py` | Optional |

---

## 🛠️ Quick Fix Commands

### For Vercel CLI (if using):
```bash
vercel env add MONGO_URI
vercel env add GEMINI_API_KEY
vercel env add CLIQ_INCOMING_URL
```

### For Vercel Dashboard:
1. Go to: Project Settings → Environment Variables
2. Add each variable with its value
3. Select environments (Production, Preview, Development)
4. Save and redeploy

---

## ⚠️ Common Errors and Solutions

### Error: "MONGO_URI not found"
- **Cause**: Variable not set or wrong name (`MONGO_URL` instead of `MONGO_URI`)
- **Fix**: Set `MONGO_URI` in Vercel dashboard

### Error: "GEMINI_API_KEY not found"
- **Cause**: Variable not set
- **Fix**: Get API key from [Google AI Studio](https://makersuite.google.com/app/apikey) and set in Vercel

### Error: "CLIQ_INCOMING_URL not found"
- **Cause**: Variable not set
- **Fix**: Get webhook URL from Zoho Cliq and set in Vercel

### Error: "MongoDB connection failed"
- **Cause**: Invalid `MONGO_URI` format or network issues
- **Fix**: Verify connection string format and MongoDB Atlas network access

---

## 📚 Additional Notes

1. **Case Sensitivity**: Pydantic BaseSettings is configured with `case_sensitive = False`, so `MONGO_URI` and `mongo_uri` both work.

2. **Extra Variables**: The config allows extra variables (`extra = "allow"`), so additional env vars won't cause errors.

3. **Database Name**: The database name is automatically extracted from `MONGO_URI`. If not found, it defaults to `"workforceai"`.

4. **Serverless Optimization**: Database connections are lazy-loaded for Vercel serverless functions, so connection errors won't crash the app on startup.

---

## ✅ Final Checklist

Before deploying to Vercel:

- [ ] Set `MONGO_URI` (NOT `MONGO_URL`)
- [ ] Set `GEMINI_API_KEY`
- [ ] Set `CLIQ_INCOMING_URL`
- [ ] (Optional) Set `APP_NAME`
- [ ] (Optional) Set `APP_VERSION`
- [ ] (Optional) Set `DEBUG=false` for production
- [ ] Apply variables to all environments
- [ ] Test deployment
- [ ] Verify endpoints work
- [ ] Check logs for connection success

---

**Last Updated**: Based on codebase scan of all Python files
**Total Required Variables**: 3
**Total Optional Variables**: 3

