# Mobile Menu Test Checklist - 425px Screenshot

## Quick Test at 425px

### Setup
1. Open: http://localhost:8080/index.html
2. Resize browser to **425px width** (Chrome DevTools: Toggle Device Toolbar → Responsive → 425)
3. Click hamburger menu (three lines, top right)

---

## ✅ Checklist - Menu Open at 425px

### Top Bar (Menu Header)
- [ ] **ONE logo** visible (44px circle, left side)
- [ ] **ONE brand text** "Seatle Tours & Travel Africa" (15px, bold, dark green)
- [ ] **ONE tagline** "Safari Specialists Since 2008" (11px, grey, below brand)
- [ ] **X close button** clear and visible (24px, dark green, right side)
- [ ] **No overlapping text**
- [ ] **No duplicate logo**
- [ ] **No duplicate brand name**
- [ ] Background: **solid white** (#FFFFFF)
- [ ] Divider line below top bar (1px grey #E8ECEA)

### Main Header Behind Menu
- [ ] **Main site header NOT visible** (should be hidden)
- [ ] No logo showing through menu
- [ ] No text bleeding through

### Menu Content (Links)
- [ ] Destinations - icon + text + **chevron >**
- [ ] Tours - icon + text + **chevron >**
- [ ] Experiences - icon + text + **chevron >**
- [ ] Themes - icon + text (no chevron, correct)
- [ ] Gallery - icon + text (no chevron, correct)
- [ ] About Us - icon + text (no chevron, correct)
- [ ] Contact - icon + text (no chevron, correct)
- [ ] All links clear, readable, no cut-off text

### Menu Footer (Bottom Section)
- [ ] **Line 1**: Phone icon + "+256 700 124971"
- [ ] **Line 2**: Globe icon + "English   USD"
- [ ] **NO "Chat on WhatsApp" row**
- [ ] **NO gold Inquire button**
- [ ] **NO email row**
- [ ] **NO social icons**
- [ ] White space below (clean, like reference)

### Floating Elements
- [ ] **WhatsApp floating button NOT visible** (normally bottom-right, should be hidden)
- [ ] No buttons overlapping menu
- [ ] No floating elements visible over menu

### Interaction
- [ ] Click X button → menu closes smoothly
- [ ] Main header **reappears** after close
- [ ] WhatsApp float button **reappears** after close
- [ ] Click overlay (dark area) → menu closes
- [ ] Click Destinations → submenu slides in (optional test)
- [ ] Click Tours → submenu slides in
- [ ] Back button in submenu → returns to main menu

### Visual Quality
- [ ] Menu slides in smoothly from right
- [ ] No jitter or jumping
- [ ] Text crisp and readable
- [ ] No transparent or gradient backgrounds showing content behind
- [ ] Scrolling smooth if menu content overflows

---

## Screenshot Required

Take screenshot showing:
1. ✅ Menu **fully open**
2. ✅ Top bar clearly showing: logo + "Seatle Tours & Travel Africa" + tagline + X
3. ✅ All 7 menu links visible
4. ✅ Tours row with chevron **>**
5. ✅ Menu footer: phone line + language line only
6. ✅ No WhatsApp float visible
7. ✅ No main header bleeding through
8. ✅ Clean white background, no transparency

---

## 390px Test (Extra Narrow)

Repeat same checklist at **390px width**:
- [ ] All items still readable
- [ ] No text cut off
- [ ] No horizontal scroll
- [ ] Brand name fits on one line
- [ ] X button still clickable

---

## Expected Result

**Menu should look exactly like reference screenshot structure:**
- Clean white panel
- One logo + brand at top
- X button clearly separated
- Links with icons and chevrons where appropriate
- Simple footer: phone, language, done
- Nothing bleeding through, nothing overlapping

---

## If Any Item Fails

Note which checkbox failed and describe what you see:
- Duplicate header? → Check z-index and body.menu-open CSS
- WhatsApp float visible? → Check body.menu-open .whatsapp-float display:none
- Extra footer items? → Check index.html mobile-menu-footer section
- Text overlapping? → Check mobile-menu-header solid white background

---

**Status**: Ready for 425px screenshot proof ✅
