"""Tworzy próbne pliki PDF do testów: python tools/probki.py folder. Wymaga reportlab, pypdf, matplotlib i Pillow; LibreOffice, jeśli jest."""
import pathlib, subprocess, sys
import matplotlib; matplotlib.use('pdf'); import matplotlib.pyplot as plt, numpy, pypdf
from PIL import Image, ImageDraw
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
def rob(T):
    T = pathlib.Path(T); T.mkdir(parents=True, exist_ok=True); im = Image.new('RGB', (600, 400)); d = ImageDraw.Draw(im)
    for x in range(600): d.line([(x, 0), (x, 400)], fill=(x * 255 // 600, 120, 255 - x * 255 // 600))
    d.ellipse((100, 80, 300, 280), fill='white'); ex = Image.Exif(); im.save(T / 'foto.jpg', quality=90); im.save(T / 'foto.png'); ex[0x0112] = 6; ex[0x010f] = 'TajnyAparat'; im.save(T / 'obrocone.jpg', quality=90, exif=ex); ex[0x0112] = 1; im.save(T / 'zexif.jpg', quality=90, exif=ex); im.convert('L').save(T / 'szare.jpg'); im.convert('CMYK').save(T / 'cmyk.jpg'); al = Image.new('RGBA', (200, 200)); ImageDraw.Draw(al).ellipse((10, 10, 190, 190), fill=(200, 0, 80, 200)); al.save(T / 'kolo.png'); du = Image.effect_noise((2400, 1800), 90).convert('RGB'); du.save(T / 'duze.jpg', quality=95)
    pdfmetrics.registerFont(TTFont('Ar', 'C:/Windows/Fonts/arial.ttf')); rl = lambda n, **k: canvas.Canvas(str(T / n), pagesize=A4, **k); c = rl('rl.pdf', pageCompression=1); c.setTitle('Próbka ćwiczeń'); c.setAuthor('Jan Testowy')
    for i in range(4):
        c.bookmarkPage(f's{i}'); c.addOutlineEntry(f'Rozdział {i + 1}', f's{i}', 0); c.setFont('Helvetica-Bold', 24); c.drawString(60, 770, f'Page {i + 1}'); c.setFont('Ar', 14); c.drawString(60, 740, 'Zażółć gęślą jaźń – strona ' + str(i + 1)); c.setFont('Times-Roman', 12); c.drawString(60, 715, 'Times text with "quotes" and 12345.')
        if i == 0: c.drawImage(ImageReader(str(T / 'foto.jpg')), 60, 420, 240, 160); c.drawImage(ImageReader(str(T / 'foto.png')), 320, 420, 240, 160); c.drawImage(ImageReader(str(T / 'kolo.png')), 200, 470, 150, 150, mask='auto')
        if i == 1:
            c.saveState(); p = c.beginPath(); p.rect(60, 450, 200, 150); c.clipPath(p, stroke=0); c.linearGradient(60, 450, 260, 600, (colors.red, colors.yellow)); c.restoreState(); c.saveState(); p = c.beginPath(); p.circle(420, 520, 80); c.clipPath(p, stroke=0); c.radialGradient(420, 520, 80, (colors.white, colors.green)); c.restoreState()
            for j, k in enumerate([(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]): c.setFillColorCMYK(*k); c.rect(60 + 100 * j, 300, 80, 80, fill=1)
            c.setFillColorRGB(1, 0, 0, alpha=.4); c.circle(200, 280, 60, fill=1); c.setDash(6, 3); c.setLineWidth(3); c.line(60, 200, 500, 220)
        if i == 2: c.setPageRotation(90)
        c.linkRect('', f's{(i + 1) % 4}', (60, 60, 200, 90), relative=0); c.linkURL('https://cappysoft.pl', (220, 60, 360, 90)); c.setFillColorRGB(0, 0, 0, alpha=1); c.setFont('Helvetica', 10); c.drawString(62, 70, 'link do kolejnej'); c.showPage()
    c.save(); c = rl('formularz.pdf'); f = c.acroForm; c.drawString(60, 770, 'Formularz'); f.textfield(name='imie', x=120, y=740, width=200, height=22, value='Ala', borderStyle='solid'); f.checkbox(name='zgoda', x=120, y=700, size=20, checked=True); f.radio(name='r', value='a', x=120, y=660, selected=True); f.radio(name='r', value='b', x=160, y=660); c.showPage(); f.textfield(name='uwagi', x=60, y=600, width=300, height=80, value='druga'); c.showPage(); c.save(); c = rl('duze.pdf'); c.drawImage(str(T / 'duze.jpg'), 0, 0, 500, 375); c.showPage(); c.save()
    b = (T / 'rl.pdf').read_bytes(); (T / 'zlyxref.pdf').write_bytes(b.replace(b'startxref\n', b'startxref\n9')); (T / 'smieci.pdf').write_bytes(b'HTTP naglowek\r\n\r\n' + b); (T / 'urwany.pdf').write_bytes(b[:-300]); (T / 'zepsuty.pdf').write_bytes(b'%PDF-1.4\nnic tu nie ma'); (T / 'udaje.pdf').write_bytes(b'PK\x03\x04 to nie pdf'); w = pypdf.PdfWriter(clone_from=str(T / 'rl.pdf')); w.write(str(T / 'pypdf.pdf')); w.encrypt('', 'wlasciciel'); w.write(str(T / 'szyfr.pdf')); c = rl('sto.pdf')
    for i in range(300): c.drawString(60, 770, f'Strona {i + 1}'); c.showPage()
    c.save(); w = pypdf.PdfWriter(); w.add_page(pypdf.PdfReader(str(T / 'rl.pdf')).pages[0]); q = w.pages[0]; q.cropbox = pypdf.generic.RectangleObject((50, 400, 595, 842)); q.rotate(270); w.write(str(T / 'kadr.pdf'))
    for t in (3, 42): matplotlib.rcParams['pdf.fonttype'] = t; fg, a = plt.subplots(); x = numpy.linspace(0, 6, 200); a.plot(x, numpy.sin(x), label='zażółć'); a.fill_between(x, numpy.sin(x), alpha=.3); a.set_title(r'$\int x^2 dx$ łódź'); a.imshow(numpy.arange(64).reshape(8, 8), extent=(1, 3, -1, 0)); a.legend(); fg.savefig(T / f'mpl{t}.pdf'); plt.close(fg)
    so = pathlib.Path(r'C:\Program Files\LibreOffice\program\soffice.exe')
    if so.exists(): (T / 'lo.html').write_text('<html lang=pl><head><meta charset=utf-8><title>Z LibreOffice</title></head><body><h1>Zażółć gęślą jaźń</h1><p style="font-family:Georgia">Tekst <b>gruby</b> i <i>pochyły</i>, ½ ♥</p><table border=1><tr><td>A<td>B</table></body></html>', encoding='utf-8'); subprocess.run([str(so), f'-env:UserInstallation={(T / "lop").resolve().as_uri()}', '--headless', '--convert-to', 'pdf:writer_web_pdf_Export', '--outdir', str(T), str(T / 'lo.html')], capture_output=True, timeout=90)
    return T
if __name__ == '__main__': rob(sys.argv[1])
