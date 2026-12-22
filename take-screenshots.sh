#!/bin/bash

# Mobile Menu Screenshot Script
# Takes screenshots at different screen widths to verify hamburger menu

echo "=================================="
echo "Mobile Menu Screenshot Tool"
echo "=================================="
echo ""

# Check if server is running
if ! curl -s http://localhost:8080 > /dev/null; then
    echo "❌ Error: Server not running on port 8080"
    echo "Start server with: python3 -m http.server 8080"
    exit 1
fi

echo "✅ Server is running"
echo ""

# Create screenshots directory
SCREENSHOT_DIR="screenshots_$(date +%Y%m%d_%H%M%S)"
mkdir -p "$SCREENSHOT_DIR"

echo "📁 Creating directory: $SCREENSHOT_DIR"
echo ""

# Function to take screenshot
take_screenshot() {
    local width=$1
    local height=$2
    local name=$3
    local url=$4
    
    echo "📸 Taking screenshot: $name (${width}x${height})"
    
    # Try different browsers
    if command -v chromium-browser &> /dev/null; then
        timeout 10s chromium-browser --headless --screenshot="$SCREENSHOT_DIR/$name.png" \
            --window-size=$width,$height \
            --virtual-time-budget=2000 \
            --hide-scrollbars \
            "$url" 2>/dev/null
        if [ $? -eq 0 ]; then
            echo "   ✅ Success"
            return 0
        fi
    fi
    
    if command -v google-chrome &> /dev/null; then
        timeout 10s google-chrome --headless --screenshot="$SCREENSHOT_DIR/$name.png" \
            --window-size=$width,$height \
            --virtual-time-budget=2000 \
            --hide-scrollbars \
            "$url" 2>/dev/null
        if [ $? -eq 0 ]; then
            echo "   ✅ Success"
            return 0
        fi
    fi
    
    if command -v firefox &> /dev/null; then
        timeout 10s firefox --headless --screenshot "$SCREENSHOT_DIR/$name.png" \
            --window-size=$width,$height \
            "$url" 2>/dev/null
        if [ $? -eq 0 ]; then
            echo "   ✅ Success"
            return 0
        fi
    fi
    
    echo "   ⚠️  Failed (browser not available or timeout)"
    return 1
}

# Take screenshots at different widths
echo "Taking screenshots..."
echo ""

# Test page screenshots
take_screenshot 1920 1080 "test-page-desktop" "http://localhost:8080/mobile-menu-test-page.html"
take_screenshot 1024 768 "test-page-tablet" "http://localhost:8080/mobile-menu-test-page.html"
take_screenshot 768 1024 "test-page-tablet-portrait" "http://localhost:8080/mobile-menu-test-page.html"
take_screenshot 425 900 "test-page-mobile" "http://localhost:8080/mobile-menu-test-page.html"
take_screenshot 375 812 "test-page-iphone" "http://localhost:8080/mobile-menu-test-page.html"

echo ""
echo "Main site screenshots..."
echo ""

# Main site screenshots
take_screenshot 1920 1080 "main-site-desktop" "http://localhost:8080/index.html"
take_screenshot 1024 768 "main-site-tablet" "http://localhost:8080/index.html"
take_screenshot 768 1024 "main-site-tablet-portrait" "http://localhost:8080/index.html"
take_screenshot 425 900 "main-site-mobile" "http://localhost:8080/index.html"
take_screenshot 375 812 "main-site-iphone" "http://localhost:8080/index.html"

echo ""
echo "=================================="
echo "Screenshot capture complete!"
echo "=================================="
echo ""
echo "📁 Screenshots saved to: $SCREENSHOT_DIR/"
echo ""
echo "View screenshots:"
ls -lh "$SCREENSHOT_DIR/"
echo ""
echo "To view:"
echo "  xdg-open $SCREENSHOT_DIR/"
echo ""
echo "Look for hamburger menu (☰) in mobile screenshots"
echo "It should appear in the top-right corner on mobile widths"
echo ""
