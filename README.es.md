# ARA 1502 — Calculadora de Plazos BR

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1502 logo">

> Plazos en días hábiles con notas de feriados brasileños.

⚖️ **Aviso honesto:** información educativa en lenguaje sencillo. Esto **no** sustituye a un abogado, defensor público, organismo de consumo ni orientación oficial del tribunal, y no es asesoramiento jurídico para su caso concreto. Las leyes y plazos cambian y dependen de los hechos y la jurisdicción — confirme con un profesional calificado o fuente oficial antes de actuar.

## Qué hace

Una cinta-calendario de plazos para contar días hábiles en Brasil: sume N días hábiles a una fecha inicial saltando fines de semana y una tabla incorporada de feriados nacionales (2025–2027), o cuente días hábiles entre dos fechas. Cada día saltado se lista con su motivo, y pueden añadirse feriados locales en el JSON.

### Destacados

- Sumar días hábiles o contar entre fechas
- Feriados nacionales BR 2025–2027 + los locales
- Cada día saltado explicado

## Demo (determinista, datos ficticios, fecha de referencia 2026-12-18)

```console
$ ./bin/ara1502 demo
ARA 1502 — Calculadora de Plazos BR (demo, 2026-12-18)
- inicio 2026-12-18 + 15 días hábiles -> vence 2027-01-13 ...
```

![screenshot](assets/print.png)

![chart](assets/grafico.svg)

## Cómo ejecutarlo

Python, standard library only, zero dependencies. The server binds **127.0.0.1:15020** only.

```console
./bin/ara1502 demo
./bin/ara1502 deadline exemplo/prazo.json
./bin/ara1502 grafico assets/grafico.svg
./bin/ara1502 serve          # http://127.0.0.1:15020/
./bin/ara1502 --version
```

The web interface is fully trilingual (EN/PT/ES selector, preference saved in
`localStorage`, English by default). CLI accepts `--lang en|pt|es` for titles.

## API local

| Route | Description |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1502","porta":15020}` |
| `GET /api/demo` | deterministic demo result as JSON |
| `POST /api/deadline` | your JSON case (see `exemplo/prazo.json`) → plain-language result |

## Pruebas

```console
make check   # tests (incl. EN/PT/ES i18n + README links) + chart diff + demo + example
```

## Privacidad

Local-first and private: no account, no telemetry, no CDN, no external network.
Your case data never leaves this machine.

## Límites honestos

⚖️ **Aviso honesto:** información educativa en lenguaje sencillo. Esto **no** sustituye a un abogado, defensor público, organismo de consumo ni orientación oficial del tribunal, y no es asesoramiento jurídico para su caso concreto. Las leyes y plazos cambian y dependen de los hechos y la jurisdicción — confirme con un profesional calificado o fuente oficial antes de actuar.

Receso judicial, feriados locales/estatales, suspensiones y reglas procesales específicas pueden mover un plazo real; la tabla incorporada cubre solo feriados nacionales.

## Licencia

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
