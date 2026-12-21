# Testing Instructions - Carousel Implementation

## Quick Start
1. Open **http://localhost:8000** in your browser
2. Scroll down to see the two carousel sections
3. Test the behaviors listed below

---

## What to Test

### 1. Best-Selling Safari Tours Section

**Visual Check:**
- [ ] Section header "Best-Selling Safari Tours" is left-aligned
- [ ] Two paragraphs of descriptive text below header with green links
- [ ] Two circular arrow buttons (< >) on the right side
- [ ] 4 tour cards visible (desktop view)
- [ ] Each card has image on top, text below (NOT overlaid)
- [ ] White or dark green badges on top-right of images
- [ ] Clean, professional layout

**Arrow Navigation:**
- [ ] Left arrow is faded/disabled at start (can't click)
- [ ] Click right arrow (>) - carousel scrolls smoothly ONE card to the left
- [ ] Keep clicking right - scrolls one card at a time
- [ ] When you reach the end (8th card), right arrow becomes faded/disabled
- [ ] Click left arrow (<) - scrolls back one card at a time
- [ ] Arrows disable/enable automatically as you scroll

**Card Hover:**
- [ ] Hover mouse over any card
- [ ] Image zooms in slightly (1.05x scale)
- [ ] Card title changes color from dark green to gold
- [ ] Smooth animation (0.4 seconds)
- [ ] Cursor shows pointer (clickable)

**Card Click:**
- [ ] Click anywhere on a tour card
- [ ] Browser navigates to `tour-detail.html?id={tour-name}`
- [ ] (Page will show 404 until tour-detail.html is created)
- [ ] Check browser address bar shows correct URL with ID

**Tours to Verify:**
1. Gorilla Trekking Bwindi - 15% savings badge - $1,500-$2,500
2. Murchison Falls Safari - Best Seller badge - $1,200-$1,800
3. Queen Elizabeth Safari - 10% savings badge - $1,400-$2,000
4. Serengeti Safari - 12% savings badge - $2,500-$4,000
5. Maasai Mara Safari - Best Seller badge - $2,200-$3,500
6. Zanzibar Beach Holiday - $800-$1,500
7. Rwanda Gorilla Trekking - 8% savings badge - $1,800-$3,000
8. Uganda Complete Safari - $3,500-$5,500

---

### 2. Popular Destinations Section

**Visual Check:**
- [ ] Same clean layout as tours section
- [ ] Left-aligned header + paragraphs
- [ ] Independent arrow buttons (don't affect tours carousel)
- [ ] 5 destination cards visible

**Arrow Navigation:**
- [ ] Left arrow disabled at start
- [ ] Right arrow scrolls one destination at a time
- [ ] Arrows work independently from tours carousel
- [ ] Right arrow disables when reaching Zanzibar (last card)

**Card Click:**
- [ ] Click any destination card
- [ ] Browser navigates to `tours.html?destination={destination-name}`
- [ ] Check URL shows correct destination parameter

**Destinations to Verify:**
1. Uganda - Most Popular badge - 12 packages - From $1,500
2. Rwanda - 10% savings badge - 8 packages - From $1,800
3. Kenya - Best Seller badge - 10 packages - From $1,200
4. Tanzania - 9 packages - From $1,400
5. Zanzibar - 6 packages - From $800

---

### 3. Image Loading

**Check All Images Load:**
- [ ] No broken image icons (missing images)
- [ ] Tanzania image loads correctly
- [ ] Zanzibar image loads correctly
- [ ] All 8 tour images display
- [ ] All 5 destination images display
- [ ] Images are clear and properly cropped

---

### 4. Sticky Mini Nav

**Scroll Behavior:**
- [ ] Load page - sticky nav is NOT visible at top
- [ ] Scroll down past the hero video section
- [ ] White navigation bar appears at top of screen
- [ ] Shows "Seatle Tours & Travel Africa" on left
- [ ] Shows navigation links in center
- [ ] Shows "Inquire" button on right
- [ ] Smooth fade-in transition
- [ ] Bar stays fixed at top as you scroll
- [ ] Scroll back to top - bar disappears

---

### 5. Responsive Testing - Tablet

**Resize Browser to ~768px width:**
- [ ] 2 cards visible per carousel (instead of 4)
- [ ] Section header + buttons stack vertically
- [ ] Arrow buttons still work
- [ ] Cards maintain proper spacing
- [ ] Text remains readable

**Mouse Drag (Optional):**
- [ ] Click and hold on carousel
- [ ] Drag mouse left/right
- [ ] Carousel scrolls with your drag
- [ ] Cursor changes to "grabbing hand"

---

### 6. Responsive Testing - Mobile

**Resize Browser to ~375px width:**
- [ ] 1.15 cards visible (you see full card + 15% of next card)
- [ ] "Peek" effect shows user there's more to scroll
- [ ] Arrow buttons are smaller (40px instead of 44px)
- [ ] Text is still readable
- [ ] Sticky nav shows only brand + "Inquire" button (links hidden)

**Touch Swipe (if on mobile device):**
- [ ] Swipe carousel left with finger
- [ ] Smooth scroll with snap to next card
- [ ] Swipe right to go back
- [ ] No visible scrollbar

---

## Common Issues to Check

### Visual Issues:
- [ ] No text overlaid on images (old design removed)
- [ ] No centered headings with big "Explore" buttons (old design removed)
- [ ] Cards aligned properly with consistent heights
- [ ] Badges don't overlap important image content

### Functional Issues:
- [ ] Both carousels work independently (tours doesn't affect destinations)
- [ ] Arrows don't get "stuck" - they enable/disable correctly
- [ ] Smooth scrolling (not jerky jumps)
- [ ] No horizontal scrollbar visible at bottom of page
- [ ] Cards snap to proper positions (not misaligned between cards)

### Link Issues:
- [ ] Clicking cards actually navigates (doesn't do nothing)
- [ ] URL parameters are correct (?id=xxx or ?destination=xxx)
- [ ] No dead links or # placeholder links

---

## Expected Behavior Summary

| Element | Expected Behavior |
|---------|------------------|
| **Tours Carousel** | Shows 8 cards, scrolls left/right with arrows |
| **Destinations Carousel** | Shows 5 cards, independent navigation |
| **Left Arrow** | Disabled at start, scrolls right, enables after first scroll |
| **Right Arrow** | Scrolls left one card, disables at end |
| **Card Hover** | Image zooms 1.05x, title changes to gold |
| **Card Click** | Opens tour-detail.html?id=xxx or tours.html?destination=xxx |
| **Desktop View** | 4 cards visible, 24px gap |
| **Tablet View** | 2 cards visible, stacked header |
| **Mobile View** | 1.15 cards visible (peek effect) |
| **Touch Drag** | Works on all devices |
| **Sticky Nav** | Appears after scrolling past hero |
| **Image Loading** | All 13 unique images load, no broken icons |

---

## Testing Priority

**High Priority (Must Work):**
1. ✓ Arrow buttons scroll carousel
2. ✓ Arrows disable at start/end
3. ✓ Cards are clickable
4. ✓ All images load (no broken images)
5. ✓ Responsive layout (4/2/1.15 cards)

**Medium Priority (Should Work):**
6. ✓ Hover effects (zoom + color)
7. ✓ Smooth scroll-snap
8. ✓ Sticky nav appears on scroll
9. ✓ Touch/drag support

**Low Priority (Nice to Have):**
10. ✓ Smooth transitions
11. ✓ Proper cursor states
12. ✓ Badge styling

---

## Screenshot Comparisons

If possible, take screenshots of:
1. Desktop view - Tours carousel (4 cards visible)
2. Tablet view - 2 cards visible
3. Mobile view - 1.15 cards with peek
4. Hover state - zoomed image
5. Sticky nav - visible at top

Compare with reference site: https://www.antarcticacruises.com/

---

## Browser Compatibility

Test in:
- [ ] Chrome/Chromium
- [ ] Firefox
- [ ] Safari (if on Mac)
- [ ] Mobile browsers (Chrome Mobile, Safari iOS)

---

## Report Any Issues

If you find problems, note:
1. **What:** Describe the issue
2. **Where:** Which section (tours or destinations)
3. **How:** Steps to reproduce
4. **Browser:** Which browser and size
5. **Screenshot:** If possible

---

## Success Criteria

You should see:
- ✅ Professional carousel layout matching reference
- ✅ Smooth arrow navigation
- ✅ All images loading correctly
- ✅ Cards clickable with correct URLs
- ✅ Responsive on all screen sizes
- ✅ Hover effects working
- ✅ Sticky nav appearing on scroll

**If all checks pass, implementation is complete!** ✅

---

**Test URL:** http://localhost:8000
**Status:** Ready for testing
**Last Updated:** Current session
