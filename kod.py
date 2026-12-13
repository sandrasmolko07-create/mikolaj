import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# --- KONFIGURACJA KOLORÓW (Paleta estetyczna) ---
COLOR_RED = '#D32F2F'       # Świąteczna czerwień
COLOR_WHITE = '#F5F5F5'     # Ciepła biel (broda, pompon, futerko)
COLOR_DARK_WHITE = '#E0E0E0'# Cień na białych elementach
COLOR_SKIN = '#FFCC80'      # Kolor skóry (twarz)
COLOR_BELT = '#212121'      # Czarny pas
COLOR_GOLD = '#FFD700'      # Złota klamra
COLOR_SACK = '#8D6E63'      # Brązowy worek
COLOR_BACKGROUND = '#0A192F'# Głębokie, nastrojowe granatowe tło

# Kolory prezentów
GIFT_COLORS = ['#4CAF50', '#FF9800', '#9C27B0', '#00BCD4']
RIBBON_COLORS = ['#FFEB3B', '#E91E63', '#FFFFFF', '#FF5722']

def setup_canvas():
    """Inicjalizuje estetyczne tło (nocne niebo z księżycem i śniegiem) i układ współrzędnych."""
    fig, ax = plt.subplots(figsize=(10, 10), dpi=100)
    
    # Wymuszenie granatowego tła zarówno dla osi, jak i dla całej figury
    fig.patch.set_facecolor(COLOR_BACKGROUND)
    ax.set_facecolor(COLOR_BACKGROUND)
    
    ax.set_xlim(-10, 10)
    ax.set_ylim(-2, 18)
    ax.set_aspect('equal')
    ax.axis('off')  # Ukrywamy osie układu

    # 1. DODANIE WIELKIEGO ŚWIECĄCEGO KSIĘŻYCA
    # Poświata księżyca (półprzezroczyste, większe koła)
    for glow_radius, alpha_val in zip([3.5, 2.8, 2.2], [0.05, 0.1, 0.15]):
        glow = patches.Circle((-6, 13), glow_radius, facecolor='#FFF59D', alpha=alpha_val, zorder=0)
        ax.add_patch(glow)
    # Główna tarcza księżyca
    moon = patches.Circle((-6, 13), 1.6, facecolor='#FFFDE7', edgecolor='#FFF59D', lw=1, zorder=1)
    ax.add_patch(moon)

    # 2. DODANIE PROMIENNYCH GWIAZD W TLE
    np.random.seed(42)
    star_x = np.random.uniform(-10, 10, 45)
    star_y = np.random.uniform(-2, 18, 45)
    ax.scatter(star_x, star_y, color='#FFFDE7', s=np.random.uniform(8, 28, 45), alpha=0.8, marker='*', zorder=1)

    # 3. PĘTLA DODAJĄCA PŁATKI ŚNIEGU (Różne rozmiary i przezroczystości)
    snow_x = np.random.uniform(-10, 10, 60)
    snow_y = np.random.uniform(-2, 18, 60)
    for sx, sy in zip(snow_x, snow_y):
        # Pomijamy rysowanie śniegu bezpośrednio na twarzy Mikołaja dla czytelności
        if not (-2.5 < sx < 2.5 and 5 < sy < 12):
            size = np.random.uniform(10, 45)
            alpha = np.random.uniform(0.4, 0.9)
            ax.scatter(sx, sy, color='white', s=size, alpha=alpha, marker='o', edgecolors='none', zorder=1.5)

    return fig, ax

def draw_present(ax, x, y, width, height, color_idx):
    """Rysuje prezent z ozdobną wstążką."""
    gift_color = GIFT_COLORS[color_idx % len(GIFT_COLORS)]
    ribbon_color = RIBBON_COLORS[color_idx % len(RIBBON_COLORS)]

    # Pudełko
    box = patches.Rectangle((x, y), width, height, facecolor=gift_color, edgecolor='#3E2723', lw=1.5, zorder=3)
    ax.add_patch(box)

    # Pionowa wstążka
    v_ribbon = patches.Rectangle((x + width/2 - 0.1, y), 0.2, height, facecolor=ribbon_color, zorder=4)
    ax.add_patch(v_ribbon)

    # Pozioma wstążka
    h_ribbon = patches.Rectangle((x, y + height/2 - 0.1), width, 0.2, facecolor=ribbon_color, zorder=4)
    ax.add_patch(h_ribbon)

    # Kokarda (dwie małe elipsy)
    bow_left = patches.Ellipse((x + width/2 - 0.15, y + height + 0.1), 0.4, 0.2, angle=30, facecolor=ribbon_color, edgecolor='#3E2723', lw=1, zorder=5)
    bow_right = patches.Ellipse((x + width/2 + 0.15, y + height + 0.1), 0.4, 0.2, angle=-30, facecolor=ribbon_color, edgecolor='#3E2723', lw=1, zorder=5)
    ax.add_patch(bow_left)
    ax.add_patch(bow_right)

