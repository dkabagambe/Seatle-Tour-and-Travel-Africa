// ===================================
// Seatle Tours & Travel Africa - Main JavaScript
// ===================================

document.addEventListener('DOMContentLoaded', function() {
    
    // ===================================
    // HEADER SCROLL EFFECT - DEBOUNCED
    // ===================================
    const header = document.getElementById('header');
    const siteHeader = document.getElementById('siteHeader');
    
    // Start in hero-mode (transparent) since we're at the top
    if (siteHeader) siteHeader.classList.add('hero-mode');

    let lastScrollY = 0;
    let ticking = false;
    
    function updateHeaderOnScroll() {
        const scrollY = window.scrollY;
        
        // Add hysteresis to prevent flickering
        // Scroll down: switch at 80px
        // Scroll up: switch back at 40px
        if (scrollY > 80 && !siteHeader.classList.contains('scrolled')) {
            siteHeader.classList.add('scrolled');
            siteHeader.classList.remove('hero-mode');
        } else if (scrollY < 40 && siteHeader.classList.contains('scrolled')) {
            siteHeader.classList.remove('scrolled');
            siteHeader.classList.add('hero-mode');
        }
        
        lastScrollY = scrollY;
        ticking = false;
    }

    window.addEventListener('scroll', function() {
        if (!siteHeader) return;
        
        // Use requestAnimationFrame for smooth performance
        if (!ticking) {
            window.requestAnimationFrame(updateHeaderOnScroll);
            ticking = true;
        }
    });

    // ===================================
    // UPGRADED MOBILE MENU - Reference Design
    // ===================================
    const hamburger = document.getElementById('hamburger');
    const mobileMenuOverlay = document.getElementById('mobileMenuOverlay');
    const mobileMenuPanel = document.getElementById('mobileMenuPanel');
    const mobileMenuClose = document.getElementById('mobileMenuClose');
    
    function openMobileMenu() {
        mobileMenuOverlay.classList.add('active');
        mobileMenuPanel.classList.add('active');
        hamburger.classList.add('active');
        document.body.classList.add('menu-open');
        document.body.style.overflow = 'hidden';
    }
    
    function closeMobileMenu() {
        mobileMenuOverlay.classList.remove('active');
        mobileMenuPanel.classList.remove('active');
        hamburger.classList.remove('active');
        document.body.classList.remove('menu-open');
        document.body.style.overflow = '';
        
        // Close any open submenus
        document.querySelectorAll('.mobile-submenu.active').forEach(submenu => {
            submenu.classList.remove('active');
        });
    }
    
    if (hamburger && mobileMenuPanel) {
        // Open menu
        hamburger.addEventListener('click', function(e) {
            e.stopPropagation();
            openMobileMenu();
        });
        
        // Close menu - X button
        if (mobileMenuClose) {
            mobileMenuClose.addEventListener('click', closeMobileMenu);
        }
        
        // Close menu - overlay click
        if (mobileMenuOverlay) {
            mobileMenuOverlay.addEventListener('click', closeMobileMenu);
        }
        
        // Close menu - Escape key
        document.addEventListener('keydown', function(e) {
            if (e.key === 'Escape' && mobileMenuPanel.classList.contains('active')) {
                closeMobileMenu();
            }
        });
        
        // Handle submenu items
        const menuItemsWithSubmenu = document.querySelectorAll('.mobile-menu-item[data-submenu]');
        menuItemsWithSubmenu.forEach(item => {
            item.addEventListener('click', function(e) {
                e.preventDefault();
                const submenuId = this.dataset.submenu;
                const submenu = document.getElementById('submenu' + submenuId.charAt(0).toUpperCase() + submenuId.slice(1));
                
                if (submenu) {
                    submenu.classList.add('active');
                }
            });
        });
        
        // Handle back buttons in submenus
        const backButtons = document.querySelectorAll('.mobile-submenu-back');
        backButtons.forEach(button => {
            button.addEventListener('click', function() {
                this.closest('.mobile-submenu').classList.remove('active');
            });
        });
        
        // Close menu when clicking regular links (not submenu triggers)
        const regularLinks = document.querySelectorAll('.mobile-menu-item:not([data-submenu]), .mobile-submenu-item');
        regularLinks.forEach(link => {
            link.addEventListener('click', function() {
                // Allow navigation, then close menu
                setTimeout(closeMobileMenu, 100);
            });
        });
    }

    // ===================================
    // VIDEO CONTROLS - Play/Pause + Auto-Rotate Videos
    // ===================================
    const videoToggle = document.getElementById('videoToggle');
    const heroVideo = document.getElementById('heroVideo');
    
    // Array of video sources to rotate through
    const videoSources = [
        'images/safari-hero.mp4',
        'images/WhatsApp Video 2025-12-13 at 1.29.02 PM.mp4',
        'images/WhatsApp Video 2025-12-13 at 1.58.26 PM.mp4',
        'images/WhatsApp Video 2025-12-13 at 1.58.56 PM (1).mp4'
    ];
    
    let currentVideoIndex = 0;
    let videoRotationInterval = null;
    let isVideoPaused = false;
    
    // Function to change video
    function changeVideo(index) {
        if (!heroVideo) return;
        
        const wasPlaying = !heroVideo.paused;
        
        // Update video source
        heroVideo.src = videoSources[index];
        
        // Play if it was playing before
        if (wasPlaying && !isVideoPaused) {
            heroVideo.play().catch(err => {
                console.log('Video play prevented:', err);
            });
        }
        
        currentVideoIndex = index;
    }
    
    // Function to go to next video
    function nextVideo() {
        const nextIndex = (currentVideoIndex + 1) % videoSources.length;
        changeVideo(nextIndex);
    }
    
    // Start auto-rotation (every 5 seconds)
    function startVideoRotation() {
        if (videoRotationInterval) {
            clearInterval(videoRotationInterval);
        }
        videoRotationInterval = setInterval(nextVideo, 5000); // 5 seconds
    }
    
    // Stop auto-rotation
    function stopVideoRotation() {
        if (videoRotationInterval) {
            clearInterval(videoRotationInterval);
            videoRotationInterval = null;
        }
    }
    
    // Play/Pause toggle
    if (videoToggle && heroVideo) {
        videoToggle.addEventListener('click', function() {
            if (heroVideo.paused) {
                heroVideo.play();
                videoToggle.innerHTML = '<i class="fas fa-pause"></i>';
                isVideoPaused = false;
                startVideoRotation(); // Resume rotation when playing
            } else {
                heroVideo.pause();
                videoToggle.innerHTML = '<i class="fas fa-play"></i>';
                isVideoPaused = true;
                stopVideoRotation(); // Pause rotation when paused
            }
        });
        
        // Start auto-rotation on page load
        startVideoRotation();
        
        // Preload all videos for smooth transitions
        videoSources.forEach((src, index) => {
            if (index > 0) { // Skip first video as it's already loaded
                const preloadVideo = document.createElement('video');
                preloadVideo.src = src;
                preloadVideo.preload = 'metadata';
            }
        });
    }

    // ===================================
    // SEARCH PILL CLICK
    // ===================================
    const searchToggle = document.getElementById('searchToggle');
    
    if (searchToggle) {
        searchToggle.addEventListener('click', function() {
            // Prevent redirect - page doesn't exist yet
            console.log('Search clicked - tours page not yet created');
            // Optionally scroll to search section
            const searchSection = document.querySelector('.hero-search-section');
            if (searchSection) {
                searchSection.scrollIntoView({ behavior: 'smooth' });
            }
        });
    }

    // ===================================
    // SMOOTH SCROLL
    // ===================================
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            const href = this.getAttribute('href');
            if (href !== '#' && document.querySelector(href)) {
                e.preventDefault();
                document.querySelector(href).scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });

    // ===================================
    // SEARCH FORM HANDLER - BULLETPROOF
    // ===================================
    const searchForm = document.querySelector('.search-form');
    const heroSearchForm = document.getElementById('heroSearchForm');
    
    // Handle both selectors
    const forms = [searchForm, heroSearchForm].filter(f => f);
    
    forms.forEach(form => {
        if (!form) return;
        
        // Remove any action/method attributes
        form.removeAttribute('action');
        form.removeAttribute('method');
        
        // Prevent ALL form submission attempts
        form.addEventListener('submit', function(e) {
            e.preventDefault();
            e.stopPropagation();
            e.stopImmediatePropagation();
            
            console.log('Search form submit blocked - tours page not yet created');
            
            const destination = document.getElementById('destination')?.value || '';
            const tourType = document.getElementById('tour-type')?.value || '';
            const duration = document.getElementById('duration')?.value || '';
            const travelers = document.getElementById('travelers')?.value || '';
            
            // Build filters message
            const filters = [];
            if (destination) filters.push(`Destination: ${destination}`);
            if (tourType) filters.push(`Type: ${tourType}`);
            if (duration) filters.push(`Duration: ${duration}`);
            if (travelers) filters.push(`Travelers: ${travelers}`);
            
            if (filters.length > 0) {
                alert('Search filters:\n' + filters.join('\n') + '\n\nTours page coming soon!');
            } else {
                alert('Please select at least one filter.\n\nTours page coming soon!');
            }
            
            return false;
        }, true); // Use capture phase
        
        // Block button clicks too
        const submitButton = form.querySelector('.search-submit, button[type="submit"]');
        if (submitButton) {
            submitButton.type = 'button'; // Change from submit to button
            submitButton.addEventListener('click', function(e) {
                e.preventDefault();
                e.stopPropagation();
                
                // Manually trigger form validation display
                const destination = document.getElementById('destination')?.value || '';
                const tourType = document.getElementById('tour-type')?.value || '';
                const duration = document.getElementById('duration')?.value || '';
                const travelers = document.getElementById('travelers')?.value || '';
                
                const filters = [];
                if (destination) filters.push(`Destination: ${destination}`);
                if (tourType) filters.push(`Type: ${tourType}`);
                if (duration) filters.push(`Duration: ${duration}`);
                if (travelers) filters.push(`Travelers: ${travelers}`);
                
                if (filters.length > 0) {
                    alert('Search filters:\n' + filters.join('\n') + '\n\nTours page coming soon!');
                } else {
                    alert('Please select at least one filter.\n\nTours page coming soon!');
                }
            });
        }
    });

    // ===================================
    // TESTIMONIALS SLIDER
    // ===================================
    const testimonialsWrapper = document.getElementById('testimonialsWrapper');
    const prevBtn = document.getElementById('prevBtn');
    const nextBtn = document.getElementById('nextBtn');
    const sliderDotsContainer = document.getElementById('sliderDots');
    
    if (testimonialsWrapper) {
        const testimonialCards = testimonialsWrapper.querySelectorAll('.testimonial-card');
        const totalSlides = testimonialCards.length;
        let currentSlide = 0;
        let slidesToShow = 3;
        
        // Update slides to show based on screen width
        function updateSlidesToShow() {
            if (window.innerWidth <= 767) {
                slidesToShow = 1;
            } else if (window.innerWidth <= 991) {
                slidesToShow = 2;
            } else {
                slidesToShow = 3;
            }
            updateSlider();
            createDots();
        }
        
        // Create dots
        function createDots() {
            if (!sliderDotsContainer) return;
            
            sliderDotsContainer.innerHTML = '';
            const totalDots = Math.ceil(totalSlides / slidesToShow);
            
            for (let i = 0; i < totalDots; i++) {
                const dot = document.createElement('div');
                dot.className = `slider-dot ${i === 0 ? 'active' : ''}`;
                dot.addEventListener('click', () => goToSlide(i));
                sliderDotsContainer.appendChild(dot);
            }
        }
        
        // Update slider position
        function updateSlider() {
            const cardWidth = testimonialCards[0].offsetWidth + 20; // Including margin
            const offset = -currentSlide * cardWidth * slidesToShow;
            testimonialsWrapper.style.transform = `translateX(${offset}px)`;
            
            // Update dots
            const dots = sliderDotsContainer.querySelectorAll('.slider-dot');
            dots.forEach((dot, index) => {
                dot.classList.toggle('active', index === Math.floor(currentSlide / slidesToShow));
            });
        }
        
        // Go to specific slide
        function goToSlide(index) {
            currentSlide = index * slidesToShow;
            updateSlider();
        }
        
        // Next slide
        function nextSlide() {
            currentSlide += slidesToShow;
            if (currentSlide >= totalSlides) {
                currentSlide = 0;
            }
            updateSlider();
        }
        
        // Previous slide
        function prevSlide() {
            currentSlide -= slidesToShow;
            if (currentSlide < 0) {
                currentSlide = Math.floor(totalSlides / slidesToShow) * slidesToShow;
            }
            updateSlider();
        }
        
        // Event listeners
        if (prevBtn) prevBtn.addEventListener('click', prevSlide);
        if (nextBtn) nextBtn.addEventListener('click', nextSlide);
        
        // Auto play
        let autoplayInterval = setInterval(nextSlide, 5000);
        
        // Pause on hover
        testimonialsWrapper.addEventListener('mouseenter', () => {
            clearInterval(autoplayInterval);
        });
        
        testimonialsWrapper.addEventListener('mouseleave', () => {
            autoplayInterval = setInterval(nextSlide, 5000);
        });
        
        // Initialize
        updateSlidesToShow();
        
        // Handle window resize
        let resizeTimer;
        window.addEventListener('resize', () => {
            clearTimeout(resizeTimer);
            resizeTimer = setTimeout(updateSlidesToShow, 250);
        });
    }

    // ===================================
    // GALLERY LIGHTBOX
    // ===================================
    const galleryItems = document.querySelectorAll('.gallery-item');
    const lightbox = document.getElementById('lightbox');
    const lightboxImg = document.getElementById('lightboxImg');
    const lightboxClose = document.getElementById('lightboxClose');
    const lightboxPrev = document.getElementById('lightboxPrev');
    const lightboxNext = document.getElementById('lightboxNext');
    
    let currentImageIndex = 0;
    const galleryImages = Array.from(galleryItems).map(item => item.querySelector('img').src);
    
    // Open lightbox
    galleryItems.forEach((item, index) => {
        item.addEventListener('click', function() {
            currentImageIndex = index;
            openLightbox();
        });
    });
    
    function openLightbox() {
        if (lightbox && lightboxImg) {
            lightbox.classList.add('active');
            lightboxImg.src = galleryImages[currentImageIndex];
            document.body.style.overflow = 'hidden';
        }
    }
    
    function closeLightbox() {
        if (lightbox) {
            lightbox.classList.remove('active');
            document.body.style.overflow = '';
        }
    }
    
    function showNextImage() {
        currentImageIndex = (currentImageIndex + 1) % galleryImages.length;
        lightboxImg.src = galleryImages[currentImageIndex];
    }
    
    function showPrevImage() {
        currentImageIndex = (currentImageIndex - 1 + galleryImages.length) % galleryImages.length;
        lightboxImg.src = galleryImages[currentImageIndex];
    }
    
    // Lightbox controls
    if (lightboxClose) lightboxClose.addEventListener('click', closeLightbox);
    if (lightboxNext) lightboxNext.addEventListener('click', showNextImage);
    if (lightboxPrev) lightboxPrev.addEventListener('click', showPrevImage);
    
    // Close on background click
    if (lightbox) {
        lightbox.addEventListener('click', function(e) {
            if (e.target === lightbox) {
                closeLightbox();
            }
        });
    }
    
    // Keyboard navigation
    document.addEventListener('keydown', function(e) {
        if (lightbox && lightbox.classList.contains('active')) {
            if (e.key === 'Escape') closeLightbox();
            if (e.key === 'ArrowRight') showNextImage();
            if (e.key === 'ArrowLeft') showPrevImage();
        }
    });

    // ===================================
    // BACK TO TOP BUTTON
    // ===================================
    const backToTop = document.getElementById('backToTop');
    
    if (backToTop) {
        window.addEventListener('scroll', function() {
            if (window.scrollY > 300) {
                backToTop.classList.add('show');
            } else {
                backToTop.classList.remove('show');
            }
        });
        
        backToTop.addEventListener('click', function() {
            window.scrollTo({
                top: 0,
                behavior: 'smooth'
            });
        });
    }

    // ===================================
    // SCROLL ANIMATIONS (Intersection Observer)
    // ===================================
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };
    
    const observer = new IntersectionObserver(function(entries) {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
            }
        });
    }, observerOptions);
    
    // Animate elements on scroll
    const animateElements = document.querySelectorAll('.destination-card, .tour-card, .feature-box, .experience-card, .step-box, .testimonial-card, .gallery-item, .blog-card');
    
    animateElements.forEach(el => {
        el.style.opacity = '0';
        el.style.transform = 'translateY(30px)';
        el.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
        observer.observe(el);
    });

    // ===================================
    // LAZY LOADING IMAGES
    // ===================================
    const lazyImages = document.querySelectorAll('img[data-src]');
    
    const imageObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const img = entry.target;
                img.src = img.dataset.src;
                img.removeAttribute('data-src');
                imageObserver.unobserve(img);
            }
        });
    });
    
    lazyImages.forEach(img => imageObserver.observe(img));

    // ===================================
    // FORM VALIDATION (Contact Form)
    // ===================================
    const contactForms = document.querySelectorAll('form');
    
    contactForms.forEach(form => {
        form.addEventListener('submit', function(e) {
            const requiredFields = form.querySelectorAll('[required]');
            let isValid = true;
            
            requiredFields.forEach(field => {
                if (!field.value.trim()) {
                    isValid = false;
                    field.style.borderColor = '#dc3545';
                    
                    // Reset border color on input
                    field.addEventListener('input', function() {
                        this.style.borderColor = '';
                    }, { once: true });
                }
            });
            
            if (!isValid && form.classList.contains('requires-validation')) {
                e.preventDefault();
                alert('Please fill in all required fields.');
            }
        });
    });

    // ===================================
    // NUMBER INPUT VALIDATION
    // ===================================
    const numberInputs = document.querySelectorAll('input[type="number"]');
    
    numberInputs.forEach(input => {
        input.addEventListener('input', function() {
            const min = parseInt(this.getAttribute('min'));
            const max = parseInt(this.getAttribute('max'));
            const value = parseInt(this.value);
            
            if (value < min) this.value = min;
            if (value > max) this.value = max;
        });
    });

    // ===================================
    // WHATSAPP MESSAGE PRE-FILL
    // ===================================
    const whatsappLinks = document.querySelectorAll('a[href*="wa.me"]');
    
    whatsappLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            // Add tracking or analytics here if needed
            console.log('WhatsApp link clicked');
        });
    });

    // ===================================
    // DETECT MOBILE DEVICE
    // ===================================
    function isMobileDevice() {
        return /Android|webOS|iPhone|iPad|iPod|BlackBerry|IEMobile|Opera Mini/i.test(navigator.userAgent);
    }
    
    // Adjust parallax effects for mobile
    if (isMobileDevice()) {
        const parallaxElements = document.querySelectorAll('[style*="background-attachment: fixed"]');
        parallaxElements.forEach(el => {
            el.style.backgroundAttachment = 'scroll';
        });
    }

    // ===================================
    // COOKIE CONSENT (Optional)
    // ===================================
    /*
    function checkCookieConsent() {
        if (!localStorage.getItem('cookieConsent')) {
            // Show cookie consent banner
            console.log('Show cookie consent');
        }
    }
    checkCookieConsent();
    */

    // ===================================
    // ANALYTICS TRACKING (Optional)
    // ===================================
    /*
    function trackEvent(category, action, label) {
        if (typeof gtag !== 'undefined') {
            gtag('event', action, {
                'event_category': category,
                'event_label': label
            });
        }
    }
    */

    // ===================================
    // UTILITY: Get Query Parameters
    // ===================================
    function getQueryParam(param) {
        const urlParams = new URLSearchParams(window.location.search);
        return urlParams.get(param);
    }
    
    // Auto-fill tour name in contact form if coming from a tour page
    const tourParam = getQueryParam('tour');
    const tourInputs = document.querySelectorAll('input[name="tour"], select[name="tour"]');
    
    if (tourParam && tourInputs.length > 0) {
        tourInputs.forEach(input => {
            input.value = tourParam;
        });
    }

    // ===================================
    // PERFORMANCE: Debounce Function
    // ===================================
    function debounce(func, wait) {
        let timeout;
        return function executedFunction(...args) {
            const later = () => {
                clearTimeout(timeout);
                func(...args);
            };
            clearTimeout(timeout);
            timeout = setTimeout(later, wait);
        };
    }

    // ===================================
    // WINDOW RESIZE HANDLER
    // ===================================
    const handleResize = debounce(function() {
        // Handle any resize-dependent functionality
        console.log('Window resized');
    }, 250);
    
    window.addEventListener('resize', handleResize);

    // ===================================
    // PAGE LOAD COMPLETE
    // ===================================
    console.log('Seatle Tours & Travel Africa - Website Loaded Successfully');
});

