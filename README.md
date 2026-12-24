# Training log

A workout and meal tracker made for a phone, with a 3D body that lights up as you train.

![The app on a phone: 3D body map, workout log and meals](docs/screenshot.png)

## What it does

- Logs exercises, weights and reps, and shows what you did last time
- Follows a push, pull, legs, upper, lower split and suggests the next day
- Lights up a 3D body for each muscle you train. Drag to spin it, or tap a muscle to find exercises
- Logs meals with calories, protein, carbs and fat, plus daily targets
- Lists past workouts so you can repeat one

## Where your log is saved

- **Inside Claude:** in your Claude account.
- **Any other browser:** in that browser, on that device only. Clearing website data erases it, so save a copy now and then.

The two don't sync. To move your log, open **History**, tap **Copy my log**, then use **Load a log** on the other device. Loading only adds what's missing.

The "Estimate the numbers" button for meals only works inside Claude.

## Run it

Open `index.html` in a browser. To use it like an app on a phone, put these files on any https website, open it and add it to the home screen. It then works offline too.

The 3D body needs a web address. Opened straight from a folder, the app shows a flat front and back instead.

## How the 3D body works

The muscles are drawn once as flat outlines. When the app opens, it measures how far each point is from the edge of its outline and uses that to inflate the shapes into rounded forms. No 3D model file is needed.

## Files

- `index.html`: the whole app
- `three.module.min.js`: [Three.js](https://threejs.org) 0.170, for the 3D body (MIT license)
- `fonts/`: Sofia Sans and Sofia Sans Extra Condensed (SIL Open Font License)
- `manifest.webmanifest`, `sw.js`, `icon-*.png`: home screen icon and offline use

## Ideas for later

- Split the CSS and JavaScript into their own files
