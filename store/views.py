from django.shortcuts import render, Http404

# ==============================================================================
# GLOBAL CATALOG DATA (AUTHENTIC REAL ASSETS ONLY)
# ==============================================================================

BRANCH_INFO = {
    'brand_name': 'Winni Cakes & More',
    'branch_title': 'Dehri-on-Sone Branch',
    'enterprise_name': 'Gauri Vishwanath Enterprises',
    'reg_number': 'Reg. No. 100CDPS2424N1ZN',
    'eggless_guarantee': '100% Eggless Pure Vegetarian Bakery',
    'address': 'Station Road / Cinema Hall Chauraha, Dehri-on-Sone, Rohtas, Bihar',
    'phone': '+91 90650 12177',
    'whatsapp': '+919065012177',
    'email': 'dehri@winnicakes.in',
    'serving_cities': [
        {
            'name': 'Dehri-on-Sone',
            'delivery_time': '10 - 15 Mins',
            'badge': 'Primary Store Hub',
            'status': 'Open • Delivering Now',
            'is_active': True,
            'areas': 'Station Road, Dalmianagar, Pali Bridge, Bus Stand, Main Market'
        },
        {
            'name': 'Sasaram',
            'delivery_time': '20 - 30 Mins',
            'badge': 'Express Corridor',
            'status': 'Open • Express Slots',
            'is_active': False,
            'areas': 'Post Office Chowk, GT Road, Rauza, Dharamsala, Fazal Ganj'
        },
        {
            'name': 'Aurangabad',
            'delivery_time': '25 - 35 Mins',
            'badge': 'Express Zone',
            'status': 'Open • Express Slots',
            'is_active': False,
            'areas': 'Ramesh Chowk, Overbridge Road, MG Road, New Colony'
        },
    ]
}

CATEGORIES = [
    {
        'id': 'cakes',
        'slug': 'cakes',
        'name': 'Fresh Cream & Truffle Cakes',
        'icon': '🎂',
        'count': '4 Bestsellers',
        'highlight': 'Oreo, Pineapple, Blueberry & Dutch Truffle',
        'subtitle': 'Freshly baked 100% Eggless celebration cakes delivered in 10 minutes.',
        'subcategories': ['All Cakes', 'Chocolate Cakes', 'Fruit Cakes', 'Truffle Cakes'],
        'popular': True,
    },
    {
        'id': 'theme-cakes',
        'slug': 'theme-cakes',
        'name': '3D & Designer Theme Cakes',
        'icon': '✨',
        'count': '5 Masterpieces',
        'highlight': 'Anniversary, 2-Tier & Kids Themes',
        'subtitle': 'Handcrafted milestone cakes sculpted to perfection for birthdays and anniversaries.',
        'subcategories': ['All Themes', 'Anniversary Cakes', '2-Tier Cakes', 'Kids & Marvel Cakes'],
        'popular': True,
    },
    {
        'id': 'cupcakes-bakery',
        'slug': 'cupcakes-bakery',
        'name': 'Bakery & Cupcakes',
        'icon': '🧁',
        'count': 'Fresh Box',
        'highlight': 'Red Velvet & Pastries',
        'subtitle': 'Artisan frosted cupcakes and fresh bakery snacks baked daily in our live ovens.',
        'subcategories': ['All Bakery', 'Cupcakes', 'Pastry Slices'],
        'popular': True,
    },
    {
        'id': 'celebration-combos',
        'slug': 'celebration-combos',
        'name': 'Celebration Combos',
        'icon': '🎉',
        'count': 'Value Packs',
        'highlight': 'Cake + Cupcakes Party Packs',
        'subtitle': 'Complete value celebration packages for family gatherings.',
        'subcategories': ['All Combos', 'Birthday Combos', 'Anniversary Combos'],
        'popular': True,
    },
]

