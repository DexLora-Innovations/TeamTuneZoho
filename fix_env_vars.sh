#!/bin/bash
# Quick fix script for Vercel environment variables
# Run this if you have Vercel CLI installed

echo "🚨 Fixing Environment Variables in Vercel"
echo "=========================================="
echo ""

# Check if Vercel CLI is installed
if ! command -v vercel &> /dev/null; then
    echo "❌ Vercel CLI not found. Please install it first:"
    echo "   npm i -g vercel"
    exit 1
fi

echo "📋 This script will:"
echo "   1. Remove MONGO_URL (if exists)"
echo "   2. Add MONGO_URI with your MongoDB connection string"
echo "   3. Add GEMINI_API_KEY"
echo "   4. Add CLIQ_INCOMING_URL"
echo ""
read -p "Continue? (y/n) " -n 1 -r
echo ""

if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "Cancelled."
    exit 1
fi

# Remove old MONGO_URL
echo "🗑️  Removing MONGO_URL..."
vercel env rm MONGO_URL production --yes 2>/dev/null
vercel env rm MONGO_URL preview --yes 2>/dev/null
vercel env rm MONGO_URL development --yes 2>/dev/null
echo "✅ Done"

# Add MONGO_URI
echo ""
echo "📝 Adding MONGO_URI..."
read -p "Enter MongoDB connection string: " MONGO_URI
vercel env add MONGO_URI production <<< "$MONGO_URI"
vercel env add MONGO_URI preview <<< "$MONGO_URI"
vercel env add MONGO_URI development <<< "$MONGO_URI"
echo "✅ Done"

# Add GEMINI_API_KEY
echo ""
echo "📝 Adding GEMINI_API_KEY..."
read -p "Enter Gemini API key: " GEMINI_KEY
vercel env add GEMINI_API_KEY production <<< "$GEMINI_KEY"
vercel env add GEMINI_API_KEY preview <<< "$GEMINI_KEY"
vercel env add GEMINI_API_KEY development <<< "$GEMINI_KEY"
echo "✅ Done"

# Add CLIQ_INCOMING_URL
echo ""
echo "📝 Adding CLIQ_INCOMING_URL..."
read -p "Enter Cliq webhook URL: " CLIQ_URL
vercel env add CLIQ_INCOMING_URL production <<< "$CLIQ_URL"
vercel env add CLIQ_INCOMING_URL preview <<< "$CLIQ_URL"
vercel env add CLIQ_INCOMING_URL development <<< "$CLIQ_URL"
echo "✅ Done"

echo ""
echo "🎉 All environment variables fixed!"
echo ""
echo "📋 Verify with: vercel env ls"
echo "🚀 Redeploy with: vercel --prod"