// ===================================
// SERVICE WORKER (Progressive Web App - Optional)
// ===================================
/*
if ('serviceWorker' in navigator) {
    window.addEventListener('load', () => {
        navigator.serviceWorker.register('/sw.js')
            .then(reg => console.log('Service Worker registered'))
            .catch(err => console.log('Service Worker registration failed'));
    });
}
*/

// ===================================
// CAROUSEL FUNCTIONALITY - FIX #5
// ===================================

// Initialize carousels
function initializeCarousels() {
    const carousels = document.querySelectorAll('.carousel-track');
    
    carousels.forEach(carousel => {
        const parentSection = carousel.closest('.tours-carousel-section, .destinations-carousel-section, .experiences-section, .testimonials, .gallery');
        const carouselId = carousel.id;
        const carouselType = carouselId.replace('-carousel', '');
        
        // Get navigation buttons
        const prevBtn = parentSection.querySelector(`.carousel-prev[data-carousel="${carouselType}"], .slider-btn.prev`);
        const nextBtn = parentSection.querySelector(`.carousel-next[data-carousel="${carouselType}"], .slider-btn.next`);
        
        if (!prevBtn || !nextBtn) return;
        
        // Get slides to show based on screen width
        function getSlidesToShow() {
            if (window.innerWidth <= 640) return 1; // Mobile: ONE SLIDE - FIX #5
            if (window.innerWidth <= 1024) return 2; // Tablet: TWO SLIDES - FIX #5
            return 4; // Desktop
        }
        
        // Calculate one full slide/card width including gap
        function getSlideWidth() {
            const card = carousel.querySelector('.carousel-card, .testimonial-card, .gallery-item');
            if (!card) return 0;
            
            const slidesToShow = getSlidesToShow();
            const containerWidth = carousel.offsetWidth;
            const gap = window.innerWidth <= 640 ? 16 : 24;
            
            // ONE SLIDE WIDTH - FIX #5
            if (window.innerWidth <= 640) {
                return containerWidth; // Full width on mobile
            } else if (window.innerWidth <= 1024) {
                return (containerWidth - gap) / 2; // Half width on tablet
            }
            
            return (containerWidth - (gap * 3)) / 4; // Quarter width on desktop
        }
        
        // Update button states
        function updateButtons() {
            const isAtStart = carousel.scrollLeft <= 10;
            const isAtEnd = carousel.scrollLeft >= (carousel.scrollWidth - carousel.clientWidth - 10);
            
            prevBtn.disabled = isAtStart;
            nextBtn.disabled = isAtEnd;
            
            prevBtn.style.opacity = isAtStart ? '0.3' : '1';
            nextBtn.style.opacity = isAtEnd ? '0.3' : '1';
        }
        
        // Scroll by ONE SLIDE - FIX #5
        function scrollCarousel(direction) {
            const slideWidth = getSlideWidth();
            const gap = window.innerWidth <= 640 ? 16 : 24;
            const scrollAmount = direction === 'next' ? (slideWidth + gap) : -(slideWidth + gap);
            
            carousel.scrollBy({
                left: scrollAmount,
                behavior: 'smooth'
            });
            
            // Update buttons after scroll completes
            setTimeout(updateButtons, 300);
        }
        
        // Event listeners
        prevBtn.addEventListener('click', () => scrollCarousel('prev'));
        nextBtn.addEventListener('click', () => scrollCarousel('next'));
        
        carousel.addEventListener('scroll', updateButtons);
        window.addEventListener('resize', updateButtons);
        
        // Initial button state
        updateButtons();
        
        // Touch/drag support for mobile
        let isDown = false;
        let startX;
        let scrollLeft;
        
        carousel.addEventListener('mousedown', (e) => {
            isDown = true;
            carousel.style.cursor = 'grabbing';
            startX = e.pageX - carousel.offsetLeft;
            scrollLeft = carousel.scrollLeft;
        });
        
        carousel.addEventListener('mouseleave', () => {
            isDown = false;
            carousel.style.cursor = 'grab';
        });
        
        carousel.addEventListener('mouseup', () => {
            isDown = false;
            carousel.style.cursor = 'grab';
        });
        
        carousel.addEventListener('mousemove', (e) => {
            if (!isDown) return;
            e.preventDefault();
            const x = e.pageX - carousel.offsetLeft;
            const walk = (x - startX) * 2;
            carousel.scrollLeft = scrollLeft - walk;
        });
    });
}

