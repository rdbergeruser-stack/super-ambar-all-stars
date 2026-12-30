#!/usr/bin/env python3
"""
sync_movil.py
Builds the standalone offline Super_Ambar_Movil.html directly from index.html
and inlines css/style.css + js/audio.js + js/sprite_assets.js + js/sprites.js + js/levels.js + js/game.js.
"""

def sync_movil():
    print("Reading external files...")
    with open("index.html", "r", encoding="utf-8") as f:
        html = f.read()
    with open("css/style.css", "r", encoding="utf-8") as f:
        css_content = f.read()
    with open("js/audio.js", "r", encoding="utf-8") as f:
        audio_content = f.read()
    with open("js/sprite_assets.js", "r", encoding="utf-8") as f:
        sprite_assets_content = f.read()
    with open("js/sprites.js", "r", encoding="utf-8") as f:
        sprites_content = f.read()
    with open("js/levels.js", "r", encoding="utf-8") as f:
        levels_content = f.read()
    with open("js/game.js", "r", encoding="utf-8") as f:
        game_content = f.read()
    with open("js/modern_hd.js", "r", encoding="utf-8") as f:
        modern_hd_content = f.read()

    # Inline stylesheet
    css_link = '<link rel="stylesheet" href="css/style.css" />'
    if css_link not in html:
        raise RuntimeError("Could not find css/style.css link in index.html")
    html = html.replace(css_link, f"<style>\n{css_content}\n  </style>", 1)

    # Inline all JS files (including sprite_assets.js for 100% offline standalone mobile play)
    scripts_block = (
        '  <script src="js/audio.js"></script>\n'
        '  <script src="js/sprites.js"></script>\n'
        '  <script src="js/levels.js"></script>\n'
        '  <script src="js/game.js"></script>\n'
        '  <script src="js/modern_hd.js"></script>'
    )
    if scripts_block not in html:
        raise RuntimeError("Could not find expected script tags in index.html")

    inlined_scripts = (
        f"  <script>\n{audio_content}\n  </script>\n"
        f"  <script>\n{sprite_assets_content}\n  </script>\n"
        f"  <script>\n{sprites_content}\n  </script>\n"
        f"  <script>\n{levels_content}\n  </script>\n"
        f"  <script>\n{game_content}\n  </script>\n"
        f"  <script>\n{modern_hd_content}\n  </script>"
    )
    html = html.replace(scripts_block, inlined_scripts, 1)

    with open("Super_Ambar_Movil.html", "w", encoding="utf-8") as f:
        f.write(html)

    print(f"Super_Ambar_Movil.html generated successfully! (Size: {len(html)} bytes)")

if __name__ == "__main__":
    sync_movil()

