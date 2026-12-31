# CappyPDF

🌐 **Opis, zrzuty ekranu i wskazówki dla nauczycieli:** [CappyPDF na CappySoft.pl](https://cappysoft.pl/2026/12/26/cappypdf/)

Łączenie, dzielenie, obracanie i układanie stron PDF w przeglądarce. Działa bez internetu, bez konta i bez instalacji. Pliki czyta tylko otwarta karta przeglądarki, nic nie trafia na serwer.

**Aplikacja:** https://app.cappysoft.pl/CappyPDF/ · **Cały zbiór:** https://app.cappysoft.pl/CappyOffice/

## Co potrafi

- **Strony:** łączenie wielu plików, przeciąganie, obracanie, usuwanie, powielanie, puste strony, odwracanie kolejności, przeplatanie przodów i tyłów ze skanera.
- **Zdjęcia do PDF:** JPG, PNG, WebP i inne formaty, które czyta przeglądarka. Dane aparatu i miejsce zrobienia zdjęcia są usuwane.
- **Zapis:** cały dokument, zaznaczone strony, podział co kilka stron, według zakresów, plików lub rozdziałów z zakładek.
- **Do druku:** 2 lub 4 strony na kartce i broszura do złożenia na pół.
- **Na każdej stronie:** numery i napis w tle z polskimi literami.
- **Przycinanie:** w milimetrach, myszą albo automatycznie do białych brzegów.
- **Inne formaty:** strony jako PNG, tekst jako TXT.
- **Sprawdzanie (F7):** brak tytułu, puste strony, skany bez tekstu, różne rozmiary stron.
- **Dostępność:** wszystko z klawiatury, nazwy stron dla czytnika ekranu, podgląd tekstu strony, jasny i ciemny wygląd, polski i angielski.

Strony są przenoszone w oryginale: tekst zostaje tekstem, a zdjęcia nie tracą jakości, chyba że włączysz „Zmniejsz zdjęcia przy zapisie”. Zostają też zakładki, linki i pola formularzy.

## Czego nie robi

- Nie otwiera plików zaszyfrowanych ani takich z ograniczeniami właściciela.
- Nie zmienia tekstu na stronie i nie rozpoznaje pisma ze skanów.
- **Przycięcie nie usuwa treści**, tylko ją ukrywa. Nie zasłaniaj tak danych osobowych.
- Podpis elektroniczny przestaje być ważny w nowym pliku.
- Znaczniki dostępności (tagi) zostają tylko wtedy, gdy zapisujesz jeden plik ze wszystkimi stronami.
- Podgląd nie rysuje obrazów JPEG 2000, JBIG2 i CCITT ani najbardziej złożonych przejść barw. Program o tym mówi, a w zapisanym pliku te elementy są całe.
- Nic nie zapisuje samo. Przed zamknięciem karty zapisz PDF, przeglądarka o tym przypomni.

## Uruchomienie

Otwórz `index.html` albo jeden plik `dist/CappyPDF.html`.

## Testy

```
python tools/test_pdf.py
python tools/test_przegladarka.py
python tools/test_uklady.py
node tools/bundle.js
```

Testy potrzebują Edge oraz paczek playwright, pypdf, pypdfium2, reportlab, matplotlib i Pillow. Wynik porównują z PDFium, czyli silnikiem podglądu PDF z Chrome i Edge. Pliki próbne pochodzą z LibreOffice, Edge, ReportLab, pypdf i Matplotlib. Nie sprawdzono w Adobe Acrobat, na papierze ani z prawdziwym czytnikiem ekranu.

Pliki `js/ikony.js`, `js/uklady.js`, `js/rama.js` i `css/uklady.css`, `css/rama.css`, `css/styl.css` są wspólne dla serii Cappy.

## English

Merge, split, rotate and arrange PDF pages in your browser, offline and with no account. Files never leave your computer. Pages are copied as they are, so text stays text and pictures keep their quality. Encrypted files are not supported, and cropping only hides content.

© 2026 CappySoft.pl · Licencja MIT

## Program na Windows, macOS i Linux

Gotowe wersje, które działają bez internetu i przeglądarki, są w [wydaniach](https://github.com/thecappiestsoft/CappyPDF/releases/latest). Nie mają płatnego podpisu, więc przy pierwszym uruchomieniu system pokaże ostrzeżenie.

Buduje je GitHub Actions z folderu [`desktop/`](desktop): podnieś wersję w `desktop/package.json`, scal zmianę i dodaj tag z tym samym numerem, np. `v1.0.1`. Paczki trafią do szkicu wydania.