# 100% Authentic Products using real provided images
PRODUCTS = [
    # 1. Signature Oreo Chocolate Ganache Cake
    {
        'id': 'prod_1',
        'name': 'Signature Oreo Chocolate Ganache Cake',
        'slug': 'signature-oreo-chocolate-ganache-cake',
        'category_slug': 'cakes',
        'category_name': 'Fresh Cream & Truffle Cakes',
        'subcategory': 'Chocolate Cakes',
        'price': 499,
        'mrp': 649,
        'discount': '23% OFF',
        'rating': 4.9,
        'reviews_count': 342,
        'image': 'images/products/oreo_drip_cake.png',
        'gallery': [
            'images/products/oreo_drip_cake.png',
            'images/products/oreo_drip_cake_hero.png',
            'images/products/dark_oreo_confetti_cake.png',
        ],
        'delivery_time': '10 MINS',
        'tag': 'Bestseller',
        'badge_color': 'purple',
        'description': 'Rich dark Belgian chocolate ganache layered between moist chocolate sponge, crowned with real crispy Oreo cookies, whipped rosettes, and dark chocolate dripping glaze.',
        'is_eggless': True,
        'weight': '500g (1 lb)',
        'weight_options': [
            {'label': '0.5 KG (1 lb)', 'weight': '500g', 'price': 499, 'mrp': 649, 'servings': '4-6 people'},
            {'label': '1.0 KG (2.2 lbs)', 'weight': '1000g', 'price': 899, 'mrp': 1199, 'servings': '8-12 people'},
            {'label': '1.5 KG (3.3 lbs)', 'weight': '1500g', 'price': 1299, 'mrp': 1699, 'servings': '14-18 people'},
            {'label': '2.0 KG (4.4 lbs)', 'weight': '2000g', 'price': 1699, 'mrp': 2199, 'servings': '20-25 people'},
        ],
        'flavor': 'Belgian Dark Truffle & Oreo Cream',
        'ingredients': '100% Pure Cocoa, Condensed Milk, Whipped Cream, Oreo Crunch, Dark Ganache, Vanilla Essence.',
        'occasion': ['Birthday', 'Anniversary', 'Party'],
        'is_available': True,
    },

    # 2. Fresh Pineapple Glaze Swirl Cake
    {
        'id': 'prod_2',
        'name': 'Fresh Pineapple Glaze Swirl Cake',
        'slug': 'fresh-pineapple-glaze-swirl-cake',
        'category_slug': 'cakes',
        'category_name': 'Fresh Cream & Truffle Cakes',
        'subcategory': 'Fruit Cakes',
        'price': 399,
        'mrp': 499,
        'discount': '20% OFF',
        'rating': 4.8,
        'reviews_count': 218,
        'image': 'images/products/pineapple_swirl_cake.png',
        'gallery': [
            'images/products/pineapple_swirl_cake.png',
            'images/products/blueberry_choco_curl_cake.png',
        ],
        'delivery_time': '10 MINS',
        'tag': 'Trending',
        'badge_color': 'amber',
        'description': 'Light and airy vanilla sponge layered with juicy pineapple compote chunks, iced in smooth vanilla whipped cream and finished with signature yellow spiral glaze.',
        'is_eggless': True,
        'weight': '500g (1 lb)',
        'weight_options': [
            {'label': '0.5 KG', 'weight': '500g', 'price': 399, 'mrp': 499, 'servings': '4-6 people'},
            {'label': '1.0 KG', 'weight': '1000g', 'price': 749, 'mrp': 999, 'servings': '8-12 people'},
            {'label': '1.5 KG', 'weight': '1500g', 'price': 1099, 'mrp': 1449, 'servings': '14-18 people'},
        ],
        'flavor': 'Tropical Pineapple Delight',
        'ingredients': 'Fresh Pineapple Chunks, Whipped Cream, Vanilla Sponge, Pineapple Glaze.',
        'occasion': ['Birthday', 'Celebration'],
        'is_available': True,
    },

    # 3. Blueberry Truffle with White Choco Curls
    {
        'id': 'prod_3',
        'name': 'Blueberry Truffle with White Choco Curls',
        'slug': 'blueberry-truffle-white-choco-curls',
        'category_slug': 'cakes',
        'category_name': 'Fresh Cream & Truffle Cakes',
        'subcategory': 'Truffle Cakes',
        'price': 549,
        'mrp': 699,
        'discount': '21% OFF',
        'rating': 4.9,
        'reviews_count': 185,
        'image': 'images/products/blueberry_choco_curl_cake.png',
        'gallery': [
            'images/products/blueberry_choco_curl_cake.png',
            'images/products/pineapple_swirl_cake.png',
        ],
        'delivery_time': '12 MINS',
        'tag': 'Chef Special',
        'badge_color': 'indigo',
        'description': 'Exotic Canadian wild blueberry compote layered with rich chocolate ganache drips, delicate white chocolate curls, and glazed red cherries on top.',
        'is_eggless': True,
        'weight': '500g (1 lb)',
        'weight_options': [
            {'label': '0.5 KG', 'weight': '500g', 'price': 549, 'mrp': 699, 'servings': '4-6 people'},
            {'label': '1.0 KG', 'weight': '1000g', 'price': 999, 'mrp': 1299, 'servings': '8-12 people'},
        ],
        'flavor': 'Wild Blueberry & Dark Ganache',
        'ingredients': 'Blueberry Compote, White Chocolate Curls, Cocoa Sponge, Cherries.',
        'occasion': ['Birthday', 'Anniversary'],
        'is_available': True,
    },

    # 4. Dark Dutch Truffle Oreo Confetti Cake
    {
        'id': 'prod_4',
        'name': 'Dark Dutch Truffle Oreo Confetti Cake',
        'slug': 'dark-dutch-truffle-oreo-confetti-cake',
        'category_slug': 'cakes',
        'category_name': 'Fresh Cream & Truffle Cakes',
        'subcategory': 'Chocolate Cakes',
        'price': 529,
        'mrp': 679,
        'discount': '22% OFF',
        'rating': 4.7,
        'reviews_count': 164,
        'image': 'images/products/dark_oreo_confetti_cake.png',
        'gallery': [
            'images/products/dark_oreo_confetti_cake.png',
            'images/products/oreo_drip_cake.png',
        ],
        'delivery_time': '12 MINS',
        'tag': 'Popular',
        'badge_color': 'pink',
        'description': 'Double Dutch truffle iced with dark fudge glaze, colorful festive confetti sprinkles, and trio of crunchy Oreos on piped frosting.',
        'is_eggless': True,
        'weight': '500g (1 lb)',
        'weight_options': [
            {'label': '0.5 KG', 'weight': '500g', 'price': 529, 'mrp': 679, 'servings': '4-6 people'},
            {'label': '1.0 KG', 'weight': '1000g', 'price': 949, 'mrp': 1249, 'servings': '8-12 people'},
        ],
        'flavor': 'Double Dutch Truffle',
        'ingredients': 'Dutch Cocoa, Chocolate Sponge, Rainbow Confetti, Oreos.',
        'occasion': ['Party', 'Birthday'],
        'is_available': True,
    },

    # 5. Festive Red Velvet & Cream Cupcakes
    {
        'id': 'prod_5',
        'name': 'Festive Red Velvet & Cream Cupcakes',
        'slug': 'festive-red-velvet-cream-cupcakes',
        'category_slug': 'cupcakes-bakery',
        'category_name': 'Bakery & Cupcakes',
        'subcategory': 'Cupcakes',
        'price': 249,
        'mrp': 320,
        'discount': '22% OFF',
        'rating': 4.9,
        'reviews_count': 96,
        'image': 'images/products/redvelvet_cupcakes.png',
        'gallery': [
            'images/products/redvelvet_cupcakes.png',
            'images/products/oreo_drip_cake.png',
        ],
        'delivery_time': '10 MINS',
        'tag': 'Pack of 4',
        'badge_color': 'pink',
        'description': 'Ultra-soft red velvet sponge with smooth cream cheese swirl and rainbow confetti toppings. Perfect for gifting and sweet snacking.',
        'is_eggless': True,
        'weight': 'Box of 4 Pcs',
        'weight_options': [
            {'label': 'Box of 4 Pcs', 'weight': 'Box of 4', 'price': 249, 'mrp': 320, 'servings': '4 people'},
            {'label': 'Box of 6 Pcs', 'weight': 'Box of 6', 'price': 349, 'mrp': 450, 'servings': '6 people'},
        ],
        'flavor': 'Red Velvet & Cream Cheese',
        'ingredients': 'Cocoa, Buttermilk, Cream Cheese, Sugar, Sprinkles.',
        'occasion': ['Snacking', 'Gifting', 'Birthday'],
        'is_available': True,
    },

    # 6. Handcrafted Romantic Anniversary Calendar Cake
    {
        'id': 'prod_6',
        'name': 'Handcrafted Romantic Anniversary Calendar & Roses Cake',
        'slug': 'handcrafted-romantic-anniversary-calendar-cake',
        'category_slug': 'theme-cakes',
        'category_name': '3D & Designer Theme Cakes',
        'subcategory': 'Anniversary Cakes',
        'price': 899,
        'mrp': 1199,
        'discount': '25% OFF',
        'rating': 5.0,
        'reviews_count': 88,
        'image': 'images/products/anniversary_calendar_cake.png',
        'gallery': [
            'images/products/anniversary_calendar_cake.png',
            'images/products/pink_bow_2tier_cake.png',
        ],
        'delivery_time': '25 MINS',
        'tag': 'Anniversary Hit',
        'badge_color': 'rose',
        'description': 'Personalized milestone date calendar marked with a love heart, edible 3D lovers fist-bump emblem, fresh romantic red roses, and customized anniversary piping.',
        'is_eggless': True,
        'weight': '1 kg (2.2 lbs)',
        'weight_options': [
            {'label': '1.0 KG (2.2 lbs)', 'weight': '1000g', 'price': 899, 'mrp': 1199, 'servings': '8-12 people'},
            {'label': '1.5 KG (3.3 lbs)', 'weight': '1500g', 'price': 1349, 'mrp': 1749, 'servings': '14-18 people'},
            {'label': '2.0 KG (4.4 lbs)', 'weight': '2000g', 'price': 1799, 'mrp': 2299, 'servings': '20-25 people'},
        ],
        'flavor': 'Vanilla Buttercream & Red Velvet Infusion',
        'ingredients': 'Fondant Calendar Plaque, Red Velvet & Vanilla Cake, Fresh Red Roses, Fondant Hearts.',
        'occasion': ['Anniversary', 'Valentine'],
        'is_available': True,
    },

    # 7. 2-Tier Royal Pink Bow & Golden Pearl Cake
    {
        'id': 'prod_7',
        'name': '2-Tier Royal Pink Bow & Golden Pearl Cake',
        'slug': '2tier-royal-pink-bow-golden-pearl-cake',
        'category_slug': 'theme-cakes',
        'category_name': '3D & Designer Theme Cakes',
        'subcategory': '2-Tier Cakes',
        'price': 1499,
        'mrp': 1899,
        'discount': '21% OFF',
        'rating': 4.9,
        'reviews_count': 72,
        'image': 'images/products/pink_bow_2tier_cake.png',
        'gallery': [
            'images/products/pink_bow_2tier_cake.png',
            'images/products/number1_birthday_cake.png',
        ],
        'delivery_time': '35 MINS',
        'tag': 'Grand 2-Tier',
        'badge_color': 'purple',
        'description': 'Grand double-tier celebration cake with intricate diamond quilted piping, edible metallic golden pearls, and handcrafted royal pastel pink fondant bows.',
        'is_eggless': True,
        'weight': '2 kg (4.4 lbs)',
        'weight_options': [
            {'label': '2.0 KG', 'weight': '2000g', 'price': 1499, 'mrp': 1899, 'servings': '20-25 people'},
            {'label': '3.0 KG', 'weight': '3000g', 'price': 2199, 'mrp': 2799, 'servings': '30-35 people'},
        ],
        'flavor': 'White Chocolate Truffle & Strawberry Swirl',
        'ingredients': 'Edible Pearls, Fondant Bows, Diamond Buttercream, White Ganache.',
        'occasion': ['Wedding', 'Engagement', 'Grand Celebration'],
        'is_available': True,
    },

    # 8. 3D Spider-Man Marvel Theme Birthday Cake
    {
        'id': 'prod_8',
        'name': '3D Spider-Man Marvel Theme Birthday Cake',
        'slug': '3d-spiderman-marvel-theme-cake',
        'category_slug': 'theme-cakes',
        'category_name': '3D & Designer Theme Cakes',
        'subcategory': 'Kids & Marvel Cakes',
        'price': 999,
        'mrp': 1299,
        'discount': '23% OFF',
        'rating': 4.9,
        'reviews_count': 114,
        'image': 'images/products/spiderman_theme_cake.png',
        'gallery': [
            'images/products/spiderman_theme_cake.png',
            'images/products/winnie_pooh_cake.png',
        ],
        'delivery_time': '25 MINS',
        'tag': 'Kids Marvel',
        'badge_color': 'red',
        'description': 'Super hero 3D sculpted Spider-Man emerging from sky-blue iced cake with web piping, textured costume details, and customized birthday message board.',
        'is_eggless': True,
        'weight': '1.2 kg (2.6 lbs)',
        'weight_options': [
            {'label': '1.2 KG', 'weight': '1200g', 'price': 999, 'mrp': 1299, 'servings': '10-14 kids'},
            {'label': '2.0 KG', 'weight': '2000g', 'price': 1599, 'mrp': 1999, 'servings': '20-25 kids'},
        ],
        'flavor': 'Chocolate Crunch & Vanilla Blue',
        'ingredients': '3D Fondant Spider-Man, Blue Vanilla Buttercream, Dark Chocolate Layers.',
        'occasion': ['Kids Birthday', 'Marvel Theme'],
        'is_available': True,
    },

    # 9. Number 1 Pink Bow 1st Birthday Theme Cake
    {
        'id': 'prod_9',
        'name': 'Number 1 Pink Bow 1st Birthday Theme Cake',
        'slug': 'number-1-pink-bow-1st-birthday-cake',
        'category_slug': 'theme-cakes',
        'category_name': '3D & Designer Theme Cakes',
        'subcategory': 'Kids & Marvel Cakes',
        'price': 1199,
        'mrp': 1499,
        'discount': '20% OFF',
        'rating': 4.8,
        'reviews_count': 64,
        'image': 'images/products/number1_birthday_cake.png',
        'gallery': [
            'images/products/number1_birthday_cake.png',
            'images/products/pink_bow_2tier_cake.png',
        ],
        'delivery_time': '30 MINS',
        'tag': '1st Birthday',
        'badge_color': 'pink',
        'description': 'Custom milestone number 1 carved cake with delicate pastel pink piping, birthday bow, star sparklers, and celebratory baby name plaque.',
        'is_eggless': True,
        'weight': '1.5 kg (3.3 lbs)',
        'weight_options': [
            {'label': '1.5 KG', 'weight': '1500g', 'price': 1199, 'mrp': 1499, 'servings': '14-18 people'},
            {'label': '2.5 KG', 'weight': '2500g', 'price': 1899, 'mrp': 2399, 'servings': '25-30 people'},
        ],
        'flavor': 'Strawberry Milk Cream & Vanilla Sponge',
        'ingredients': 'Pastel Buttercream, Fondant Number Ribbon, Stars, Sponge.',
        'occasion': ['1st Birthday', 'Baby Shower'],
        'is_available': True,
    },

    # 10. Winnie The Pooh 2-Tier Garden Theme Cake
    {
        'id': 'prod_10',
        'name': 'Winnie The Pooh 2-Tier Garden Theme Cake',
        'slug': 'winnie-the-pooh-2tier-garden-cake',
        'category_slug': 'theme-cakes',
        'category_name': '3D & Designer Theme Cakes',
        'subcategory': 'Kids & Marvel Cakes',
        'price': 1599,
        'mrp': 1999,
        'discount': '20% OFF',
        'rating': 5.0,
        'reviews_count': 53,
        'image': 'images/products/winnie_pooh_cake.png',
        'gallery': [
            'images/products/winnie_pooh_cake.png',
            'images/products/spiderman_theme_cake.png',
        ],
        'delivery_time': '40 MINS',
        'tag': 'Kids Theme',
        'badge_color': 'amber',
        'description': 'Charming garden theme with Pooh Bear figurine, honey pot, wooden fence details, and celebratory cloud balloons.',
        'is_eggless': True,
        'weight': '2 kg (4.4 lbs)',
        'weight_options': [
            {'label': '2.0 KG', 'weight': '2000g', 'price': 1599, 'mrp': 1999, 'servings': '20-25 kids'},
            {'label': '3.0 KG', 'weight': '3000g', 'price': 2299, 'mrp': 2899, 'servings': '30-35 kids'},
        ],
        'flavor': 'Honey Butterscotch & Vanilla Garden',
        'ingredients': 'Fondant Pooh & Honey Pot, Green Grass Piping, Butterscotch Layers.',
        'occasion': ['Kids Birthday', 'Theme Party'],
        'is_available': True,
    },

    # 11. Celebration Combo: Oreo Cake + Red Velvet Cupcakes Pack
    {
        'id': 'combo_1',
        'name': 'Grand Celebration Party Hamper (Oreo Cake + 4 Cupcakes)',
        'slug': 'grand-celebration-party-hamper',
        'category_slug': 'celebration-combos',
        'category_name': 'Celebration Combos',
        'subcategory': 'Birthday Combos',
        'price': 699,
        'mrp': 899,
        'discount': '22% OFF',
        'rating': 4.9,
        'reviews_count': 48,
        'image': 'images/products/oreo_drip_cake.png',
        'gallery': [
            'images/products/oreo_drip_cake.png',
            'images/products/redvelvet_cupcakes.png',
        ],
        'delivery_time': '15 MINS',
        'tag': 'Value Combo',
        'badge_color': 'purple',
        'description': 'Value celebration pack containing 1x Signature Oreo Truffle Cake (500g) + 1x Box of 4 Festive Red Velvet Cupcakes + Free Birthday Candles & Knife.',
        'is_eggless': True,
        'weight': 'Cake (500g) + 4 Cupcakes',
        'weight_options': [
            {'label': 'Cake 0.5kg + 4 Cupcakes', 'weight': 'Combo Standard', 'price': 699, 'mrp': 899, 'servings': '6-8 people'},
            {'label': 'Cake 1.0kg + 6 Cupcakes', 'weight': 'Combo Mega', 'price': 1149, 'mrp': 1499, 'servings': '10-14 people'},
        ],
        'flavor': 'Oreo Truffle & Red Velvet',
        'ingredients': 'Belgian Cocoa, Cream Cheese, Condensed Milk, Sprinkles.',
        'occasion': ['Birthday', 'Anniversary', 'Family Party'],
        'is_available': True,
    },
]

