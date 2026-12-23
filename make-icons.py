import os
from PIL import Image
im = Image.open('icon.png').convert('RGB')
res = 'android/app/src/main/res'
for d, s in dict(mdpi=48, hdpi=72, xhdpi=96, xxhdpi=144, xxxhdpi=192).items():
    os.makedirs(f'{res}/mipmap-{d}', exist_ok=True)
    for n in ('ic_launcher', 'ic_launcher_round'):
        im.resize((s, s), Image.LANCZOS).save(f'{res}/mipmap-{d}/{n}.png')