def draw_santa(ax):
    """Rysuje całą postać Świętego Mikołaja składającą się z figur."""
    # 1. NOGI I BUTY
    # Buty (czarne elipsy/zaokrąglone prostokąty)
    boot_l = patches.Ellipse((-1.5, -0.2), 1.2, 0.7, facecolor='#1A1A1A', edgecolor='black', zorder=2)
    boot_r = patches.Ellipse((1.5, -0.2), 1.2, 0.7, facecolor='#1A1A1A', edgecolor='black', zorder=2)
    ax.add_patch(boot_l)
    ax.add_patch(boot_r)

    # Nogawki (czerwone prostokąty)
    leg_l = patches.Rectangle((-1.8, 0), 0.7, 1.2, facecolor=COLOR_RED, zorder=3)
    leg_r = patches.Rectangle((1.1, 0), 0.7, 1.2, facecolor=COLOR_RED, zorder=3)
    ax.add_patch(leg_l)
    ax.add_patch(leg_r)

    # 2. BRZUCH / TUŁÓW
    # Duża czerwona elipsa jako korpus
    body = patches.Ellipse((0, 4.5), 6.5, 7.5, facecolor=COLOR_RED, edgecolor='#900C3F', lw=1.5, zorder=2)
    ax.add_patch(body)

    # 3. CZARNY PAS I ZŁOTA KLAMRA
    # Pas (czarny prostokąt przecinający brzuch)
    belt = patches.Rectangle((-3.0, 3.2), 6.0, 0.9, facecolor=COLOR_BELT, zorder=3)
    ax.add_patch(belt)

    # Zewnętrzna złota klamra
    buckle_out = patches.Rectangle((-0.7, 3.0), 1.4, 1.3, facecolor=COLOR_GOLD, edgecolor='black', zorder=4)
    ax.add_patch(buckle_out)
    # Wewnętrzne wycięcie klamry (czarne, by zasłonić złoto)
    buckle_in = patches.Rectangle((-0.35, 3.35), 0.7, 0.6, facecolor=COLOR_BELT, zorder=5)
    ax.add_patch(buckle_in)

    # 4. RĘCE I RĘKAWICZKI
    # Poprawiona lewa ręka (symetryczne ułożenie, lekko uniesiona w geście powitania)
    arm_l = patches.Ellipse((-3.2, 6.2), 1.5, 3.0, angle=45, facecolor=COLOR_RED, zorder=3)
    glove_l = patches.Circle((-4.1, 7.3), 0.6, facecolor='#1A1A1A', zorder=4)
    ax.add_patch(arm_l)
    ax.add_patch(glove_l)

    # Prawe ramię (macha do nas) i rękawiczka
    arm_r = patches.Ellipse((3.2, 6.2), 1.5, 3.0, angle=-45, facecolor=COLOR_RED, zorder=3)
    glove_r = patches.Circle((4.1, 7.3), 0.6, facecolor='#1A1A1A', zorder=4)
    ax.add_patch(arm_r)
    ax.add_patch(glove_r)

    # Futerko przy rękawiczkach
    cuff_l = patches.Ellipse((-3.7, 6.8), 0.8, 0.4, angle=45, facecolor=COLOR_WHITE, zorder=5)
    cuff_r = patches.Ellipse((3.7, 6.8), 0.8, 0.4, angle=-45, facecolor=COLOR_WHITE, zorder=5)
    ax.add_patch(cuff_l)
    ax.add_patch(cuff_r)

    # Futerko pionowe na środku kurtki
    fur_trim = patches.Rectangle((-0.4, 4.1), 0.8, 3.8, facecolor=COLOR_WHITE, zorder=3)
    ax.add_patch(fur_trim)

    # 5. TWARZ I BRODA
    # Okrągła głowa / twarz
    face = patches.Circle((0, 8.5), 1.8, facecolor=COLOR_SKIN, edgecolor='#E6AF2E', zorder=3)
    ax.add_patch(face)

    # Policzki i uśmiech
    cheek_l = patches.Circle((-0.8, 8.2), 0.3, facecolor='#FF8A80', alpha=0.6, zorder=4)
    cheek_r = patches.Circle((0.8, 8.2), 0.3, facecolor='#FF8A80', alpha=0.6, zorder=4)
    ax.add_patch(cheek_l)
    ax.add_patch(cheek_r)

    # Oczy (czarne kropki i białe brwi)
    eye_l = patches.Circle((-0.6, 8.8), 0.15, facecolor='black', zorder=5)
    eye_r = patches.Circle((0.6, 8.8), 0.15, facecolor='black', zorder=5)
    ax.add_patch(eye_l)
    ax.add_patch(eye_r)

    # Brwi
    brow_l = patches.Ellipse((-0.6, 9.2), 0.5, 0.18, angle=10, facecolor=COLOR_WHITE, zorder=5)
    brow_r = patches.Ellipse((0.6, 9.2), 0.5, 0.18, angle=-10, facecolor=COLOR_WHITE, zorder=5)
    ax.add_patch(brow_l)
    ax.add_patch(brow_r)

    # Nos (duży, czerwony/różowy owal)
    nose = patches.Ellipse((0, 8.4), 0.6, 0.4, facecolor='#FF8A80', zorder=7)
    ax.add_patch(nose)

    # Uśmiech (półkole pod nosem)
    smile = patches.Arc((0, 8.1), 0.8, 0.5, theta1=180, theta2=360, color='black', lw=2, zorder=6)
    ax.add_patch(smile)

    # GĘSTA BIAŁA BRODA
    # Tworzymy puszystą brodę za pomocą zachodzących na siebie kół w pętli
    beard_positions = [
        (-1.5, 7.8), (-1.1, 7.1), (-0.6, 6.4), (0.0, 6.0),
        (0.6, 6.4), (1.1, 7.1), (1.5, 7.8),
        (-0.8, 7.6), (0.8, 7.6), (-0.4, 7.0), (0.4, 7.0), (0.0, 6.7)
    ]
    for i, (bx, by) in enumerate(beard_positions):
        # Efekt trójwymiarowości poprzez lekkie cieniowanie krawędzi dolnych warstw
        is_outer = by < 7.0
        color = COLOR_DARK_WHITE if is_outer else COLOR_WHITE
        beard_part = patches.Circle((bx, by), 0.8, facecolor=color, edgecolor='#E0E0E0', lw=0.5, zorder=4)
        ax.add_patch(beard_part)

    # WĄSY
    mustache_l = patches.Ellipse((-0.5, 8.1), 1.0, 0.45, angle=-15, facecolor=COLOR_WHITE, edgecolor='#D5D5D5', zorder=8)
    mustache_r = patches.Ellipse((0.5, 8.1), 1.0, 0.45, angle=15, facecolor=COLOR_WHITE, edgecolor='#D5D5D5', zorder=8)
    ax.add_patch(mustache_l)
    ax.add_patch(mustache_r)

    # 6. CZAPKA
    # Biały puszysty otok czapki
    hat_brim = patches.Ellipse((0, 9.7), 3.2, 0.6, facecolor=COLOR_WHITE, edgecolor='#D5D5D5', zorder=5)
    ax.add_patch(hat_brim)

    # Czerwony stożek czapki narysowany wielokątem (opadający w bok)
    hat_points = np.array([
        [-1.4, 9.7],
        [1.4, 9.7],
        [2.2, 11.2],
        [1.6, 11.8],
        [0.0, 11.2]
    ])
    hat_cone = patches.Polygon(hat_points, closed=True, facecolor=COLOR_RED, edgecolor='#900C3F', lw=1, zorder=4)
    ax.add_patch(hat_cone)

    # Pompon
    pompon = patches.Circle((2.3, 11.8), 0.45, facecolor=COLOR_WHITE, edgecolor='#D5D5D5', zorder=5)
    ax.add_patch(pompon)