# Saved Addresses
SAVED_ADDRESSES = [
    {
        'id': 'addr_1',
        'type': 'Home',
        'icon': 'fa-house',
        'name': 'Ritik Raj',
        'phone': '+91 90650 12177',
        'line': 'House No. 42, Near Pali Bridge / Station Road',
        'city': 'Dehri-on-Sone',
        'pincode': '821307',
        'is_default': True,
        'tag': 'Primary Address (10 Min Delivery)'
    },
    {
        'id': 'addr_2',
        'type': 'Office',
        'icon': 'fa-building',
        'name': 'Ritik Raj (Workspace)',
        'phone': '+91 90650 12177',
        'line': 'GT Road Commercial Complex, Near Post Office Chowk',
        'city': 'Sasaram',
        'pincode': '821115',
        'is_default': False,
        'tag': 'Express Zone (20 Min Delivery)'
    },
    {
        'id': 'addr_3',
        'type': 'Family',
        'icon': 'fa-location-dot',
        'name': 'Amit Kumar',
        'phone': '+91 90650 12177',
        'line': 'MG Road, Near Ramesh Chowk',
        'city': 'Aurangabad',
        'pincode': '824101',
        'is_default': False,
        'tag': 'Express Zone (25 Min Delivery)'
    },
]

# Demo Past Orders
DEMO_ORDERS = [
    {
        'id': 'WC1024',
        'status': 'preparing',
        'status_label': 'In The Oven (Live Preparation)',
        'status_color': 'amber',
        'date': 'Today, 8:40 PM',
        'eta': '10 - 15 Mins',
        'city': 'Dehri-on-Sone',
        'address': 'House No. 42, Near Pali Bridge, Dehri-on-Sone',
        'payment_method': 'UPI (GPay / PhonePe)',
        'total': 499,
        'items': [
            {
                'id': 'prod_1',
                'name': 'Signature Oreo Chocolate Ganache Cake (500g)',
                'price': 499,
                'qty': 1,
                'image': 'images/products/oreo_drip_cake.png',
                'custom_message': 'Happy Birthday Ritik! 🎉'
            }
        ]
    },
    {
        'id': 'WC1021',
        'status': 'delivered',
        'status_label': 'Delivered Successfully',
        'status_color': 'green',
        'date': 'Yesterday, 6:15 PM',
        'eta': 'Delivered in 12 Mins',
        'city': 'Dehri-on-Sone',
        'address': 'Station Road Market, Dehri-on-Sone',
        'payment_method': 'Cash on Delivery',
        'total': 648,
        'items': [
            {
                'id': 'prod_2',
                'name': 'Fresh Pineapple Glaze Swirl Cake (500g)',
                'price': 399,
                'qty': 1,
                'image': 'images/products/pineapple_swirl_cake.png'
            },
            {
                'id': 'prod_5',
                'name': 'Festive Red Velvet & Cream Cupcakes (Box of 4)',
                'price': 249,
                'qty': 1,
                'image': 'images/products/redvelvet_cupcakes.png'
            }
        ]
    },
    {
        'id': 'WC1018',
        'status': 'delivered',
        'status_label': 'Delivered Successfully',
        'status_color': 'green',
        'date': '20 Aug 2026, 7:30 PM',
        'eta': 'Delivered in 22 Mins',
        'city': 'Sasaram',
        'address': 'Post Office Chowk, GT Road, Sasaram',
        'payment_method': 'UPI',
        'total': 899,
        'items': [
            {
                'id': 'prod_6',
                'name': 'Handcrafted Romantic Anniversary Calendar Cake (1kg)',
                'price': 899,
                'qty': 1,
                'image': 'images/products/anniversary_calendar_cake.png'
            }
        ]
    },
]

