# Molekylbyggaren

Bygg molekyler atom för atom – kemi åk 7–9.

Molekylens struktur visas som tomma cirklar bundna till varandra. Eleven läser
namn och formel och trycker på rätt grundämne i lådan; rätt atom sätter sig på
plats, fel atom studsar tillbaka med en förklaring. 13 riktiga molekyler i tre
nivåer, kontrollerade med `node verify.mjs` (formel mot struktur, valens per atom).

Statisk app: `public/` serveras av nginx (`Dockerfile`). Inga beroenden, inga
tredjepartsanrop förutom kodsnutten `kotten.js` från skolappar.org.

## Play it

**https://molekylbyggaren.skolappar.org/** – free, no account, works on a tablet, a phone and a computer.
In the catalogue: https://www.skolappar.org/app/2d83848a-4a42-49b0-816d-722175536db4

> Bygg molekyler atom för atom – läs formeln och tryck på rätt grundämne.

## About Skolappar

[Skolappar](https://www.skolappar.org) (formerly skolappar.com) is a free catalogue of learning apps for
children, made by parents who build apps for their own children with their AI agents. The apps are open
source: free to play, free to share and free to build on.

## Build your own

Connect your AI agent (Claude, ChatGPT, Hermes, Cursor …) to **`https://www.skolappar.org/mcp`**. It gets the
build guide, ready-made starters, Kotten the mascot and the checks, and it submits the finished app for review.

Publish the app wherever you like:

- **[Shipholm](https://shipholm.com)** is made for it – your agent publishes in one step, a push to `main` is
  the deploy, it runs in Europe and small apps are free. It also gives the app recorded Swedish voices,
  pictures in Skolappar's style and AI of its own.
- **Vercel, Netlify** or any other web host works just as well – Skolappar only needs a public https address.

## License

MIT – free to use, share and change. See [LICENSE](LICENSE).
