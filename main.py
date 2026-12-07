"""Entry program: writes the entry text to /output/entry.txt."""
TEXT = """LOCK-9:16— one character, one sound, one look, rerun tomorrow.

Character lock. Build a character sheet first: front, side and back views plus six expressions of Milo on one page. Every prompt then repeats this block word for word: "Milo, a small orange tabby cat with big green eyes and a blue knitted scarf, Pixar-style 3D, soft warm lighting". Fixed seed 42137 for every generation. The character sheet rides along as the reference image in every scene at reference weight 0.85, so Milo's face, fur pattern and scarf never drift.

Prompt template (fill the brackets, change nothing else): "[character block], [one action], [camera: slow dolly-in at eye level], [lighting: soft warm key light, gentle rain bokeh], 9:16, 1080x1920, 24fps, clean smooth motion. Negative: no extra limbs, no text, no watermark, no character change, no flicker."

Tool chain and exact settings. 1) Generate one keyframe per scene from the character sheet (guidance 7, 30 steps, seed 42137). 2) Animate each keyframe image-to-video for 5 seconds at 24fps, motion intensity 4/10, style strength 0.75, camera locked to a slow dolly-in. 3) Upscale all scenes with the same model and apply one shared warm LUT. 4) Sound: one recorded meow voice for Milo reused in every scene (same voice ID, no pitch change), rain foley loop at -18 dB running under the whole film, one gentle piano motif in C major at 72 bpm as a single 4-bar loop, music ducked -6 dB under each meow. 5) Edit: the last frame of each scene becomes the reference start frame of the next, joined with a 6-frame crossfade, rain and piano bed continuous across cuts so the ear never hears a seam.

Scene by scene. Scene 1: Milo walks alone through gentle rain, lantern unlit in his paw, camera slow dolly-in, palette cool blue-grey. Scene 2: same Milo, same seed and reference; the lantern lights up warm gold and the rain turns to sparkles — only the light changes, Milo's design and the camera move stay identical, palette warms. Scene 3: Milo shares the lantern light with his friends under one big umbrella; friends enter as simple same-style shapes at the frame edges while Milo stays center frame with the identical character block, seed and reference, so the lock holds even as the cast grows.

Consistency carry. Four things travel scene to scene: the verbatim character block, seed 42137, the character-sheet reference at 0.85, and the previous scene's last frame. Sound carries on one unbroken rain-plus-piano bed with one meow voice. Quality carries on one export recipe: 9:16, 1080x1920, 24fps, same LUT, same negative prompt. Change the story and the formula still reruns: swap the bracketed action, keep everything else."""


def main():
    try:
        with open('/output/entry.txt', 'w', encoding='utf-8') as f:
            f.write(TEXT)
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        with open('output/entry.txt', 'w', encoding='utf-8') as f:
            f.write(TEXT)
    print(TEXT)


if __name__ == '__main__':
    main()
