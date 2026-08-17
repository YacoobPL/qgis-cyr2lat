# qgis-cyr2lat

Prosta funkcja do **roboczej transliteracji cyrylicy na alfabet łaciński bezpośrednio w wyrażeniach QGIS**.

Projekt powstał z myślą przede wszystkim o pracy z nazwami geograficznymi: współczesnymi i historycznymi. Nie implementuje jednej oficjalnej normy transliteracji. Priorytetem jest uzyskanie zapisu łatwego do odczytania przez polskiego użytkownika.

## Przykłady

```text
Смоленск   → Smolensk
Витебск    → Witebsk
Полоцк     → Polock
Орша       → Orsza
Шклов      → Szklow
Юркино     → Jurkino
Ельня      → Jelnia
Чериков    → Czerikow
```

Po instalacji funkcji można jej używać w Kalkulatorze pól, etykietowaniu, stylach i wszędzie tam, gdzie QGIS przyjmuje wyrażenia:

```qgis
cyr2lat("name")
```

Dostępna jest również wersja z ręcznym wskazaniem języka:

```qgis
cyr2lat_lang("name", 'ru')
cyr2lat_lang("name", 'be')
cyr2lat_lang("name", 'uk')
cyr2lat_lang("name", 'bg')
cyr2lat_lang("name", 'sr')
cyr2lat_lang("name", 'mk')
```

## Obsługiwane języki i znaki

W obecnej wersji funkcja obsługuje przede wszystkim języki: rosyjski, białoruski, ukraiński, bułgarski, serbski, macedoński, część dodatkowych liter cyrylickich używanych w innych językach oraz starszą ortografię rosyjską, m.in. `ѣ`, `ѳ`, `ѵ` i końcowe `ъ`.

## Instalacja

1. Otwórz w QGIS **Kalkulator pól**.
2. Przejdź do zakładki **Edytor funkcji** (nad polem do wpisywania wyrażeń).
3. Utwórz nowy plik, np. `cyr2lat.py`.
4. Wklej zawartość pliku [`cyr2lat.py`](cyr2lat.py).
5. Kliknij **Zapisz i wczytaj funkcje**.
6. W wyrażeniu QGIS użyj:

```qgis
cyr2lat("name")
```

## Automatyczne rozpoznawanie języka

`cyr2lat()` próbuje rozpoznać język na podstawie charakterystycznych liter, np.:

- `ў` → białoruski,
- `ї`, `є`, `ґ` → ukraiński,
- `ђ`, `ћ` → serbski,
- `ѓ`, `ќ`, `ѕ` → macedoński.

Nie każdy napis można jednak jednoznacznie przypisać do języka na podstawie samego alfabetu. Dlatego w przypadkach niejednoznacznych funkcja przyjmuje rosyjski jako domyślny. Jeżeli język jest znany, lepiej użyć `cyr2lat_lang()`:

```qgis
cyr2lat_lang("name", 'be')
```
Aktualna wersja: **0.1.0**

## Zgłaszanie uwag

Szczególnie przydatne będą:

- przykłady nazw transliterowanych niepoprawnie,
- przypadki brakujących liter,
- błędy działania w QGIS,
- propozycje obsługi kolejnych języków,
- uwagi dotyczące czytelności wyniku dla polskiego użytkownika.

Najlepiej zgłaszać je jako GitHub Issues wraz z:

1. oryginalnym napisem,
2. aktualnym wynikiem `cyr2lat`,
3. oczekiwanym wynikiem,
4. językiem, jeśli jest znany.

## Licencja

MIT — zob. [`LICENSE`](LICENSE).