// ===================================
// STICKY MINI NAV
// ===================================

function initializeStickyNav() {
    // Create sticky nav if it doesn't exist
    let stickyNav = document.querySelector('.sticky-mini-nav');
    
    if (!stickyNav) {
        stickyNav = document.createElement('div');
        stickyNav.className = 'sticky-mini-nav';
        stickyNav.innerHTML = `
            <div class="sticky-mini-nav-content">
                <div class="sticky-mini-nav-brand">Seatle Tours & Travel Africa</div>
                <div class="sticky-mini-nav-links">
                    <a href="index.html">Home</a>
                    <a href="#">Destinations</a>
                    <a href="#">Tours</a>
                    <a href="#">Experiences</a>
                    <a href="#">Themes</a>
                    <a href="#">Gallery</a>
                    <a href="#travel-guides">Guide</a>
                    <a href="#">About Us</a>
                    <a href="#">Contact</a>
                </div>
                <a href="#" class="sticky-mini-nav-cta">Enquire Now</a>
            </div>
        `;
        document.body.appendChild(stickyNav);
    }
    
    const hero = document.querySelector('.hero');
    if (!hero) return;
    
    const heroHeight = hero.offsetHeight;
    
    function handleStickyNav() {
        const scrollPosition = window.scrollY;
        
        if (scrollPosition > heroHeight) {
            stickyNav.classList.add('visible');
        } else {
            stickyNav.classList.remove('visible');
        }
    }
    
    window.addEventListener('scroll', handleStickyNav);
    handleStickyNav(); // Initial check
}