def get_product(identifier):
    for p in PRODUCTS:
        if p['id'] == identifier or p['slug'] == identifier:
            return p
    return None

# ==============================================================================
# VIEWS
# ==============================================================================

def home_view(request):
    fresh_cakes = [p for p in PRODUCTS if p['category_slug'] == 'cakes']
    theme_cakes = [p for p in PRODUCTS if p['category_slug'] == 'theme-cakes']
    bakery_items = [p for p in PRODUCTS if p['category_slug'] == 'cupcakes-bakery']
    combos = [p for p in PRODUCTS if p['category_slug'] == 'celebration-combos']

    delivery_journey = [
        {'step': '01', 'title': 'Live Branch Kitchen', 'desc': 'Freshly baked upon your order at Dehri-on-Sone station hub.', 'icon': 'fa-kitchen-set', 'badge': '0 - 5 Mins'},
        {'step': '02', 'title': 'Tamper-Proof Box', 'desc': 'Inspected & sealed with 100% Eggless Quality Assurance badge.', 'icon': 'fa-box-open', 'badge': '5 - 7 Mins'},
        {'step': '03', 'title': 'Express Rider Dispatch', 'desc': 'Dedicated delivery executive takes optimal highway & local routes.', 'icon': 'fa-motorcycle', 'badge': '7 - 12 Mins'},
        {'step': '04', 'title': 'Instant Celebration', 'desc': 'Delivered in 10-20 mins in Sasaram, Dehri & Aurangabad with party candles.', 'icon': 'fa-gift', 'badge': '10 - 20 Mins'},
    ]

    testimonials = [
        {'name': 'Dr. Ankit Verma', 'location': 'Dehri-on-Sone (Near Pali Bridge)', 'rating': 5, 'comment': 'Ordered the Oreo Chocolate Cake for my son’s birthday at 8:30 PM, arrived by 8:44 PM! Ultra fresh and delicious. Blinkit-like speed right here in Dehri!', 'cake': 'Oreo Drip Cake'},
        {'name': 'Priya Singh', 'location': 'Sasaram (GT Road)', 'rating': 5, 'comment': 'The customized 4th Anniversary Calendar cake was handcrafted so cleanly! 100% Eggless and tasted like 5-star bakery. Winni Dehri team did fantastic job.', 'cake': 'Custom Anniversary Cake'},
        {'name': 'Vikram Choudhary', 'location': 'Aurangabad (Overbridge Road)', 'rating': 5, 'comment': 'Super fast delivery to Aurangabad! The Spiderman cake made our nephew so happy. Packaging was pristine without a single cream smudge.', 'cake': 'Spider-Man 3D Theme Cake'},
    ]

    context = {
        'branch': BRANCH_INFO,
        'categories': CATEGORIES,
        'fresh_cakes': fresh_cakes,
        'theme_cakes': theme_cakes,
        'bakery_items': bakery_items,
        'combos': combos,
        'delivery_journey': delivery_journey,
        'testimonials': testimonials,
    }
    return render(request, 'store/home.html', context)


