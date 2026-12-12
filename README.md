# Molekylbyggaren

Bygg molekyler atom för atom – läs formeln och tryck på rätt grundämne.

![Molekylbyggaren](public/kort.png)

**Spela:** https://molekylbyggaren.skolappar.org · **På Skolappar:** [skolappar.org/app/molekylbyggaren](https://www.skolappar.org/app/molekylbyggaren) · öppen källkod (MIT)

## Om appen

Molekylbyggaren är ett övningsspel i kemi för åk 7–9. Molekylens struktur ligger på bordet som tomma cirklar bundna till varandra, och en av platserna blinkar. Eleven läser molekylens namn och formel, till exempel vatten, H₂O, och trycker på rätt grundämne i lådan – H, O, C, N eller Cl. Passar atomen sätter den sig på plats med en bindning och nästa plats blinkar; passar den inte studsar knappen tillbaka och Kotten berättar vad molekylen består av. Fel svar kostar ingenting.

13 riktiga molekyler i tre nivåer: två atomer (H₂, O₂, N₂, HCl), tre till fem (H₂O, NH₃, CH₄, CO₂) och sex till nio atomer (C₂H₆, C₂H₄, C₂H₂, CH₃OH, C₂H₅OH). Varje molekyl ritas med rätt bindningsordning – dubbelbindningen i syrgas och koldioxid syns, trippelbindningen i kvävgas och etyn likaså – och efter varje bygge berättar Kotten en rad om ämnet.

Appen tränar det momentet i det centrala innehållet för kemi åk 7–9: ”Materiens uppbyggnad, kretslopp och oförstörbarhet visualiserat med hjälp av partikelmodeller. Grundämnen, molekyl- och jonföreningar samt hur ämnen omvandlas genom kemiska reaktioner.” (Skolverket, Lgr22.) Eleven läser en formel, känner igen grundämnenas symboler och lär sig att en atom har ett bestämt antal bindningar: H 1, O 2, N 3, C 4.

En runda är fyra molekyler och tar ungefär 3–5 minuter. Gratis, ingen inloggning, inga annonser, inga länkar ut, inga barnuppgifter.

## Läroplanen

Molekylbyggaren följer Lgr22 och tränar det här centrala innehållet:

- **Kemi, åk 7–9 – Kemin i naturen, i samhället och i människokroppen:** Materiens uppbyggnad, kretslopp och oförstörbarhet visualiserat med hjälp av partikelmodeller. Grundämnen, molekyl- och jonföreningar samt hur ämnen omvandlas genom kemiska reaktioner. Atomer, elektroner och kärnpartiklar. (KE.7-9.1.1)

## Om Skolappar

Molekylbyggaren är en av apparna på [Skolappar](https://www.skolappar.org) – enkla pedagogiska appar som föräldrar bygger för att göra lärande tillgängligt för alla barn. Apparna följer svensk läroplan (Lgr22), är gratis att använda och är öppen källkod. Molekylbyggaren körs på [Shipholm](https://shipholm.com), som driftar appar på servrar i EU.

## Kör lokalt

Vanlig HTML, CSS och JavaScript utan byggsteg. Servera mappen med valfri webbserver:

```bash
cd public && python3 -m http.server 8080
```

Det finns också en `Dockerfile` för att köra appen i en container.

## Bygg en egen app

Koppla din AI-agent (Claude, ChatGPT, Cursor med flera) till `https://www.skolappar.org/mcp`. Agenten får byggguiden, färdiga startmallar, maskoten Kotten och kontrollerna, och den skickar in den färdiga appen för granskning.

Appen kan publiceras var som helst med en publik https-adress. [Shipholm](https://shipholm.com) är gjort för det: agenten publicerar i ett steg, varje push till `main` blir en ny version och appen körs i Europa.

## Licens

Koden är öppen källkod under MIT-licensen – se [LICENSE](LICENSE).
