// Mobile Menu Test Script
// Run this in browser console at different screen widths

function testMobileMenu() {
    const results = {
        windowWidth: window.innerWidth,
        windowHeight: window.innerHeight,
        hamburger: {},
        mobileMenu: {},
        header: {}
    };
    
    // Test hamburger button
    const hamburger = document.getElementById('hamburger');
    if (hamburger) {
        const hamburgerStyles = window.getComputedStyle(hamburger);
        const spans = hamburger.querySelectorAll('span');
        const spanStyle = spans.length > 0 ? window.getComputedStyle(spans[0]) : null;
        const rect = hamburger.getBoundingClientRect();
        
        results.hamburger = {
            exists: true,
            display: hamburgerStyles.display,
            visibility: hamburgerStyles.visibility,
            opacity: hamburgerStyles.opacity,
            zIndex: hamburgerStyles.zIndex,
            position: {
                top: rect.top,
                left: rect.left,
                width: rect.width,
                height: rect.height
            },
            isVisible: rect.width > 0 && rect.height > 0 && hamburgerStyles.display !== 'none',
            spans: spanStyle ? {
                backgroundColor: spanStyle.backgroundColor,
                width: spanStyle.width,
                height: spanStyle.height,
                display: spanStyle.display
            } : null
        };
    } else {
        results.hamburger.exists = false;
    }
    
    // Test mobile menu panel
    const mobilePanel = document.getElementById('mobileMenuPanel');
    if (mobilePanel) {
        const panelStyles = window.getComputedStyle(mobilePanel);
        results.mobileMenu = {
            exists: true,
            display: panelStyles.display,
            right: panelStyles.right,
            zIndex: panelStyles.zIndex,
            isActive: mobilePanel.classList.contains('active')
        };
    } else {
        results.mobileMenu.exists = false;
    }
    
    // Test header
    const header = document.getElementById('header');
    if (header) {
        const headerStyles = window.getComputedStyle(header);
        results.header = {
            exists: true,
            backgroundColor: headerStyles.backgroundColor,
            height: headerStyles.height
        };
    }
    
    // Check if at mobile breakpoint
    results.shouldShowHamburger = window.innerWidth <= 1024;
    results.isWorking = results.hamburger.isVisible === results.shouldShowHamburger;
    
    console.table(results.hamburger);
    console.log('Full results:', results);
    
    // Visual indicator
    if (!results.isWorking) {
        console.error('❌ HAMBURGER MENU NOT WORKING!');
        console.error('Expected visible:', results.shouldShowHamburger);
        console.error('Actually visible:', results.hamburger.isVisible);
    } else {
        console.log('✅ Hamburger menu is working correctly');
    }
    
    return results;
}

// Auto-run test
console.log('=== MOBILE MENU TEST ===');
const testResults = testMobileMenu();

// Add a visual indicator on the page
const indicator = document.createElement('div');
indicator.style.cssText = `
    position: fixed;
    top: 10px;
    left: 10px;
    background: ${testResults.isWorking ? '#4CAF50' : '#f44336'};
    color: white;
    padding: 15px;
    border-radius: 5px;
    z-index: 999999;
    font-family: monospace;
    font-size: 12px;
    max-width: 300px;
    box-shadow: 0 2px 10px rgba(0,0,0,0.3);
`;
indicator.innerHTML = `
    <strong>${testResults.isWorking ? '✅ PASS' : '❌ FAIL'}</strong><br>
    Width: ${testResults.windowWidth}px<br>
    Hamburger visible: ${testResults.hamburger.isVisible ? 'YES' : 'NO'}<br>
    Should show: ${testResults.shouldShowHamburger ? 'YES' : 'NO'}<br>
    ${testResults.hamburger.spans ? `Span size: ${testResults.hamburger.spans.width} × ${testResults.hamburger.spans.height}` : ''}
`;
document.body.appendChild(indicator);

// Make it easy to re-run
window.testMobileMenu = testMobileMenu;
console.log('Run testMobileMenu() to test again');
