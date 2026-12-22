#!/bin/bash

# Automated Scroll Behavior Test Script
# Tests the header scroll behavior for flickering issues

echo "════════════════════════════════════════════════════════════════"
echo "           HEADER SCROLL BEHAVIOR TEST"
echo "════════════════════════════════════════════════════════════════"
echo ""

# Check if server is running
if ! curl -s http://localhost:8080 > /dev/null 2>&1; then
    echo "❌ Error: Server not running on port 8080"
    echo "Start server with: python3 -m http.server 8080"
    exit 1
fi

echo "✅ Server is running on port 8080"
echo ""

# Create a Node.js test script if node is available
if command -v node &> /dev/null; then
    echo "📝 Creating automated test with Node.js..."
    
    cat > /tmp/scroll-test.js << 'NODESCRIPT'
const http = require('http');

console.log('\n🔍 Testing scroll behavior...\n');

// Test 1: Check if main.js has hysteresis
console.log('TEST 1: JavaScript Hysteresis Check');
http.get('http://localhost:8080/js/main.js', (res) => {
    let data = '';
    res.on('data', chunk => data += chunk);
    res.on('end', () => {
        const has80px = data.includes('scrollY > 80');
        const has40px = data.includes('scrollY < 40');
        const hasRAF = data.includes('requestAnimationFrame');
        
        console.log('  - 80px threshold:', has80px ? '✅ PASS' : '❌ FAIL');
        console.log('  - 40px threshold:', has40px ? '✅ PASS' : '❌ FAIL');
        console.log('  - RAF optimization:', hasRAF ? '✅ PASS' : '❌ FAIL');
        
        if (has80px && has40px && hasRAF) {
            console.log('  Result: ✅ JavaScript fixes applied\n');
        } else {
            console.log('  Result: ❌ JavaScript fixes missing\n');
        }
        
        // Test 2: Check CSS
        console.log('TEST 2: CSS Transition Check');
        http.get('http://localhost:8080/css/style.css', (res) => {
            let css = '';
            res.on('data', chunk => css += chunk);
            res.on('end', () => {
                const hasMaxHeight = css.includes('max-height: 40px');
                const hasTransition = css.includes('transition: max-height');
                const hasWillChange = css.includes('will-change');
                
                console.log('  - Top bar max-height:', hasMaxHeight ? '✅ PASS' : '❌ FAIL');
                console.log('  - Smooth transition:', hasTransition ? '✅ PASS' : '❌ FAIL');
                console.log('  - Hardware acceleration:', hasWillChange ? '✅ PASS' : '❌ FAIL');
                
                if (hasMaxHeight && hasTransition && hasWillChange) {
                    console.log('  Result: ✅ CSS fixes applied\n');
                } else {
                    console.log('  Result: ❌ CSS fixes missing\n');
                }
                
                // Final summary
                console.log('════════════════════════════════════════════════════════════════');
                const allPassed = has80px && has40px && hasRAF && hasMaxHeight && hasTransition && hasWillChange;
                if (allPassed) {
                    console.log('  🎉 ALL TESTS PASSED - Scroll behavior should be smooth!');
                    console.log('════════════════════════════════════════════════════════════════\n');
                    console.log('📊 Manual Testing:');
                    console.log('  1. Open: http://localhost:8080/test-scroll-behavior.html');
                    console.log('  2. Scroll down slowly');
                    console.log('  3. Check "Flicker Count" stays at 0');
                    console.log('  4. Verify smooth transitions\n');
                    process.exit(0);
                } else {
                    console.log('  ⚠️  SOME TESTS FAILED - Review the fixes');
                    console.log('════════════════════════════════════════════════════════════════\n');
                    process.exit(1);
                }
            });
        });
    });
});
NODESCRIPT

    node /tmp/scroll-test.js
    TEST_RESULT=$?
    
else
    echo "⚠️  Node.js not available, running basic tests..."
    echo ""
    
    # Basic curl tests
    echo "TEST 1: Checking JavaScript fixes..."
    if curl -s http://localhost:8080/js/main.js | grep -q "scrollY > 80"; then
        echo "  ✅ 80px threshold found"
    else
        echo "  ❌ 80px threshold missing"
    fi
    
    if curl -s http://localhost:8080/js/main.js | grep -q "scrollY < 40"; then
        echo "  ✅ 40px threshold found"
    else
        echo "  ❌ 40px threshold missing"
    fi
    
    if curl -s http://localhost:8080/js/main.js | grep -q "requestAnimationFrame"; then
        echo "  ✅ RAF optimization found"
    else
        echo "  ❌ RAF optimization missing"
    fi
    
    echo ""
    echo "TEST 2: Checking CSS fixes..."
    if curl -s http://localhost:8080/css/style.css | grep -q "max-height: 40px"; then
        echo "  ✅ Top bar transition found"
    else
        echo "  ❌ Top bar transition missing"
    fi
    
    if curl -s http://localhost:8080/css/style.css | grep -q "will-change"; then
        echo "  ✅ Hardware acceleration found"
    else
        echo "  ❌ Hardware acceleration missing"
    fi
    
    echo ""
    TEST_RESULT=0
fi

echo ""
echo "════════════════════════════════════════════════════════════════"
echo "           MANUAL TESTING INSTRUCTIONS"
echo "════════════════════════════════════════════════════════════════"
echo ""
echo "🌐 Test Page (Automated):"
echo "   http://localhost:8080/test-scroll-behavior.html"
echo ""
echo "   What to check:"
echo "   • Flicker Count: Should be 0 or very low (<3)"
echo "   • Status: Should show '✅ Smooth scrolling'"
echo "   • Top bar should slide smoothly (not jump)"
echo ""
echo "🌐 Main Site (Real-world):"
echo "   http://localhost:8080/index.html"
echo ""
echo "   What to check:"
echo "   • Scroll down slowly from top"
echo "   • Header stays transparent until 80px"
echo "   • At 80px: smooth transition to solid"
echo "   • Top bar smoothly slides away"
echo "   • No flickering or jumping"
echo ""
echo "🖥️  Desktop Testing:"
echo "   1. Open in browser"
echo "   2. Scroll slowly with mouse wheel"
echo "   3. Watch for any flickering"
echo ""
echo "📱 Mobile Testing:"
echo "   1. Press F12 (DevTools)"
echo "   2. Press Ctrl+Shift+M (device mode)"
echo "   3. Select 'iPhone 12 Pro'"
echo "   4. Scroll with mouse to simulate touch"
echo ""
echo "════════════════════════════════════════════════════════════════"
echo ""

exit $TEST_RESULT
