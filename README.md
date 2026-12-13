# SKY Connect ✈

[Play SKY Connect](https://sky-connect-quiz.thiessen-o-c.chatgpt.site/)

Find the shortest route between two airports using the number of stops on your boarding pass. Ten rounds take you from one connection to four, with 20, 30 or 40 seconds per round. Search by city, airport or IATA code.

## Play locally

Open `index.html` in a browser. The globe, fonts, airport data and game logic are bundled into the file. To serve it locally, run `python3 -m http.server 8000 --bind 127.0.0.1` from the repository root and open [localhost](http://127.0.0.1:8000/).

## Edit and test

Edit the HTML, CSS and JavaScript in `src/index.html`. Use Python 3.9+ and Node.js 20+ from the repository root. No package installation is required.

```sh
python3 build.py
node tests/routes.js
node tests/game.js
```

Commit the generated `index.html` with source changes. The first test checks every question against the reference distances and exercises detours and the three-stop fallback. The second simulates 50 games, including replay history and scoring. GitHub Actions also checks for a stale build.

The public game is hosted separately on Sites. A GitHub push runs the checks and leaves the public site unchanged. The share button uses the public game address stored in `gameURL`.

## How routes work

The solver minimizes the number of flights first, then total great-circle distance across those flights. It compares distances before rounding. A valid detour earns the ratio of optimal to guessed distance, rounded to a percentage and capped at 99. Incomplete flight coverage earns the percentage of valid legs. A timeout earns zero.

The question bank contains 18,965 airport pairs. The offline generator checks for shortcuts using both source networks together and keeps answers supported by both. This is a fixed snapshot for trivia. It cannot verify current flight availability, connection times or actual aircraft tracks.

## Data and credits

- Airport metadata and passenger links from [Flight Atlas](https://github.com/tjaffee99/flights) dated 7 December 2026, drawing on Wikipedia contributors, OurAirports and Wikidata. Adapted route data is shared under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
- Links cross-checked against [Jonty Wareing’s airline route data](https://github.com/Jonty/airline-route-data) dated 25 September 2026.
- Natural Earth geography via [world-atlas](https://github.com/topojson/world-atlas). D3 Array, D3 Geo and TopoJSON Client license notices are in `src/*.license`. Space Grotesk is bundled under the SIL Open Font License in `src/license2`.

## Optional data refresh

Normal builds use the stored snapshot. To replace it, review the upstream formats and terms, then put Flight Atlas’s `data/flights.json` in `src/tdata` and the second source’s `airline_routes.json` in `src/routesnew`. In `src`, run `PYTHONHASHSEED=0 python3 network.py` and move the resulting `reference.json` to `../tests/`. Review changes to the question bank, dates, rules and credits, then rebuild and retest.
