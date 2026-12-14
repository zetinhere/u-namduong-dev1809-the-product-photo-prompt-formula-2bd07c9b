import os

ENTRY = (
    'FORMULA (swap brackets only): "Studio product photo of [colour+material+product], '
    'centred, fills 75% of frame, on [BACKGROUND: seamless pure-white sweep], '
    '[ANGLE: 45° three-quarter, eye-level], [LENS: 85mm, f/8, deep focus], '
    '[LIGHTING: diffused softbox upper-left, white bounce right, soft shadow beneath], '
    '[STYLE: e-commerce hero shot, true colour, crisp label/texture, '
    'square crop, no hands, props, text or reflections]."\n'
    'EXAMPLE: "Studio product photo of a matte sage ceramic mug, centred, fills 75% '
    'of frame, on seamless pure-white sweep, 45° three-quarter eye-level, 85mm f/8 '
    'deep focus, diffused softbox upper-left, white bounce right, soft shadow beneath, '
    'e-commerce hero shot, true colour, crisp glazed texture, square crop, no hands, '
    'props, text or reflections."'
)


def main():
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
