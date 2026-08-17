from qgis.core import qgsfunction
import unicodedata


# ============================================================
# cyr2lat
# Robocza transliteracja cyrylicy na łacinkę dla QGIS.
#
# Funkcje:
#   cyr2lat("name")
#   cyr2lat_lang("name", 'ru')
#   cyr2lat_lang("name", 'be')
#   cyr2lat_lang("name", 'uk')
#   cyr2lat_lang("name", 'bg')
#   cyr2lat_lang("name", 'sr')
#   cyr2lat_lang("name", 'mk')
#
# Wersja: 0.1.0
# ============================================================


BASE = {
    'а': 'a', 'б': 'b', 'в': 'w', 'г': 'g', 'д': 'd',
    'е': 'e', 'ё': 'jo', 'ж': 'ż', 'з': 'z', 'и': 'i',
    'й': 'j', 'к': 'k', 'л': 'l', 'м': 'm', 'н': 'n',
    'о': 'o', 'п': 'p', 'р': 'r', 'с': 's', 'т': 't',
    'у': 'u', 'ф': 'f', 'х': 'ch', 'ц': 'c', 'ч': 'cz',
    'ш': 'sz', 'щ': 'szcz', 'ъ': '', 'ы': 'y', 'ь': '',
    'э': 'e', 'ю': 'ju', 'я': 'ja',
    'і': 'i', 'ї': 'ji', 'є': 'je', 'ґ': 'g', 'ў': 'u',
}

HISTORIC = {
    'ѣ': 'e', 'ѳ': 'f', 'ѵ': 'i',
    'ѧ': 'ja', 'ѩ': 'ja', 'ѫ': 'u', 'ѭ': 'ju',
    'ѯ': 'ks', 'ѱ': 'ps', 'ѡ': 'o', 'ѥ': 'je',
    'ѿ': 'ot', 'ѻ': 'o', 'ѽ': 'o', 'ѹ': 'u',
}

EXTRA = {
    'ә': 'ä', 'ӓ': 'ä', 'ӛ': 'ä',
    'ғ': 'gh', 'ӷ': 'gh',
    'қ': 'q', 'ҟ': 'q',
    'ң': 'ng', 'ҥ': 'ng', 'ӈ': 'ng',
    'ө': 'ö', 'ӧ': 'ö',
    'ү': 'ü', 'ӱ': 'ü', 'ӳ': 'ü',
    'ұ': 'u', 'ӯ': 'u',
    'һ': 'h', 'ҳ': 'h', 'ӽ': 'h', 'ӿ': 'h',
    'ҷ': 'dż', 'ӌ': 'dż', 'җ': 'dż',
    'ҹ': 'cz', 'ӵ': 'cz',
    'ӣ': 'i', 'ӥ': 'i',
    'ӑ': 'ă', 'ӗ': 'ĕ',
    'ӝ': 'ż', 'ӟ': 'z',
    'ӹ': 'y',
}

SERBIAN = {
    'ђ': 'dź', 'ј': 'j', 'љ': 'lj',
    'њ': 'nj', 'ћ': 'ć', 'џ': 'dż',
}

MACEDONIAN = {
    'ѓ': 'dź', 'ѕ': 'dz', 'ј': 'j',
    'љ': 'lj', 'њ': 'nj', 'ќ': 'ć', 'џ': 'dż',
}


def _is_cyrillic(char):
    try:
        return 'CYRILLIC' in unicodedata.name(char)
    except ValueError:
        return False


def _detect_language(text):
    t = text.lower()

    if any(c in t for c in 'ѓќѕ'):
        return 'mk'
    if any(c in t for c in 'ђћ'):
        return 'sr'
    if any(c in t for c in 'јљњџ'):
        return 'sr'
    if any(c in t for c in 'їєґ'):
        return 'uk'
    if 'ў' in t:
        return 'be'

    # Nie da się niezawodnie rozpoznać języka z każdego pojedynczego
    # toponimu. W niejednoznacznych przypadkach używany jest rosyjski.
    return 'ru'


def _mapping_for_language(lang):
    mapping = {}
    mapping.update(BASE)
    mapping.update(HISTORIC)
    mapping.update(EXTRA)

    if lang == 'be':
        mapping.update({
            'г': 'h',
            'ў': 'u',
            'і': 'i',
        })

    elif lang == 'uk':
        mapping.update({
            'г': 'h',
            'ґ': 'g',
            'е': 'e',
            'є': 'je',
            'и': 'y',
            'і': 'i',
            'ї': 'ji',
        })

    elif lang == 'bg':
        mapping.update({
            'щ': 'szt',
            'ъ': 'y',
        })

    elif lang == 'sr':
        mapping.update(SERBIAN)

    elif lang == 'mk':
        mapping.update(MACEDONIAN)

    return mapping


