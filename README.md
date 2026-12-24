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
- Finds foods and brands in a list of 203,000, and shows the closest ones when there's no exact match. Food data from [OpenNutrition](https://www.opennutrition.app) and © [Open Food Facts](https://world.openfoodfacts.org) contributors
- Keeps a meal plan you log with one tap
- Has a coach, powered by Claude, that answers questions and changes your log when you ask. Works inside Claude only
- Shows how to do each of its 101 built-in exercises: steps, form cues, mistakes to avoid, easier and harder versions
- Swaps one exercise for another in place
- Moves a missed workout to the next day, and slides planned days behind it
- Lights up a 3D body for each muscle you train. Drag to spin it, or tap a muscle to zoom in and find exercises
- Logs meals with calories, protein, carbs and fat, plus daily targets
- Has a profile page: name, PIN, dark or light mode, seven colors, bigger text, effects, training rules and backup
- Lists past workouts so you can repeat one

## Where your log is saved

- **Inside Claude:** in your Claude account.
- **Any other browser:** in that browser, on that device only. Clearing website data erases it, so save a copy now and then.

The two don't sync. To move your log, open your **Profile** (top right) or **History**, tap **Copy my log**, then use **Load a log** on the other device. Loading only adds what's missing.

The "Estimate the numbers" button for meals only works inside Claude.

## Run it

Open `index.html` in a browser. To use it like an app on a phone, open the link above and add it to the home screen. It then works offline too.

The 3D body needs a web address. Opened straight from a folder, the app shows a flat front and back instead.

## How the 3D body works

Each muscle is its own shape, taken from an open anatomy model and made small enough for a phone. The file holds the left half, and the app mirrors it. Finished sets change a muscle's color. See [CREDITS.md](CREDITS.md) for where the model comes from.

## Files

- `index.html`: the whole app
- `body.js`: the body model (CC BY-SA 4.0), made by `tools/build_body.py`
- `foods.js`: the food list (Open Database License 1.0), made by the two `tools/foods_*.py` scripts
- `howto.js`: how to do each exercise (Apache License 2.0), adapted from [IronM](https://github.com/thetahealth/ironm)
- `three.module.min.js`: [Three.js](https://threejs.org) 0.170, for the 3D body (MIT license)
- `fonts/`: VT323 (SIL Open Font License)
- `manifest.webmanifest`, `sw.js`, `icon-*.png`: home screen icon and offline use

## Ideas for later

- Split the CSS and JavaScript into their own files

## Progression, accounts and Coach Iron

- Finishing every set of a day fills the same day next week: one more rep each week from 8 to 12, then 5 lb more and back to 8. Missed sets repeat. Change the numbers under Fill next week, Auto settings.
- The app opens on a sign-in screen. The first account keeps everything logged before accounts existed; later ones start empty. The PIN keeps other people out of the log on a shared screen. It does not encrypt the data. On the website version, accounts live only in that browser.
- Coach Iron, the round button, opens the coach on any page and gives built-in tips that don't use Claude.
