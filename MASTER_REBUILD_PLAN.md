# MASTER REBUILD PLAN - Match Reference Site

## CRITICAL FINDINGS FROM REFERENCE SITE ANALYSIS

After examining https://www.antarcticacruises.com/, here's what needs to be rebuilt:

## 1. HEADER STRUCTURE (Exact Match Needed)

### Current Problems:
- Header has green background
- Too many elements causing "About Us" to wrap
- Wrong spacing and alignment

### Reference Site Pattern:
```
ONE LINE, 76px height, transparent over hero:
[Logo 52px] | [Brand Name + Tagline] [Search Pill] [Nav Links] [Icons]

On scroll: Either:
  Option A: Solid dark green background
  Option B: Sticky mini bar with Inquire button (like reference)
```

### Fix Required:
- Remove all green background CSS
- Set header height exactly 76px
- Logo 52px, no white box
- Brand: "Seatle Tours & Travel Africa" 15px + tagline 12px below
- Search pill: 230px × 42px, text left-aligned
- Nav: gap 26px, font 15px, nowrap
- Fix "About Us" wrapping by using `About&nbsp;Us` and proper spacing
- Icons same line, proper spacing

## 2. HERO SECTION (Complete Rebuild)

### Video File to Use:
**images/WhatsApp Video 2025-12-13 at 1.29.02 PM.mp4**
(NOT Antarctica.mp4, NOT static image)

### Layout Structure:
```
Container: 1280px max, padding 0 48px
Grid: 58% left | 4% gap | 38% right
Padding: 128px top, 56px bottom

LEFT COLUMN:
- Headline: "Africa Tours & Safaris" 
  clamp(42px, 4.2vw, 62px), white, bold, left-aligned
- Subheadline: "Explore Uganda & East Africa With The Safari Specialists"
  30px, white, left-aligned
- 6 Cards Grid: 6 columns, gap 12px, height 132px
  
RIGHT COLUMN:
- Video: aspect-ratio 4/3, border-radius 18px
- Badge top-right INSIDE video
- Play/pause button bottom-right INSIDE video (38px)
```

### Critical: NO OVERLAP
- Text must NOT go under video
- Video must NOT cover Gallery/Guide cards
- Cards bottom at 56px above section bottom

## 3. SECTION SPACING SYSTEM (ROOT CAUSE FIX)

### Current Problem:
Sections have 80-140px padding EACH = 160-280px gaps

### Required System:
```css
/* MASTER RULE - Apply to ALL sections */
.section {
    padding: 52px 0; /* desktop */
}

@media (max-width: 768px) {
    .section {
        padding: 38px 0; /* mobile */
    }
}

/* Exception: Hero */
.hero {
    padding: 128px 0 56px 0;
}

/* Exception: First section after hero */
.hero + .section {
    padding-top: 40px;
}

/* NO OTHER PADDING RULES */
```

### Spacing Flow:
```
Hero content bottom: 56px padding
↓ (40px gap)
Section 1 top: 40px padding
  Divider: 0 margin-top, 38px margin-bottom
  Heading: 0 margin-top, 14px margin-bottom
  Intro: 28px margin-bottom
  Cards: 0 margin-bottom
Section 1 bottom: 52px padding
↓ (104px total gap: 52px + 52px)
Section 2 top: 52px padding
...and repeat
```

### Maximum Gap Rule:
**From last visible content to next heading: MAX 105px**

## 4. CONTAINER SYSTEM (Breathing Space)

### Current Problem:
- Content clipped at edges
- First card clipped left
- Last card/badge clipped right

### Required Container:
```css
.container, .header-container, .hero-container {
    width: min(1280px, calc(100% - 96px)); /* desktop: 48px each side */
    margin: 0 auto;
}

@media (max-width: 1024px) {
    width: calc(100% - 64px); /* tablet: 32px each side */
}

@media (max-width: 640px) {
    width: calc(100% - 40px); /* mobile: 20px each side */
}
```

### Alignment Rule:
```
Logo left edge
↓ aligns with
Heading left edge
↓ aligns with
First card left edge
↓ aligns with
Divider left edge

All on ONE VERTICAL LINE
```

## 5. CAROUSEL BEHAVIOR (Like Reference)

### Desktop (> 1024px):
- Show 4 full cards
- Card width: `calc((100% - 72px) / 4)` with gap 24px
- NO half fifth card visible

### Tablet (768-1024px):
- Show 2 full cards
- Card width: `calc((100% - 24px) / 2)` with gap 24px

### Mobile (< 640px):
- Show 1 full card at a time
- Card width: 100%
- Gap: 16px
- Scroll-snap: mandatory
- NO 85% width showing half next card

### Arrow Behavior:
```javascript
// Scroll exactly one card width
carousel.scrollBy({
    left: cardWidth + gap,
    behavior: 'smooth'
});

// Disable at start/end
if (scrollLeft === 0) prevButton.disabled = true;
if (scrollLeft >= maxScroll) nextButton.disabled = true;
```

## 6. CARD STRUCTURE (Exact Match)

### Image Section:
```html
<div class="card-image">
    <img src="..." alt="..." style="object-position: center 30%">
    <span class="card-badge">Up to 15% savings</span>
    <!-- OR -->
    <span class="card-badge card-badge-popular">Most Popular</span>
</div>
```

### Text Section (LEFT ALIGNED):
```html
<div class="card-content">
    <h3 class="card-title">Tour Name</h3>
    <div class="card-specs">
        <div class="spec-item">
            <svg>...</svg>
            <span>Length: 3 Days</span>
        </div>
        <div class="spec-item">
            <svg>...</svg>
            <span>Destinations: Park Name</span>
        </div>
    </div>
    <div class="card-price">From USD$ 1,500 Per Person</div>
</div>
```

