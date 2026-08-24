/**
 * Winni Cakes Quick-Commerce Frontend Application
 * Dehri-on-Sone Hub • Serving Sasaram, Dehri & Aurangabad
 * Powered by Alpine.js, GSAP 3 & Swiper.js
 */

document.addEventListener('alpine:init', () => {
  Alpine.store('app', {
    // Preloader state
    preloaderVisible: true,

    // Modal states
    locationModalOpen: false,
    cartDrawerOpen: false,
    searchModalOpen: false,
    
    // Location state
    selectedCity: 'Dehri-on-Sone',
    selectedArea: 'Station Road / Dalmianagar',
    deliveryTimeEstimate: '10 - 15 Mins',
    detectingLocation: false,
    locationSuccessMessage: '',

    cities: [
      {
        name: 'Dehri-on-Sone',
        tag: 'Primary Store Hub',
        time: '10-15 Mins',
        status: 'Open • Fast 10 Min Delivery',
        areas: 'Station Road, Dalmianagar, Pali Bridge, Bus Stand, Main Market',
        icon: 'bolt'
      },
      {
        name: 'Sasaram',
        tag: 'Express Zone',
        time: '20-30 Mins',
        status: 'Open • Express Delivery Slots',
        areas: 'Post Office Chowk, GT Road, Rauza, Dharamsala, Fazal Ganj',
        icon: 'truck-fast'
      },
      {
        name: 'Aurangabad',
        tag: 'Express Zone',
        time: '25-35 Mins',
        status: 'Open • Express Delivery Slots',
        areas: 'Ramesh Chowk, Overbridge Road, MG Road, New Colony',
        icon: 'location-dot'
      }
    ],

    // Search state
    searchQuery: '',
    searchPlaceholderList: [
      'Search "Oreo Chocolate Cake"...',
      'Search "Pineapple Swirl Cake"...',
      'Search "Anniversary Theme Cake"...',
      'Search "Paneer Cheese Burst Pizza"...',
      'Search "Red Velvet Cupcakes"...',
      'Search "Birthday Balloons & Party Kit"...'
    ],
    searchSuggestions: [
      { name: 'Oreo Truffle Cake', category: 'Cakes', speed: '⚡ 10 mins' },
      { name: 'Pineapple Glaze Cake', category: 'Cakes', speed: '⚡ 10 mins' },
      { name: 'Anniversary Calendar Cake', category: 'Theme Cakes', speed: '⚡ 25 mins' },
      { name: '3D Spider-Man Cake', category: 'Theme Cakes', speed: '⚡ 25 mins' },
      { name: 'Red Velvet Cupcakes', category: 'Pastries', speed: '⚡ 10 mins' },
      { name: 'Paneer Tikka Pizza', category: 'Food', speed: '⚡ 15 mins' },
      { name: 'Party Balloon Kit', category: 'Decorations', speed: '⚡ 10 mins' }
    ],

    // Cart state
    cart: {},
    activeCategory: 'all',

    // Wishlist state
    wishlist: {},

    toggleWishlist(productId) {
      if (this.wishlist[productId]) {
        delete this.wishlist[productId];
        this.triggerToast('Removed from Wishlist');
      } else {
        this.wishlist[productId] = true;
        this.triggerToast('Saved to Wishlist ❤️');
      }
    },

    isWishlisted(productId) {
      return !!this.wishlist[productId];
    },

    // Cart Computed properties
    get cartItems() {
      return Object.values(this.cart);
    },

    get cartCount() {
      return Object.values(this.cart).reduce((sum, item) => sum + item.qty, 0);
    },

    get cartSubtotal() {
      return Object.values(this.cart).reduce((sum, item) => sum + (item.price * item.qty), 0);
    },

    get freeDeliveryThreshold() {
      return 299;
    },

    get freeDeliveryRemaining() {
      const remaining = this.freeDeliveryThreshold - this.cartSubtotal;
      return remaining > 0 ? remaining : 0;
    },

    // Cart Methods
    addItem(product) {
      if (this.cart[product.id]) {
        this.cart[product.id].qty += 1;
      } else {
        this.cart[product.id] = {
          id: product.id,
          name: product.name,
          price: product.price,
          mrp: product.mrp || product.price,
          image: product.image,
          weight: product.weight || '500g',
          qty: 1,
          isEggless: true
        };
      }
      this.triggerToast(`Added ${product.name} to cart! 🛍️`);
    },

    removeItem(productId) {
      if (this.cart[productId]) {
        if (this.cart[productId].qty > 1) {
          this.cart[productId].qty -= 1;
        } else {
          delete this.cart[productId];
        }
      }
    },

    getItemQty(productId) {
      return this.cart[productId] ? this.cart[productId].qty : 0;
    },

    clearCart() {
      this.cart = {};
    },

    // Location methods
    selectCity(cityName) {
      this.selectedCity = cityName;
      const matched = this.cities.find(c => c.name === cityName);
      if (matched) {
        this.deliveryTimeEstimate = matched.time;
      }
      this.locationModalOpen = false;
      this.triggerToast(`Delivery location set to ${cityName} (${this.deliveryTimeEstimate})`);
    },

    detectGPS() {
      this.detectingLocation = true;
      this.locationSuccessMessage = '';
      setTimeout(() => {
        this.detectingLocation = false;
        this.selectedCity = 'Dehri-on-Sone';
        this.deliveryTimeEstimate = '10 - 15 Mins';
        this.locationSuccessMessage = '📍 GPS Detected: Station Road, Dehri-on-Sone Hub';
        setTimeout(() => {
          this.locationModalOpen = false;
          this.locationSuccessMessage = '';
        }, 1200);
      }, 900);
    },

    // Toast notification
    toastMessage: '',
    showToast: false,
    triggerToast(msg) {
      this.toastMessage = msg;
      this.showToast = true;
      clearTimeout(this._toastTimer);
      this._toastTimer = setTimeout(() => {
        this.showToast = false;
      }, 2500);
    }
  });
});

