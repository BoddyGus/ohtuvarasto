# Ohtuvarasto
[![GHA workflow badge](https://github.com/BoddyGus/ohtuvarasto/actions/workflows/main.yml/badge.svg)](https://github.com/BoddyGus/ohtuvarasto/actions)
[![codecov](https://codecov.io/gh/BoddyGus/ohtuvarasto/graph/badge.svg)](https://codecov.io/gh/BoddyGus/ohtuvarasto)

## Web-käyttöliittymä

Sovellus vaatii Python 3.14:n ja uv-paketinhallinnan. Asenna riippuvuudet ja
käynnistä Flask-palvelin projektin juuresta:

```bash
uv sync
uv run flask --app src.web run --debug
```

Avaa selaimessa <http://127.0.0.1:5000>. Varastot säilyvät muistissa vain
palvelimen käynnissäolon ajan.

Testit voi suorittaa komennolla `uv run pytest`.