// ===================================
// INITIALIZE ALL CAROUSEL FEATURES
// ===================================

document.addEventListener('DOMContentLoaded', () => {
    initializeCarousels();
    initializeStickyNav();
});


    // ===================================
    // PREVENT TOUR CARD CLICKS - PRESENTATION MODE - NUCLEAR OPTION
    // ===================================
    
    // STEP 1: Remove href attributes entirely from all problematic links
    document.querySelectorAll('.carousel-card-link').forEach(link => {
        link.removeAttribute('href');
        link.style.cursor = 'pointer';
        link.addEventListener('click', function(e) {
            e.preventDefault();
            e.stopPropagation();
            e.stopImmediatePropagation();
            const cardTitle = this.closest('.carousel-card')?.querySelector('.carousel-card-title')?.textContent || 'this tour';
            alert(`Tour details page coming soon!\n\nInterested in ${cardTitle}?\nContact us via WhatsApp or email.`);
            return false;
        });
    });
    
    // STEP 2: Remove href from tour buttons
    document.querySelectorAll('.btn-tour-view, .btn-tour-enquire').forEach(btn => {
        btn.removeAttribute('href');
        btn.style.cursor = 'pointer';
        btn.addEventListener('click', function(e) {
            e.preventDefault();
            e.stopPropagation();
            const cardTitle = this.closest('.carousel-card')?.querySelector('.carousel-card-title')?.textContent || 'this tour';
            alert(`Tour details page coming soon!\n\nInterested in ${cardTitle}?\nContact us via WhatsApp or email.`);
            return false;
        });
    });
    
    // STEP 3: AGGRESSIVE - Catch ALL clicks on the entire document
    document.addEventListener('click', function(e) {
        const target = e.target.closest('a');
        if (!target) return;
        
        const href = target.getAttribute('href') || target.href || '';
        
        // Block any navigation to non-existent pages
        if (href && (
            href.includes('tour-detail.html') ||
            href.includes('tours.html') ||
            href.includes('experiences.html') ||
            href.includes('destinations.html') ||
            href.includes('about.html') ||
            href.includes('gallery.html') ||
            href.includes('contact.html') ||
            href.includes('blog.html') ||
            href.includes('terms.html') ||
            href.includes('privacy.html')
        )) {
            e.preventDefault();
            e.stopPropagation();
            e.stopImmediatePropagation();
            console.log('BLOCKED navigation to:', href);
            alert('This page is not yet created.\n\nPlease contact us via WhatsApp or email for more information.');
            return false;
        }
    }, true); // Capture phase
    
    // STEP 4: Block any programmatic navigation
    const originalPushState = history.pushState;
    const originalReplaceState = history.replaceState;
    
    history.pushState = function(state, title, url) {
        if (url && (
            url.includes('tour-detail.html') ||
            url.includes('tours.html') ||
            url.includes('experiences.html')
        )) {
            console.log('BLOCKED history.pushState to:', url);
            return;
        }
        return originalPushState.apply(history, arguments);
    };
    
    history.replaceState = function(state, title, url) {
        if (url && (
            url.includes('tour-detail.html') ||
            url.includes('tours.html') ||
            url.includes('experiences.html')
        )) {
            console.log('BLOCKED history.replaceState to:', url);
            return;
        }
        return originalReplaceState.apply(history, arguments);
    };

    // STEP 5: Prevent any # link that might try to navigate (except mobile menu)
    document.querySelectorAll('a[href="#"]').forEach(link => {
        if (link.classList.contains('mobile-menu-item') || 
            link.classList.contains('mobile-submenu-item') ||
            link.getAttribute('data-submenu')) {
            return;
        }
        link.addEventListener('click', function(e) {
            e.preventDefault();
        });
    });