// GSAP Animations, Preloader & Swiper setup
document.addEventListener('DOMContentLoaded', () => {
  // 1. Preloader auto dismiss
  const preloader = document.getElementById('winni-preloader');
  if (preloader) {
    setTimeout(() => {
      preloader.style.opacity = '0';
      preloader.style.pointerEvents = 'none';
      setTimeout(() => {
        preloader.style.display = 'none';
      }, 400);
    }, 280);
  }

  // 2. Initialize Swiper for Category carousel on mobile
  if (typeof Swiper !== 'undefined') {
    new Swiper('.category-swiper', {
      slidesPerView: 'auto',
      spaceBetween: 12,
      freeMode: true,
      grabCursor: true,
      pagination: {
        el: '.category-swiper-pagination',
        clickable: true,
      },
      breakpoints: {
        640: {
          slidesPerView: 4,
          spaceBetween: 16,
        },
        768: {
          slidesPerView: 5,
          spaceBetween: 16,
        },
        1024: {
          slidesPerView: 7,
          spaceBetween: 20,
        }
      }
    });

    // Testimonial Swiper
    new Swiper('.testimonial-swiper', {
      slidesPerView: 1,
      spaceBetween: 20,
      autoplay: {
        delay: 4500,
        disableOnInteraction: false,
      },
      pagination: {
        el: '.testimonial-pagination',
        clickable: true,
      },
      breakpoints: {
        768: {
          slidesPerView: 2,
          spaceBetween: 24,
        },
        1024: {
          slidesPerView: 3,
          spaceBetween: 24,
        }
      }
    });
  }

  // 3. GSAP Animations
  if (typeof gsap !== 'undefined') {
    // Hero Entrance
    const heroTl = gsap.timeline({ defaults: { ease: 'power3.out' } });

    heroTl.from('.hero-badge', {
      opacity: 0,
      y: -15,
      scale: 0.92,
      duration: 0.5,
      delay: 0.1
    })
    .from('.hero-title', {
      opacity: 0,
      y: 25,
      duration: 0.7
    }, '-=0.3')
    .from('.hero-subtext', {
      opacity: 0,
      y: 15,
      duration: 0.5
    }, '-=0.4')
    .from('.hero-locations', {
      opacity: 0,
      y: 12,
      duration: 0.4
    }, '-=0.3')
    .from('.hero-cta-group', {
      opacity: 0,
      y: 18,
      duration: 0.5
    }, '-=0.3')
    .from('.hero-image-card', {
      opacity: 0,
      scale: 0.94,
      duration: 0.8,
      ease: 'back.out(1.3)'
    }, '-=0.5')
    .from('.hero-floating-pill', {
      opacity: 0,
      scale: 0.6,
      stagger: 0.12,
      duration: 0.4,
      ease: 'back.out(2)'
    }, '-=0.4');

    // ScrollTrigger elements
    if (typeof ScrollTrigger !== 'undefined') {
      gsap.registerPlugin(ScrollTrigger);

      gsap.from('.delivery-step-card', {
        scrollTrigger: {
          trigger: '.delivery-steps-container',
          start: 'top 82%',
        },
        opacity: 0,
        y: 25,
        stagger: 0.12,
        duration: 0.6,
        ease: 'power2.out'
      });

      gsap.from('.product-card-anim', {
        scrollTrigger: {
          trigger: '.products-section',
          start: 'top 88%',
        },
        opacity: 0,
        y: 20,
        stagger: 0.08,
        duration: 0.5,
        ease: 'power2.out'
      });
    }
  }

  // 4. Animated search placeholder typing effect
  const searchInputs = document.querySelectorAll('.animated-search-input');
  if (searchInputs.length > 0) {
    const placeholders = [
      'Search "Oreo Chocolate Cake"...',
      'Search "Pineapple Swirl Cake"...',
      'Search "Custom Anniversary Cake"...',
      'Search "3D Spider-Man Cake"...',
      'Search "Red Velvet Cupcakes"...',
      'Search "Paneer Cheese Burst Pizza"...',
      'Search "Party Balloons & Supplies"...'
    ];
    let pIndex = 0;
    let charIndex = 0;
    let isDeleting = false;
    let currentText = '';

    function typeEffect() {
      const fullText = placeholders[pIndex];
      if (isDeleting) {
        currentText = fullText.substring(0, charIndex - 1);
        charIndex--;
      } else {
        currentText = fullText.substring(0, charIndex + 1);
        charIndex++;
      }

      searchInputs.forEach(input => {
        if (input !== document.activeElement && input.value === '') {
          input.placeholder = currentText;
        }
      });

      let speed = isDeleting ? 30 : 60;
      if (!isDeleting && charIndex === fullText.length) {
        speed = 2200;
        isDeleting = true;
      } else if (isDeleting && charIndex === 0) {
        isDeleting = false;
        pIndex = (pIndex + 1) % placeholders.length;
        speed = 400;
      }

      setTimeout(typeEffect, speed);
    }

    typeEffect();
  }
});
