# Gallery Section Test - 425px Mobile

## Quick Test URL
**http://localhost:8080/index.html**

## Test Steps

### 1. Desktop Test (1440px)
1. Open URL in browser
2. Scroll down to **"Safari Gallery"** section
3. **Verify**:
   - [ ] 8 gallery images in 2 rows (4 columns × 2 rows)
   - [ ] Bottom row: 4 images fully visible, not cut off
   - [ ] Image corners: 14px border-radius (rounded)
   - [ ] Clear gap below images (36px before button)
   - [ ] Button: **"View Full Gallery"** with arrow →
   - [ ] Button: Dark green `#123B2A` background, white text
   - [ ] Button centered below grid
   - [ ] **NO overlap** between button and bottom images

4. **Hover on button**:
   - [ ] Background turns gold `#C79A3B`
   - [ ] Button lifts up slightly
   - [ ] Shadow appears below button
   - [ ] Arrow icon slides right
   - [ ] Smooth animation (0.3s)

---

### 2. Mobile Test (425px) ⭐ SCREENSHOT REQUIRED
1. Resize browser to **425px width**
   - Chrome DevTools: F12 → Toggle Device Toolbar (Ctrl+Shift+M)
   - Select "Responsive" → Enter width: **425**
2. Scroll to **"Safari Gallery"** section
3. **Verify**:
   - [ ] 8 images in 4 rows (2 columns × 4 rows)
   - [ ] **Row 1**: 2 images visible
   - [ ] **Row 2**: 2 images visible
   - [ ] **Row 3**: 2 images visible
   - [ ] **Row 4**: 2 images visible (bottom row)
   - [ ] All images fully visible, none cut off by button
   - [ ] Clear gap between Row 4 and button (28px)
   - [ ] Button: "View Full Gallery" with arrow
   - [ ] Button: Dark green, white text, readable
   - [ ] Button: **Centered**, not stretched full width
   - [ ] Button has space on left/right sides (~20px each)
   - [ ] **NO overlap** with gallery images above
   - [ ] **NO overlap** with WhatsApp float button below
   - [ ] Text doesn't wrap, fits on one line

4. **Screenshot this view** 📸

---

### 3. Mobile Narrow (390px)
1. Resize to **390px width**
2. Scroll to gallery
3. **Verify**:
   - [ ] Still 2 columns × 4 rows
   - [ ] Bottom row images fully visible
   - [ ] Button still fits with space on sides
   - [ ] No horizontal scroll
   - [ ] Button text readable, doesn't wrap

---

## What You Should See

### Desktop (1440px)
```
[ Gallery Section ]

[Image] [Image] [Image] [Image]  ← Row 1
[Image] [Image] [Image] [Image]  ← Row 2 (bottom row)

        ⬇️ 36px clear gap ⬇️

      [ View Full Gallery → ]     ← Dark green button, centered
```

### Mobile (425px)
```
[ Gallery Section ]

[Image] [Image]  ← Row 1
[Image] [Image]  ← Row 2
[Image] [Image]  ← Row 3
[Image] [Image]  ← Row 4 (bottom row)

   ⬇️ 28px clear gap ⬇️

  [ View Full Gallery → ]  ← Button centered, not full width
  
   ⬇️ Clear space below ⬇️
```

---

## Common Issues to Check

### ❌ If button overlaps images:
- Button has negative margin or transform causing it to move up
- **Should be**: Button wrapper `margin-top: 36px` desktop, `28px` mobile

### ❌ If button is full width on mobile:
- Button width set to 100%
- **Should be**: `width: auto`, `max-width: calc(100% - 40px)`

### ❌ If button overlaps WhatsApp float:
- Insufficient margin below button
- **Should be**: Section `padding-bottom` provides space

### ❌ If bottom images are cut off:
- Gallery grid has incorrect overflow or height
- **Should be**: All images fully visible in their rows

---

## Success Criteria ✅

**Desktop**:
- ✅ Bottom row of 4 images completely visible
- ✅ 36px clear gap between images and button
- ✅ Button dark green, centered, properly styled
- ✅ Hover effect works (gold, lift, shadow, arrow animation)
- ✅ No overlap anywhere

**Mobile 425px**:
- ✅ All 4 rows of 2 images visible (8 images total)
- ✅ Bottom row (Row 4) fully visible above button
- ✅ 28px clear gap between last image row and button
- ✅ Button centered with breathing room on sides
- ✅ Button readable, not stretched, text doesn't wrap
- ✅ No overlap with gallery images or floating elements

---

## Screenshot Requirements 📸

Take **2 screenshots**:

1. **Desktop 1440px**:
   - Full gallery section showing both image rows
   - Button clearly below with gap
   - File name: `gallery-desktop-1440px.png`

2. **Mobile 425px** ⭐:
   - Full gallery section showing all 4 rows of images
   - Bottom row (2 images) clearly visible
   - Button below with clear gap
   - No overlap with anything
   - File name: `gallery-mobile-425px.png`

---

**Status**: Gallery button fixed, ready for testing ✅  
**Server**: http://localhost:8080/index.html  
**Priority**: Mobile 425px screenshot showing no overlap
