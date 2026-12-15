"""Independent data-driven motion graphics example; no external services."""
import argparse
import json
import math
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 540, 960, 24


def load_scenes(path):
    scenes = json.loads(Path(path).read_text(encoding='utf-8'))
    if not isinstance(scenes, list) or not 1 <= len(scenes) <= 8:
        raise ValueError('Expected 1–8 scenes')
    for scene in scenes:
        if not isinstance(scene, dict):
            raise ValueError('Invalid scene')
        for key, limit in [('label', 24), ('title', 42), ('subtitle', 74)]:
            value = scene.get(key)
            if not isinstance(value, str) or not value.strip() or len(value) > limit or '\n' in value:
                raise ValueError(f'Invalid {key}')
        seconds = scene.get('seconds')
        if type(seconds) is not int or not 1 <= seconds <= 6:
            raise ValueError('Duration must be 1–6 whole seconds')
    return scenes


def locate(scenes, frame):
    if frame < 0:
        raise IndexError('Negative frame')
    for i, scene in enumerate(scenes):
        count = scene['seconds'] * FPS
        if frame < count:
            return i, frame / count
        frame -= count
    raise IndexError('Frame outside timeline')


def ease(t):
    t = max(0., min(1., t))
    return t * t * (3 - 2 * t)


def font(size):
    return ImageFont.load_default(size=size)


def wrap(draw, text, size, width):
    lines = []
    for word in text.split():
        candidate = (lines[-1] + ' ' + word) if lines else word
        if lines and draw.textlength(candidate, font=font(size)) <= width:
            lines[-1] = candidate
        else:
            lines.append(word)
    return '\n'.join(lines)


def frame_image(scenes, frame):
    index, t = locate(scenes, frame)
    scene = scenes[index]
    image = Image.new('RGB', (W, H), '#0b1220')
    d = ImageDraw.Draw(image)
    for y in range(0, H, 48):
        d.line((0, y, W, y), fill='#131f30')
    for x in range(0, W, 48):
        d.line((x, 0, x, H), fill='#131f30')
    d.rounded_rectangle((32, 34, 508, 926), radius=22, outline='#34465b', width=1)
    d.text((55, 58), 'MOTION / STUDY', font=font(15), fill='#9db5cf')
    d.text((55, 90), f'0{index + 1} / 0{len(scenes)}', font=font(12), fill='#71869f')
    # Moving wireframe: abstract architecture, not a real property image.
    shift = int(22 * math.sin(t * math.pi))
    for n in range(5):
        x = 94 + n * 47 + shift
        top = 210 + (n % 2) * 35
        d.polygon([(x, 460), (x, top), (x + 102, top - 48), (x + 102, 412)], outline='#426c92', width=2)
        for y in range(top + 30, 412, 40):
            d.line((x, y, x + 102, y - 48), fill='#2b4965', width=1)
    d.line((58, 497, 482, 497), fill='#39526a', width=1)
    slide = int(25 * (1 - ease(t * 6)))
    d.text((55, 540 + slide), scene['label'].upper(), font=font(17), fill='#7dd3fc')
    d.multiline_text((55, 585 + slide), wrap(d, scene['title'], 43, 420), font=font(43), fill='#f1f5f9', spacing=4)
    d.multiline_text((55, 765 + slide), wrap(d, scene['subtitle'], 21, 420), font=font(21), fill='#a7b7c9', spacing=5)
    d.rectangle((55, 871, 485, 875), fill='#26354a')
    progress = (frame + 1) / sum(s['seconds'] * FPS for s in scenes)
    d.rectangle((55, 871, 55 + int(430 * progress), 875), fill='#7dd3fc')
    d.text((55, 887), 'FICTIONAL PORTFOLIO SAMPLE', font=font(12), fill='#9db5cf')
    return image


def render(scenes, output):
    count = sum(s['seconds'] * FPS for s in scenes)
    command = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
               '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-an', '-c:v', 'libx264',
               '-pix_fmt', 'yuv420p', '-movflags', '+faststart', str(output)]
    with subprocess.Popen(command, stdin=subprocess.PIPE) as process:
        for i in range(count):
            process.stdin.write(frame_image(scenes, i).tobytes())
        process.stdin.close()
        if process.wait() != 0:
            raise RuntimeError('FFmpeg encoding failed')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--scenes', default='scenes.json')
    parser.add_argument('--output', default='demo.mp4')
    args = parser.parse_args()
    render(load_scenes(args.scenes), args.output)
