#!/usr/bin/env python3
"""Generate Area Calculator icon (.ico + .png) using PIL — no external SVG renderer needed."""

from PIL import Image, ImageDraw
import math, os, struct

def draw_icon(size):
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cx, cy, r = size / 2, size / 2, size / 2

    # --- Background circle with radial gradient (approximated) ---
    for i in range(int(r), 0, -1):
        t = 1 - i / r
        red   = int(0x50 + (0xc0 - 0x50) * (1 - t))   # 0x50→0xc0
        green = int(0x10 * (1 - t * 0.5))
        blue  = int(0xc0 - (0xc0 - 0xf0) * t)          # 0xc0→0xf0 approx purple
        d.ellipse([cx - i, cy - i, cx + i, cy + i], fill=(red, green, blue, 255))

    # --- Hexagon vertices (flat-top at top, same as SVG) ---
    # Angles: 90, 30, 330, 270, 210, 150 degrees (starting from top)
    hex_r = r * 0.76
    angles_deg = [90, 30, 330, 270, 210, 150]
    verts = []
    for a in angles_deg:
        rad = math.radians(a)
        verts.append((cx + hex_r * math.cos(rad), cy - hex_r * math.sin(rad)))

    # --- Line width scaled ---
    lw = max(2, int(size * 0.045))

    # Draw 6 spokes first (center to each vertex)
    spoke_color = (255, 170, 255, 230)
    for vx, vy in verts:
        d.line([cx, cy, vx, vy], fill=spoke_color, width=lw)

    # Draw hexagon outline
    hex_pts = verts + [verts[0]]
    for i in range(len(verts)):
        d.line([verts[i], verts[(i+1) % len(verts)]], fill=spoke_color, width=lw)

    # Draw corner dots
    dot_r = lw * 1.0
    for vx, vy in verts:
        d.ellipse([vx - dot_r, vy - dot_r, vx + dot_r, vy + dot_r], fill=(255, 170, 255, 255))

    # Center dot
    d.ellipse([cx - dot_r, cy - dot_r, cx + dot_r, cy + dot_r], fill=(255, 170, 255, 255))

    # Subtle shimmer on top-right triangle (v[0] top, v[1] top-right, center)
    shimmer = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shimmer)
    sd.polygon([verts[0], verts[1], (cx, cy)], fill=(255, 255, 255, 22))
    img = Image.alpha_composite(img, shimmer)

    return img

def save_ico(images_by_size, path):
    """Save multiple sizes as .ico file."""
    sizes = sorted(images_by_size.keys(), reverse=True)
    ico_images = []
    for s in sizes:
        img = images_by_size[s].convert('RGBA')
        ico_images.append((s, img))

    import io
    # ICO header
    header = struct.pack('<HHH', 0, 1, len(ico_images))
    offset = 6 + 16 * len(ico_images)
    entries = b''
    image_data = b''

    for s, img in ico_images:
        buf = io.BytesIO()
        img.save(buf, format='PNG')
        data = buf.getvalue()
        w = s if s < 256 else 0
        h = s if s < 256 else 0
        entry = struct.pack('<BBBBHHII', w, h, 0, 0, 1, 32, len(data), offset)
        entries += entry
        image_data += data
        offset += len(data)

    with open(path, 'wb') as f:
        f.write(header + entries + image_data)

# Generate icons
os.makedirs('build', exist_ok=True)

sizes = [16, 32, 48, 64, 128, 256]
images = {}
for s in sizes:
    images[s] = draw_icon(s)

# Save PNG (512px for electron-builder)
png512 = draw_icon(512)
png512.save('build/icon.png', 'PNG')
print("Saved build/icon.png (512x512)")

# Save ICO with multiple sizes
save_ico(images, 'build/icon.ico')
print("Saved build/icon.ico (16/32/48/64/128/256)")
