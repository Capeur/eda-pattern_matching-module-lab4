// Same-shape check for the lab's strings module and its French / Chinese copies.
//   node tools/strings_shape.mjs <english single-layer-region-strings.js> <french copy> <chinese copy>
//
// The English module (the teacher clone's) exports DEFAULT_LANG = "en" and STRINGS = {en: {...}, fr: {...}}.
// Each translated copy exports DEFAULT_LANG = "<lang>" and STRINGS = {<lang>: {...}} with exactly the same
// recursive keys as STRINGS.en, the same kinds, and the same {placeholders} in every string leaf (the UI fills
// them with numbers from the model). The French copy's fr block must also be value-equal to the English
// module's own fr block (it is extracted from it, not retyped). Exit 0 = same shape.
import { pathToFileURL } from "node:url";
import { resolve } from "node:path";

const load = async (p) => await import(pathToFileURL(resolve(p)).href);
const [EN, FR, ZH] = await Promise.all(process.argv.slice(2, 5).map(load));

const bad = [];
const phs = (s) => [...String(s).matchAll(/\{(\w+)\}/g)].map((m) => m[1]).sort().join(",");

function walk(x, y, path) {
  const kx = typeof x, ky = typeof y;
  if (kx !== ky) return bad.push(`${path}: ${kx} vs ${ky}`);
  if (kx === "string") {
    if (phs(x) !== phs(y)) bad.push(`${path}: placeholders {${phs(x)}} vs {${phs(y)}}`);
    return;
  }
  if (kx === "object" && x !== null) {
    for (const k of Object.keys(x)) k in y ? walk(x[k], y[k], `${path}.${k}`) : bad.push(`${path}.${k}: missing in translation`);
    for (const k of Object.keys(y)) if (!(k in x)) bad.push(`${path}.${k}: not in English`);
  }
}

function block(mod, lang, name) {
  if (mod.DEFAULT_LANG !== lang) bad.push(`${name}: DEFAULT_LANG is ${JSON.stringify(mod.DEFAULT_LANG)}, expected ${JSON.stringify(lang)}`);
  if (!mod.STRINGS || typeof mod.STRINGS !== "object") return bad.push(`${name}: no STRINGS export`);
  if (!mod.STRINGS[lang]) return bad.push(`${name}: STRINGS.${lang} missing`);
  return mod.STRINGS[lang];
}

const en = block(EN, "en", "english module");
const fr = block(FR, "fr", "french copy");
const zh = block(ZH, "zh", "chinese copy");
if (en && fr) walk(en, fr, "fr");
if (en && zh) walk(en, zh, "zh");

// the French copy must carry the clone's own French block verbatim (extracted, not retyped)
if (EN.STRINGS && EN.STRINGS.fr && fr) {
  const a = JSON.stringify(EN.STRINGS.fr), b = JSON.stringify(fr);
  if (a !== b) bad.push("french copy: STRINGS.fr differs from the english module's own fr block (re-extract it)");
}

console.log(bad.length ? bad.join("\n") : "same shape");
process.exit(bad.length ? 1 : 0);
