import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches

st.set_page_config(page_title="Generator Świętego Mikołaja", page_icon="🎅")

st.title("🎅 Interaktywny Święty Mikołaj")
st.write("Dostosuj wygląd Mikołaja za pomocą panelu bocznego!")

# Panel boczny - opcje personalizacji
st.sidebar.header("Ustawienia Wyglądu")

# Kolor czapki i płaszcza
hat_color = st.sidebar.color_picker("Kolor czapki i płaszcza", "#c0392b")

# Kolor brody
beard_color = st.sidebar.color_picker("Kolor brody i pompona", "#ffffff")

# Dodatkowe opcje
show_snow = st.sidebar.checkbox("Pokaż śnieg", value=True)
sky_color = st.sidebar.selectbox("Kolor nieba", ["Nocny granat", "Ciemny fiolet", "Głęboka czerń"], index=0)

sky_colors_map = {
    "Nocny granat": "#1a2a6c",
    "Ciemny fiolet": "#2c003e",
    "Głęboka czerń": "#0f0f0f"
}
selected_sky = sky_colors_map[sky_color]

# Tworzenie rysunku matplotlib
fig, ax = plt.subplots(figsize=(8, 10))

# Tło
ax.set_facecolor(selected_sky)
fig.patch.set_facecolor(selected_sky)

# 1. Brzuch/Ciało
body = patches.Circle((0, -2), radius=3, color=hat_color, zorder=1)
ax.add_patch(body)

# Pas
belt = patches.Rectangle((-2.6, -2.3), 5.2, 0.6, color='black', zorder=2)
ax.add_patch(belt)

# Klamra pasa
buckle_outer = patches.Rectangle((-0.5, -2.4), 1.0, 0.8, color='#f1c40f', zorder=3)
buckle_inner = patches.Rectangle((-0.25, -2.25), 0.5, 0.5, color=selected_sky, zorder=4)
ax.add_patch(buckle_outer)
ax.add_patch(buckle_inner)

# Guziki
button1 = patches.Circle((0, -0.5), radius=0.15, color='black', zorder=2)
button2 = patches.Circle((0, -1.2), radius=0.15, color='black', zorder=2)
ax.add_patch(button1)
ax.add_patch(button2)

# 2. Buty
boot_left = patches.Ellipse((-1.2, -4.8), width=1.2, height=0.6, color='#2c3e50', zorder=1)
boot_right = patches.Ellipse((1.2, -4.8), width=1.2, height=0.6, color='#2c3e50', zorder=1)
ax.add_patch(boot_left)
ax.add_patch(boot_right)

# 3. Twarz
face = patches.Circle((0, 1.5), radius=1.2, color='#fedfcd', zorder=2)
ax.add_patch(face)

# Oczy
eye_left = patches.Circle((-0.4, 1.7), radius=0.1, color='black', zorder=5)
eye_right = patches.Circle((0.4, 1.7), radius=0.1, color='black', zorder=5)
ax.add_patch(eye_left)
ax.add_patch(eye_right)

# Nos
nose = patches.Circle((0, 1.4), radius=0.15, color='#e74c3c', zorder=5)
ax.add_patch(nose)

# Rumieńce
blush_left = patches.Circle((-0.7, 1.3), radius=0.18, color='#ff7675', alpha=0.6, zorder=4)
blush_right = patches.Circle((0.7, 1.3), radius=0.18, color='#ff7675', alpha=0.6, zorder=4)
ax.add_patch(blush_left)
ax.add_patch(blush_right)

# 4. Broda
beard_center = patches.Circle((0, 0.6), radius=1.1, color=beard_color, zorder=3)
beard_l = patches.Circle((-0.6, 0.8), radius=0.8, color=beard_color, zorder=3)
beard_r = patches.Circle((0.6, 0.8), radius=0.8, color=beard_color, zorder=3)
ax.add_patch(beard_center)
ax.add_patch(beard_l)
ax.add_patch(beard_r)

# Wąsy
moustache_l = patches.Ellipse((-0.3, 1.15), width=0.8, height=0.3, angle=-10, color='#f5f6fa', zorder=5)
moustache_r = patches.Ellipse((0.3, 1.15), width=0.8, height=0.3, angle=10, color='#f5f6fa', zorder=5)
ax.add_patch(moustache_l)
ax.add_patch(moustache_r)

# 5. Czapka
hat_trim = patches.Ellipse((0, 2.5), width=2.4, height=0.5, color=beard_color, zorder=4)
ax.add_patch(hat_trim)

# Trójkąt czapki
hat = patches.Polygon([[-1.1, 2.5], [1.1, 2.5], [0, 4.3]], color=hat_color, zorder=3)
ax.add_patch(hat)

# Pompon
pompon = patches.Circle((0, 4.4), radius=0.25, color=beard_color, zorder=4)
ax.add_patch(pompon)

# Ręce i rękawiczki
arm_left = patches.Ellipse((-2.5, -1.0), width=1.2, height=0.6, angle=30, color=hat_color, zorder=2)
arm_right = patches.Ellipse((2.5, -1.0), width=1.2, height=0.6, angle=-30, color=hat_color, zorder=2)
glove_left = patches.Circle((-2.9, -0.7), radius=0.3, color=beard_color, zorder=3)
glove_right = patches.Circle((2.9, -0.7), radius=0.3, color=beard_color, zorder=3)
ax.add_patch(arm_left)
ax.add_patch(arm_right)
ax.add_patch(glove_left)
ax.add_patch(glove_right)

# Opcjonalny śnieg
if show_snow:
    snowflakes = [
        (-3, 3, 0.08), (3, 2, 0.06), (-2.5, -3, 0.07),
        (2.8, -4, 0.05), (1, 4, 0.07), (-1, -1, 0.06),
        (4, -1, 0.08), (-4, 1, 0.05)
    ]
    for x, y, r in snowflakes:
        ax.add_patch(patches.Circle((x, y), radius=r, color='white', alpha=0.8))

# Konfiguracja osi
ax.set_xlim(-5, 5)
ax.set_ylim(-6, 6)
ax.set_aspect('equal')
plt.axis('off')

# Wyświetlenie wykresu w Streamlit
st.pyplot(fig)
