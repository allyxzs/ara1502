# ARA 1502 — Deadline Calculator BR

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1502 logo">

> Business-day deadlines with Brazilian holiday notes.

⚖️ **Honest disclaimer:** educational information only, in plain language. This does **not** replace a lawyer, public defender, Procon, or official court guidance, and it is not legal advice for your specific case. Laws and deadlines change and depend on facts and jurisdiction — confirm with a qualified professional or official source before acting.

## What it does

A calendar deadline ribbon for Brazilian business-day counting: add N business days to a start date skipping weekends and a built-in national-holiday table (2025–2027, fixed + movable Carnival/Good Friday/Corpus Christi), or count business days between two dates. Every skipped day is listed with its reason, and extra local holidays can be supplied in the JSON.

### Highlights

- Add business days or count between dates
- Built-in BR national holidays 2025–2027 + your local ones
- Every skipped day explained

## Demo (deterministic, fictional data, reference date 2026-12-18)

```console
$ ./bin/ara1502 demo
ARA 1502 — Deadline Calculator BR (demo, 2026-12-18)
- start 2026-12-18 + 15 business days -> due 2027-01-13 ...
```

![screenshot](assets/print.png)

![chart](assets/grafico.svg)

## Run it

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

## Local API

| Route | Description |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1502","porta":15020}` |
| `GET /api/demo` | deterministic demo result as JSON |
| `POST /api/deadline` | your JSON case (see `exemplo/prazo.json`) → plain-language result |

## Tests

```console
make check   # tests (incl. EN/PT/ES i18n + README links) + chart diff + demo + example
```

## Privacy

Local-first and private: no account, no telemetry, no CDN, no external network.
Your case data never leaves this machine.

## Honest limits

⚖️ **Honest disclaimer:** educational information only, in plain language. This does **not** replace a lawyer, public defender, Procon, or official court guidance, and it is not legal advice for your specific case. Laws and deadlines change and depend on facts and jurisdiction — confirm with a qualified professional or official source before acting.

Court recess, local/state holidays, suspensions and specific procedural rules (CPC/CLT/administrative) can move a real deadline; the built-in table covers national holidays only.

## License

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
