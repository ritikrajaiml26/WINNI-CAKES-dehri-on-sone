import os
from PIL import Image

def process_assets():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(base_dir)
    static_images = os.path.join(project_root, 'static', 'images')
    
    os.makedirs(os.path.join(static_images, 'logo'), exist_ok=True)
    os.makedirs(os.path.join(static_images, 'products'), exist_ok=True)
    os.makedirs(os.path.join(static_images, 'store'), exist_ok=True)
    os.makedirs(os.path.join(static_images, 'banners'), exist_ok=True)

    # 1. Official Logo from Screenshot 2026-08-24 191303.png panel 1
    img_191303 = Image.open(os.path.join(project_root, 'Screenshot 2026-08-24 191303.png'))
    w, h = img_191303.size
    
    # Logo crop
    logo_crop = img_191303.crop((0, 0, int(w * 0.33), h))
    logo_crop.save(os.path.join(static_images, 'logo', 'winni_foliage_logo.png'))
    
    # Winnie Pooh Cake crop
    pooh_crop = img_191303.crop((int(w * 0.33), 0, int(w * 0.66), h))
    pooh_crop.save(os.path.join(static_images, 'products', 'winnie_pooh_cake.png'))
    
    # Cupcakes crop
    cupcakes_crop = img_191303.crop((int(w * 0.66), 0, w, h))
    cupcakes_crop.save(os.path.join(static_images, 'products', 'redvelvet_cupcakes.png'))
    
    # 2. Storefront billboard
    img_184613 = Image.open(os.path.join(project_root, 'Screenshot 2026-08-24 184613.png'))
    img_184613.save(os.path.join(static_images, 'banners', 'store_billboard.png'))
    
    # 3. Storefront facade
    img_184430 = Image.open(os.path.join(project_root, 'Screenshot 2026-08-24 184430.png'))
    img_184430.save(os.path.join(static_images, 'store', 'storefront_facade.png'))
    
    # 4. Cafe Interior 1 & 2
    img_184106 = Image.open(os.path.join(project_root, 'Screenshot 2026-08-24 184106.png'))
    img_184106.save(os.path.join(static_images, 'store', 'cafe_interior_1.png'))
    
    img_184114 = Image.open(os.path.join(project_root, 'Screenshot 2026-08-24 184114.png'))
    img_184114.save(os.path.join(static_images, 'store', 'cafe_interior_2.png'))
    
    # 5. Oreo Drip Cake in hand with logo backdrop
    img_184041 = Image.open(os.path.join(project_root, 'Screenshot 2026-08-24 184041.png'))
    img_184041.save(os.path.join(static_images, 'products', 'oreo_drip_cake_hero.png'))
    # Also crop just the cake portion
    cake_w, cake_h = img_184041.size
    oreo_cake_only = img_184041.crop((10, int(cake_h * 0.42), cake_w - 10, cake_h - 10))
    oreo_cake_only.save(os.path.join(static_images, 'products', 'oreo_drip_cake.png'))

    # 6. Designer Cakes (Screenshot 2026-08-24 191240.png)
    img_191240 = Image.open(os.path.join(project_root, 'Screenshot 2026-08-24 191240.png'))
    dw, dh = img_191240.size
    
    pink_bow_cake = img_191240.crop((0, 0, int(dw * 0.34), dh))
    pink_bow_cake.save(os.path.join(static_images, 'products', 'pink_bow_2tier_cake.png'))
    
    spiderman_cake = img_191240.crop((int(dw * 0.34), 0, int(dw * 0.67), dh))
    spiderman_cake.save(os.path.join(static_images, 'products', 'spiderman_theme_cake.png'))
    
    no1_birthday_cake = img_191240.crop((int(dw * 0.67), 0, dw, dh))
    no1_birthday_cake.save(os.path.join(static_images, 'products', 'number1_birthday_cake.png'))

    # 7. 4-Grid Cakes (Screenshot 2026-08-24 191226.png)
    img_191226 = Image.open(os.path.join(project_root, 'Screenshot 2026-08-24 191226.png'))
    gw, gh = img_191226.size
    mid_x = int(gw / 2)
    mid_y = int(gh / 2)
    
    pineapple_cake = img_191226.crop((0, 0, mid_x, mid_y))
    pineapple_cake.save(os.path.join(static_images, 'products', 'pineapple_swirl_cake.png'))
    
    blueberry_cake = img_191226.crop((mid_x, 0, gw, mid_y))
    blueberry_cake.save(os.path.join(static_images, 'products', 'blueberry_choco_curl_cake.png'))
    
    dark_oreo_cake = img_191226.crop((0, mid_y, mid_x, gh))
    dark_oreo_cake.save(os.path.join(static_images, 'products', 'dark_oreo_confetti_cake.png'))
    
    anniversary_cake = img_191226.crop((mid_x, mid_y, gw, gh))
    anniversary_cake.save(os.path.join(static_images, 'products', 'anniversary_calendar_cake.png'))
    
    print("Successfully processed all project assets into static/images/!")

if __name__ == '__main__':
    process_assets()