### Price Format (ONE LINE):
**"From USD$ 1,500 Per Person"**
- Bold 17px for numbers
- Regular 14px for "Per Person"
- Left-aligned
- NO separate lines
- NO centered text

## 7. COPY FIXES

### Remove AI Words:
❌ breathtaking, unforgettable, nestled, delve, authentic, deeply, commitment to, exceeds every expectation, unique adventures, unforgettable encounters

### New Copy:

**Best-Selling Tours Intro:**
"East Africa is home to some of the best safari parks in the world. See elephants and the big five on game drives, trek rare mountain gorillas in Bwindi, take a boat safari on the Kazinga Channel, or relax on the beaches of Zanzibar. Our team in Kampala plans every trip around your dates, budget and interests. Start with our most popular safari tours below."

**Destinations Intro:**
"Visit the gorilla forests of Uganda and Rwanda, the savanna parks of Tanzania and Kenya, and the beaches of Zanzibar. Each destination offers different wildlife, landscapes and safari styles, and our team will help you choose the right one for your trip. Explore our most popular destinations below."

**Why Travel With Us:**
"We are a Uganda based safari company with over 15 years of experience planning trips in Uganda, Rwanda, Kenya, Tanzania and Zanzibar. Our local guides know the parks, roads and lodges well, and we plan each safari around your dates, budget and interests."

## 8. MOBILE MENU (Full Implementation)

### Structure:
```html
<div class="mobile-menu" id="mobileMenu">
    <div class="mobile-menu-content">
        <div class="mobile-menu-header">
            <img src="logo" alt="">
            <div>Seatle Tours & Travel Africa</div>
        </div>
        
        <div class="mobile-search-pill">...</div>
        
        <nav class="mobile-menu-nav">
            <a href="...">Destinations <i class="chevron-right"></i></a>
            <!-- ... -->
        </nav>
        
        <button class="mobile-inquire-btn">Inquire Now</button>
        
        <div class="mobile-contact">
            <a href="tel:..."><i></i> Phone</a>
            <a href="mailto:..."><i></i> Email</a>
            <a href="https://wa.me/..."><i></i> WhatsApp</a>
        </div>
    </div>
</div>
```

### Behavior:
```javascript
// Open
hamburger.click → 
  - Change hamburger to X
  - Show menu (transform: translateX(0))
  - Lock body scroll (overflow: hidden)

// Close
X.click / link.click / outside.click / Escape key →
  - Change X to hamburger
  - Hide menu (transform: translateX(100%))
  - Unlock body scroll
```

### Styling:
- Full width panel
- Dark green background #123B2A
- Padding: 24px 20px
- Links: 18px, padding 16px
- Active link: gold #C79A3B
- Z-index: 1000

## 9. MOBILE RESPONSIVE

### Header Mobile:
```
Height: 64px
Padding: 0 20px
Logo: 44px
Brand: 14px (hide tagline)
Show: Logo, Brand, WhatsApp, Hamburger
Hide: Email, Phone icons
```

### Hero Mobile:
```
Padding: 104px 20px 48px
Headline: 38px
Subheadline: 20px
Cards: 3 per row (2 columns)
  Height: 104px
  Icon: 28px
  Label: 13px
  Gap: 10px
Video: Full width, margin-top 24px
  Aspect-ratio: 16/10
  Max-width: none
```

### Carousel Mobile (< 640px):
```css
.carousel {
    scroll-snap-type: x mandatory;
    scroll-padding: 0;
}

.card {
    flex: 0 0 100%;
    max-width: 100%;
    scroll-snap-align: start;
    scroll-snap-stop: always;
}
```

## 10. PROOF REQUIREMENTS

Before marking complete, provide:

1. **Full Screenshots:**
   - Homepage 1440px (all sections visible)
   - Hero section showing video playing
   - Each carousel showing slide 1 and slide 2 after arrow
   - Mobile menu open with X button
   - Mobile 390px each section

2. **Gap Measurements Table:**
   | Section | Padding Top | Padding Bottom | Gap to Next |
   |---------|-------------|----------------|-------------|
   | Hero | 128px | 56px | 40px |
   | Tours | 40px | 52px | 104px |
   | Destinations | 52px | 52px | 104px |
   | ... | ... | ... | ... |

3. **Clicked Tests:**
   - Tour card → opens tour-detail.html?id=correct-id
   - Destination card → opens tours.html?destination=uganda with filter
   - Arrows → scroll exactly one card
   - Menu X → closes menu
   - Video → plays (confirm filename used)

4. **Search Confirmations:**
   - Zero em dash (—) in content
   - Zero en dash (–) in content
   - Zero AI words in content
   - Zero broken images
   - Zero horizontal scroll on any breakpoint

## FILES TO CREATE/MODIFY

1. **css/main.css** - Complete rebuild, clean slate
2. **js/main-new.js** - Carousel logic, menu logic, video controls
3. **index.html** - Complete rebuild following structure above
4. All other pages following same system

## STEP-BY-STEP EXECUTION ORDER

1. Create clean CSS file with ONLY spacing system
2. Build header matching reference exactly
3. Build hero with proper video and layout
4. Build ONE carousel section completely
5. Test carousel behavior desktop/tablet/mobile
6. Apply same pattern to all other sections
7. Build mobile menu with close functionality
8. Test all click targets
9. Remove all AI copy
10. Final gap audit and screenshots

---

**This is a COMPLETE REBUILD, not patches.**
**Start fresh with clean CSS following reference site patterns.**
