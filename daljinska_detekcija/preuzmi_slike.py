"""Преузима слике из slike.json, смањује их за веб и чува у slike/.
Покретање: pip install pillow, затим python preuzmi_slike.py (већ преузете се прескачу)."""
import io, json, pathlib, time, urllib.parse, urllib.request
from PIL import Image

Image.MAX_IMAGE_PIXELS = None
HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "slike"
OUT.mkdir(exist_ok=True)
ITEMS = json.loads((HERE / "slike.json").read_text(encoding="utf-8"))
failed = []

for name, url in ITEMS.items():
    target = OUT / f"{name}.jpg"
    if target.exists() or not url.startswith("http"):
        continue
    url = urllib.parse.quote(url, safe=":/?&=%+,;()*-_.~")
    error = None
    for attempt in range(5):
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "GIS301-nastavni-materijal/1.0 (https://geoinfons.github.io/geoinfo/; PMF Novi Sad)"})
            with urllib.request.urlopen(request, timeout=120) as response:
                data = response.read()
            image = Image.open(io.BytesIO(data)).convert("RGB")
            image.thumbnail((1280, 1280), Image.LANCZOS)
            image.save(target, "JPEG", quality=84, optimize=True, progressive=True)
            break
        except Exception as e:
            error = e
            time.sleep(8 * (attempt + 1))
    else:
        failed.append(f"{name} | {error} | {url}")
        print("НИЈЕ:", name, error)
    time.sleep(0.6)

report = f"слика: {len(list(OUT.glob('*.jpg')))} од {len(ITEMS)}\n" + "\n".join(failed) + "\n"
(HERE / "izvestaj.txt").write_text(report, encoding="utf-8")
print(report)
