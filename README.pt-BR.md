# ARA 1502 — Calculadora de Prazos BR

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1502 logo">

> Prazos em dias úteis com notas de feriados brasileiros.

⚖️ **Ressalva honesta:** informação educativa em linguagem simples. Isto **não** substitui advogado, defensoria pública, Procon ou orientação oficial do tribunal, e não é aconselhamento jurídico para o seu caso concreto. Leis e prazos mudam e dependem dos fatos e da jurisdição — confirme com profissional qualificado ou fonte oficial antes de agir.

## O que faz

Uma fita-calendário de prazos para contagem em dias úteis no Brasil: some N dias úteis a uma data inicial pulando fins de semana e uma tabela embutida de feriados nacionais (2025–2027, fixos + móveis Carnaval/Sexta Santa/Corpus Christi), ou conte dias úteis entre duas datas. Cada dia pulado é listado com o motivo, e feriados locais extras podem vir no JSON.

### Destaques

- Somar dias úteis ou contar entre datas
- Feriados nacionais BR 2025–2027 + os seus locais
- Cada dia pulado explicado

## Demo (determinística, dados fictícios, data de referência 2026-12-18)

```console
$ ./bin/ara1502 demo
ARA 1502 — Calculadora de Prazos BR (demo, 2026-12-18)
- início 2026-12-18 + 15 dias úteis -> vence 2027-01-13 ...
```

![screenshot](assets/print.png)

![chart](assets/grafico.svg)

## Como rodar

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

## Testes

```console
make check   # tests (incl. EN/PT/ES i18n + README links) + chart diff + demo + example
```

## Privacidade

Local-first and private: no account, no telemetry, no CDN, no external network.
Your case data never leaves this machine.

## Limites honestos

⚖️ **Ressalva honesta:** informação educativa em linguagem simples. Isto **não** substitui advogado, defensoria pública, Procon ou orientação oficial do tribunal, e não é aconselhamento jurídico para o seu caso concreto. Leis e prazos mudam e dependem dos fatos e da jurisdição — confirme com profissional qualificado ou fonte oficial antes de agir.

Recesso forense, feriados locais/estaduais, suspensões e regras processuais específicas (CPC/CLT/administrativo) podem mover um prazo real; a tabela embutida cobre só feriados nacionais.

## Licença

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
