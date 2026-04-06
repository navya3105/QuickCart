#!/bin/bash
# Render Cloudinary Diagnostic Script

echo "========================================="
echo "CLOUDINARY CONFIGURATION CHECK"
echo "========================================="
echo ""

# Check local .env for reference
if [ -f .env ]; then
    echo "📄 Local .env CLOUDINARY_URL:"
    grep CLOUDINARY_URL .env || echo "   Not found in .env"
    echo ""
fi

echo "🔍 What you need to verify in Render Dashboard:"
echo ""
echo "1. Go to: https://dashboard.render.com/"
echo "2. Select your service: ecommerce-website"
echo "3. Click 'Environment' tab"
echo "4. Check if CLOUDINARY_URL exists with value:"
echo "   cloudinary://462242755326455:jBnmy709kBZTzTovGpt0F76M96Y@dta60b253"
echo ""
echo "5. Then check 'Logs' tab for this message:"
echo "   ✅ 'Cloudinary configured successfully'"
echo "   ❌ 'Using local media storage' (means not working)"
echo ""
echo "========================================="
echo "IF CLOUDINARY_URL IS MISSING:"
echo "========================================="
echo "Add it in Render Dashboard → Environment:"
echo ""
echo "Key:   CLOUDINARY_URL"
echo "Value: cloudinary://462242755326455:jBnmy709kBZTzTovGpt0F76M96Y@dta60b253"
echo ""
echo "Then save and wait for redeploy."
echo "========================================="
