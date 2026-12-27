# 🚨 URGENT: Environment Variable Fix for Vercel

## CRITICAL ISSUE
**Variable Name Mismatch**: Code expects `MONGO_URI` but environment variable is named `MONGO_URL`

---

## ⚡ IMMEDIATE ACTION REQUIRED

### Step 1: Fix Variable Name in Vercel Dashboard

1. **Go to Vercel Dashboard**
   - Navigate to: https://vercel.com/dashboard
   - Select your project: `workforceaighost` (or your project name)

2. **Access Environment Variables**
   - Click: **Settings** → **Environment Variables**

3. **Rename MONGO_URL to MONGO_URI**
   - Find the variable named `MONGO_URL`
   - Click **Edit** (or delete and recreate)
   - Change name from `MONGO_URL` to `MONGO_URI`
   - **Keep the same MongoDB connection string value**
   - Select environments: ✅ Production, ✅ Preview, ✅ Development
   - Click **Save**

4. **Verify the Change**
   - Confirm `MONGO_URI` appears in the list
   - Confirm `MONGO_URL` is removed (or delete it if still present)

---

### Step 2: Add Missing Required Variables

#### Add `GEMINI_API_KEY`

1. Click **Add New** in Environment Variables
2. **Name**: `GEMINI_API_KEY`
3. **Value**: Your Google Gemini API key
   - Get it from: https://makersuite.google.com/app/apikey
   - Format: `your_gemini_api_key_here`
4. **Environments**: ✅ Production, ✅ Preview, ✅ Development
5. Click **Save**

#### Add `CLIQ_INCOMING_URL`

1. Click **Add New** in Environment Variables
2. **Name**: `CLIQ_INCOMING_URL`
3. **Value**: Your Zoho Cliq webhook URL
   - Format: `https://cliq.zoho.com/incomingwebhook/xxxxx/xxxxx-xxxx-xxxx-xxxx-xxxxx`
   - Get it from Zoho Cliq → Settings → Integrations → Incoming Webhooks
4. **Environments**: ✅ Production, ✅ Preview, ✅ Development
5. Click **Save**

---

### Step 3: Verify All Required Variables

After completing Steps 1 and 2, you should have **exactly 3 variables**:

| Variable Name | Status | Required |
|--------------|--------|----------|
| `MONGO_URI` | ✅ Must exist | YES |
| `GEMINI_API_KEY` | ✅ Must exist | YES |
| `CLIQ_INCOMING_URL` | ✅ Must exist | YES |

**⚠️ IMPORTANT**: 
- `MONGO_URL` should **NOT** exist (delete it if present)
- All 3 variables must be set for **all environments** (Production, Preview, Development)

---

## 🔄 After Making Changes

### Redeploy Your Application

1. **Option A: Automatic Redeploy**
   - Vercel will automatically redeploy when you save environment variables
   - Wait for deployment to complete

2. **Option B: Manual Redeploy**
   - Go to **Deployments** tab
   - Click **Redeploy** on the latest deployment
   - Or push a new commit to trigger deployment

### Verify Deployment Success

1. **Check Deployment Logs**
   - Go to **Deployments** → Click latest deployment → **Build Logs**
   - Look for: `✅ MongoDB connected (lazy init)`
   - Should NOT see: `❌ MongoDB connection failed`

2. **Test Endpoints**
   - `GET https://your-app.vercel.app/health` → Should return `{"health": "ok"}`
   - `GET https://your-app.vercel.app/ping` → Should return `{"ok": true}`

---

## 📋 Quick Checklist

Before deployment, verify:

- [ ] `MONGO_URL` renamed to `MONGO_URI` in Vercel
- [ ] `MONGO_URI` value is correct MongoDB connection string
- [ ] `GEMINI_API_KEY` added with valid API key
- [ ] `CLIQ_INCOMING_URL` added with valid webhook URL
- [ ] All 3 variables set for Production environment
- [ ] All 3 variables set for Preview environment
- [ ] All 3 variables set for Development environment
- [ ] Old `MONGO_URL` variable deleted (if it existed)
- [ ] Application redeployed after changes

---

## 🛠️ Using Vercel CLI (Alternative Method)

If you prefer using CLI:

```bash
# Install Vercel CLI (if not installed)
npm i -g vercel

# Login to Vercel
vercel login

# Link to your project
vercel link

# Remove old variable (if exists)
vercel env rm MONGO_URL production
vercel env rm MONGO_URL preview
vercel env rm MONGO_URL development

# Add correct variable
vercel env add MONGO_URI production
# Paste your MongoDB connection string when prompted

vercel env add MONGO_URI preview
# Paste your MongoDB connection string when prompted

vercel env add MONGO_URI development
# Paste your MongoDB connection string when prompted

# Add missing variables
vercel env add GEMINI_API_KEY production
# Paste your Gemini API key when prompted

vercel env add CLIQ_INCOMING_URL production
# Paste your Cliq webhook URL when prompted

# Repeat for preview and development environments

# Redeploy
vercel --prod
```

---

## ⚠️ Common Mistakes to Avoid

1. **Don't keep both MONGO_URL and MONGO_URI**
   - Delete `MONGO_URL` completely
   - Only `MONGO_URI` should exist

2. **Don't forget to set for all environments**
   - Production, Preview, AND Development
   - Missing in one environment will cause failures

3. **Don't use quotes in variable values**
   - Wrong: `"mongodb+srv://..."`
   - Correct: `mongodb+srv://...`

4. **Don't forget to redeploy**
   - Environment variable changes require redeployment
   - Old deployments still use old variables

---

## 🔍 Verification Commands

### Check Current Variables (Vercel CLI)

```bash
vercel env ls
```

This will show all environment variables for your project.

### Test Locally (Before Deploying)

Create a `.env` file in your project root:

```env
MONGO_URI=your_mongodb_connection_string
GEMINI_API_KEY=your_gemini_api_key
CLIQ_INCOMING_URL=your_cliq_webhook_url
```

Then test:

```bash
python -c "from api.app.utils.config import settings; print('✅ Config loaded:', settings.mongo_uri[:20] + '...')"
```

---

## 📞 Need Help?

If you encounter issues:

1. **Check Vercel Logs**
   - Deployments → Latest → Functions → View Logs
   - Look for error messages about missing variables

2. **Verify Variable Names**
   - Must be exactly: `MONGO_URI` (not `MONGO_URL`)
   - Case-sensitive in some contexts

3. **Check Variable Values**
   - MongoDB URI format: `mongodb+srv://...`
   - Gemini API key format: `AIzaSy...`
   - Cliq URL format: `https://cliq.zoho.com/incomingwebhook/...`

---

## ✅ Success Indicators

After fixing, you should see:

1. **Deployment succeeds** without errors
2. **Logs show**: `✅ MongoDB connected (lazy init)`
3. **Health endpoint works**: `/health` returns `{"health": "ok"}`
4. **No errors** about missing environment variables

---

**Last Updated**: Immediate fix required
**Priority**: 🚨 CRITICAL
**Estimated Fix Time**: 5-10 minutes

