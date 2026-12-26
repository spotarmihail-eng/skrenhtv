from pathlib import Path
from PIL import Image, ImageDraw

out = Path(__file__).parent / "assets" / "darkstream.ico"
out.parent.mkdir(parents=True, exist_ok=True)
im = Image.new("RGBA", (256, 256), (11, 14, 20, 255))
d = ImageDraw.Draw(im)
d.rounded_rectangle((14, 14, 242, 242), radius=52, fill=(16, 21, 31, 255), outline=(197, 165, 106, 255), width=7)
d.ellipse((64, 45, 192, 173), outline=(197, 165, 106, 255), width=9)
d.arc((79, 59, 177, 157), start=200, end=340, fill=(129, 113, 178, 255), width=10)
d.ellipse((107, 88, 149, 130), fill=(197, 165, 106, 255))
d.polygon([(43, 220), (128, 121), (213, 220)], fill=(32, 43, 59, 255), outline=(197, 165, 106, 255))
d.rectangle((104, 174, 152, 221), fill=(11, 14, 20, 255), outline=(197, 165, 106, 255), width=4)
d.line((128, 174, 128, 220), fill=(197, 165, 106, 255), width=3)
im.save(out, sizes=[(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)])
print(out)
