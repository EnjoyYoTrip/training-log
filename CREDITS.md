# Credits

## Body model

`body.js` is adapted from [Écorché](https://github.com/Charleeh/ecorche) by Charleeh, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Écorché is built from:

- BodyParts3D, © The Database Center for Life Science, licensed under CC Attribution 4.0 International. https://dbarchive.biosciencedbc.jp/en/bodyparts3d/
- Z-Anatomy, the libre 3D atlas of anatomy, by Gauthier Kervyn, licensed under CC BY-SA 4.0. https://www.z-anatomy.com/

Changes made: only the outer muscles are kept, grouped by the muscle names used in the app. They are simplified, smoothed, reshaped to a more muscular build and recolored. The head, hands and feet are a smooth surface built around the original. `body.js` is shared under CC BY-SA 4.0 too. `tools/build_body.py` makes it.

## Food data

`foods.js` is made from the [OpenNutrition](https://www.opennutrition.app) dataset, 2025.1, under the [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/), with contents under its version of the Database Contents License. It includes data © [Open Food Facts](https://world.openfoodfacts.org) contributors.

Changes made: rows with missing or mismatched numbers, repeats, tiny brands and store brands from far-off regions are left out, and only names, servings, calories and macros are kept. `foods.js` is shared under the same Open Database License.

## Exercise steps and coaching rules

`howto.js` and part of the coach's instructions in `index.html` are adapted from [IronM](https://github.com/thetahealth/ironm), under the Apache License 2.0 (`LICENSE-ironm.txt`).

Changes made: translated from Chinese to English, shortened, and matched to the exercises in this app. The pike push-up guide was written for this app. IronM's pictures and animations are not used. IronM marks its exercise text as an AI-written draft.

## Everything else

- [Three.js](https://threejs.org), MIT license
- Icons from [Lucide](https://lucide.dev), ISC license
- VT323 by Peter Hull, SIL Open Font License (`fonts/OFL.txt`)
- Design checked with [Unslop](https://github.com/heydamir/unslop) by Damir Sokolovsky (CC BY 4.0) and [Hallmark](https://github.com/Nutlope/hallmark) (MIT)