def product_list_view(request, category_slug=None):
    active_category = None
    if category_slug:
        for cat in CATEGORIES:
            if cat['slug'] == category_slug:
                active_category = cat
                break
        if not active_category:
            raise Http404("Category not found")

    if active_category:
        filtered_products = [p for p in PRODUCTS if p['category_slug'] == active_category['slug']]
    else:
        filtered_products = list(PRODUCTS)

    subcategory = request.GET.get('subcat')
    if subcategory and subcategory != 'All' and not subcategory.startswith('All '):
        filtered_products = [p for p in filtered_products if p.get('subcategory') == subcategory]

    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    if min_price and min_price.isdigit():
        filtered_products = [p for p in filtered_products if p['price'] >= int(min_price)]
    if max_price and max_price.isdigit():
        filtered_products = [p for p in filtered_products if p['price'] <= int(max_price)]

    sort_by = request.GET.get('sort', 'popular')
    if sort_by == 'price_asc':
        filtered_products.sort(key=lambda x: x['price'])
    elif sort_by == 'price_desc':
        filtered_products.sort(key=lambda x: x['price'], reverse=True)
    elif sort_by == 'rating':
        filtered_products.sort(key=lambda x: x['rating'], reverse=True)
    elif sort_by == 'reviews':
        filtered_products.sort(key=lambda x: x.get('reviews_count', 0), reverse=True)

    context = {
        'branch': BRANCH_INFO,
        'categories': CATEGORIES,
        'active_category': active_category,
        'products': filtered_products,
        'total_count': len(filtered_products),
        'current_subcat': subcategory or 'All',
        'current_sort': sort_by,
    }
    return render(request, 'store/product_list.html', context)