def draw_present_sack(ax):
    """Rysuje duży worek z prezentami obok Mikołaja."""
    # Duża baza worka po prawej stronie
    sack_base = patches.Ellipse((4.5, 2.2), 3.5, 4.2, angle=-15, facecolor=COLOR_SACK, edgecolor='#4E342E', lw=2, zorder=2)
    ax.add_patch(sack_base)

    # Góra worka (ściągnięcie sznurkiem)
    sack_top = patches.Ellipse((3.7, 4.0), 1.8, 1.2, angle=20, facecolor=COLOR_SACK, edgecolor='#4E342E', lw=1.5, zorder=2)
    ax.add_patch(sack_top)

    # Złoty sznurek wiążący worek
    rope = patches.Ellipse((3.6, 3.6), 1.0, 0.3, angle=20, facecolor='none', edgecolor=COLOR_GOLD, lw=3, zorder=3)
    ax.add_patch(rope)

    # Kilka wystających z worka lub leżących obok prezentów (użycie pętli)
    presents_data = [
        # (x, y, width, height, color_idx)
        (2.8, 0.0, 1.3, 1.3, 0),
        (4.4, 0.0, 1.5, 1.0, 1),
        (3.3, 1.0, 1.0, 1.0, 2),
        (5.5, 0.5, 1.1, 1.1, 3)
    ]

    for idx, (x, y, w, h, col) in enumerate(presents_data):
        draw_present(ax, x, y, w, h, col)

# --- GŁÓWNY URUCHOMIENIE PROGRAMU ---
def main():
    fig, ax = setup_canvas()

    # Rysowanie poszczególnych elementów kompozycji
    draw_present_sack(ax)
    draw_santa(ax)

    # Pokazanie gotowego rysunku
    plt.show()

if __name__ == "__main__":
    main()
