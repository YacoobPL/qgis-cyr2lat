# Examples

Przykładowe wyrażenie:

```qgis
cyr2lat("name")
```

Przykładowe wyniki:

| Oryginał | Wynik |
|---|---|
| `Смоленск` | `Smolensk` |
| `Витебск` | `Witebsk` |
| `Полоцк` | `Polock` |
| `Орша` | `Orsza` |
| `Шклов` | `Szklow` |
| `Юркино` | `Jurkino` |
| `Ельня` | `Jelnia` |
| `Чериков` | `Czerikow` |
| `Гомель` | `Gomel` w trybie automatycznym |
| `Гомель` | `Homel` przy `cyr2lat_lang(..., 'be')` |

Automatyczne rozpoznawanie języka jest pomocnicze i nie zawsze może być jednoznaczne.
