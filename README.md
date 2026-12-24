# Training log

A workout and meal tracker made for a phone, with a 3D body that lights up as you train.

**[Open the app](https://enjoyyotrip.github.io/training-log/)**

![The app on a phone: 3D body map, workout log and meals](docs/screenshot.png)

## What it does

- Logs exercises, weights and reps, and shows what you did last time
- Follows a push, pull, legs, rest, upper, lower, rest split and suggests the next day
- Reads a week you paste as plain text and puts each day in place
- Fills the next week from this one: the same, or with a little more weight, a set or a rep (progressive overload), set for all or per exercise
- Changes a workout to strength, muscle size, endurance, power, short on time, a light week, dumbbells only or no equipment
- Moves a missed workout to the next day, and slides planned days behind it
- Lights up a 3D body for each muscle you train. Drag to spin it, or tap a muscle to zoom in and find exercises
- Logs meals with calories, protein, carbs and fat, plus daily targets
- Lists past workouts so you can repeat one

## Where your log is saved

- **Inside Claude:** in your Claude account.
- **Any other browser:** in that browser, on that device only. Clearing website data erases it, so save a copy now and then.

The two don't sync. To move your log, open **History**, tap **Copy my log**, then use **Load a log** on the other device. Loading only adds what's missing.

The "Estimate the numbers" button for meals only works inside Claude.

## Run it

Open `index.html` in a browser. To use it like an app on a phone, open the link above and add it to the home screen. It then works offline too.

The 3D body needs a web address. Opened straight from a folder, the app shows a flat front and back instead.

## How the 3D body works

Each muscle is its own shape, taken from an open anatomy model and made small enough for a phone. The file holds the left half, and the app mirrors it. Finished sets change a muscle's color. See [CREDITS.md](CREDITS.md) for where the model comes from.

## Files

- `index.html`: the whole app
- `body.js`: the body model (CC BY-SA 4.0), made by `tools/build_body.py`
- `three.module.min.js`: [Three.js](https://threejs.org) 0.170, for the 3D body (MIT license)
- `fonts/`: VT323 (SIL Open Font License)
- `manifest.webmanifest`, `sw.js`, `icon-*.png`: home screen icon and offline use

## Ideas for later

- Split the CSS and JavaScript into their own files