def _apply_letter_case(source_char, result):
    if not result:
        return result
    if source_char.isupper():
        return result[0].upper() + result[1:]
    return result


def _transliterate_word(word, lang):
    mapping = _mapping_for_language(lang)
    lower = word.lower()
    result = []

    vowels = set('аеёиоуыэюяіїєѣѧѫ')

    for i, original_char in enumerate(word):
        ch = lower[i]
        prev = lower[i - 1] if i > 0 else ''

        if lang in ('ru', 'be'):
            if ch == 'е':
                out = 'je' if i == 0 or prev in vowels or prev in 'ъь' else 'e'
            elif ch == 'ё':
                out = 'jo' if i == 0 or prev in vowels or prev in 'ъь' else 'io'
            elif ch == 'ю':
                out = 'ju' if i == 0 or prev in vowels or prev in 'ъь' else 'iu'
            elif ch == 'я':
                out = 'ja' if i == 0 or prev in vowels or prev in 'ъь' else 'ia'
            else:
                out = mapping.get(ch, ch)

        elif lang == 'uk':
            if ch == 'є':
                out = 'je' if i == 0 or prev in vowels or prev == 'ь' else 'ie'
            elif ch == 'ю':
                out = 'ju' if i == 0 or prev in vowels or prev == 'ь' else 'iu'
            elif ch == 'я':
                out = 'ja' if i == 0 or prev in vowels or prev == 'ь' else 'ia'
            elif ch == 'ї':
                out = 'ji'
            else:
                out = mapping.get(ch, ch)

        elif lang == 'bg':
            if ch == 'ь' and i + 1 < len(lower) and lower[i + 1] == 'о':
                out = 'j'
            else:
                out = mapping.get(ch, ch)

        else:
            out = mapping.get(ch, ch)

        result.append(_apply_letter_case(original_char, out))

    transliterated = ''.join(result)

    if word.isupper():
        transliterated = transliterated.upper()

    return transliterated


def _transliterate(text, lang='auto'):
    if text is None:
        return None

    text = unicodedata.normalize('NFC', str(text))

    # Czarnogórskie ś/ź bywają zapisane jako litera + combining acute.
    text = (
        text
        .replace('с\u0301', 'ś')
        .replace('С\u0301', 'Ś')
        .replace('з\u0301', 'ź')
        .replace('З\u0301', 'Ź')
    )

    lang = str(lang).lower().strip()

    aliases = {
        'rus': 'ru', 'russian': 'ru', 'rosyjski': 'ru',
        'bel': 'be', 'belarusian': 'be', 'białoruski': 'be', 'bialoruski': 'be',
        'ukr': 'uk', 'ukrainian': 'uk', 'ukraiński': 'uk', 'ukrainski': 'uk',
        'bul': 'bg', 'bulgarian': 'bg', 'bułgarski': 'bg', 'bulgarski': 'bg',
        'serbian': 'sr', 'serbski': 'sr',
        'macedonian': 'mk', 'macedoński': 'mk', 'macedonski': 'mk',
    }

    lang = aliases.get(lang, lang)

    if lang == 'auto':
        lang = _detect_language(text)

    if lang not in ('ru', 'be', 'uk', 'bg', 'sr', 'mk'):
        lang = 'ru'

    output = []
    current_word = []

    def flush_word():
        if current_word:
            word = ''.join(current_word)
            output.append(_transliterate_word(word, lang))
            current_word.clear()

    for char in text:
        if _is_cyrillic(char):
            current_word.append(char)
        else:
            flush_word()
            output.append(char)

    flush_word()
    return ''.join(output)


@qgsfunction(group='Transliteracja', referenced_columns=[])
def cyr2lat(text):
    """Automatyczna transliteracja cyrylicy na czytelną łacinkę."""
    return _transliterate(text, 'auto')


@qgsfunction(group='Transliteracja', referenced_columns=[])
def cyr2lat_lang(text, lang):
    """Transliteracja z ręcznym wskazaniem języka: ru, be, uk, bg, sr, mk."""
    return _transliterate(text, lang)