def product_detail_view(request, product_id):
    product = get_product(product_id)
    if not product:
        raise Http404("Product not found")

    similar_products = [p for p in PRODUCTS if p['id'] != product['id']][:4]

    context = {
        'branch': BRANCH_INFO,
        'categories': CATEGORIES,
        'product': product,
        'similar_products': similar_products,
    }
    return render(request, 'store/product_detail.html', context)


def search_view(request):
    query = request.GET.get('q', '').strip().lower()
    if query:
        results = [
            p for p in PRODUCTS 
            if query in p['name'].lower() 
            or query in p['description'].lower() 
            or query in p.get('subcategory', '').lower()
            or query in p.get('flavor', '').lower()
            or query in p['category_name'].lower()
        ]
    else:
        results = []

    related_tags = [
        'Oreo Chocolate Cake',
        'Pineapple Swirl',
        'Anniversary Cake',
        '3D Spider-Man',
        '2-Tier Pink Bow',
        'Number 1 Birthday',
        'Red Velvet Cupcakes'
    ]

    popular_products = [p for p in PRODUCTS if p.get('tag') in ['Bestseller', 'Trending', 'Chef Special', 'Pack of 4', 'Grand 2-Tier']][:6]

    context = {
        'branch': BRANCH_INFO,
        'categories': CATEGORIES,
        'query': request.GET.get('q', ''),
        'results': results,
        'total_count': len(results),
        'related_tags': related_tags,
        'popular_products': popular_products,
    }
    return render(request, 'store/search_results.html', context)


def cart_view(request):
    upsell_addons = [p for p in PRODUCTS if p['id'] in ['prod_5', 'prod_2', 'prod_4']]
    context = {
        'branch': BRANCH_INFO,
        'categories': CATEGORIES,
        'upsell_addons': upsell_addons,
    }
    return render(request, 'store/cart.html', context)


def checkout_view(request):
    context = {
        'branch': BRANCH_INFO,
        'categories': CATEGORIES,
        'saved_addresses': SAVED_ADDRESSES,
    }
    return render(request, 'store/checkout.html', context)


def order_confirmed_view(request):
    order_id = request.GET.get('order_id', 'WC1024')
    matched_order = next((o for o in DEMO_ORDERS if o['id'] == order_id), DEMO_ORDERS[0])
    context = {
        'branch': BRANCH_INFO,
        'categories': CATEGORIES,
        'order': matched_order,
    }
    return render(request, 'store/order_confirmed.html', context)


def track_order_view(request, order_id='WC1024'):
    matched_order = next((o for o in DEMO_ORDERS if o['id'] == order_id), DEMO_ORDERS[0])
    context = {
        'branch': BRANCH_INFO,
        'categories': CATEGORIES,
        'order': matched_order,
        'all_orders': DEMO_ORDERS,
    }
    return render(request, 'store/track_order.html', context)


def orders_history_view(request):
    context = {
        'branch': BRANCH_INFO,
        'categories': CATEGORIES,
        'orders': DEMO_ORDERS,
    }
    return render(request, 'store/orders_history.html', context)


def account_view(request):
    context = {
        'branch': BRANCH_INFO,
        'categories': CATEGORIES,
        'saved_addresses': SAVED_ADDRESSES,
        'recent_orders': DEMO_ORDERS[:2],
    }
    return render(request, 'store/account.html', context)


def support_view(request):
    context = {
        'branch': BRANCH_INFO,
        'categories': CATEGORIES,
    }
    return render(request, 'store/support.html', context)
