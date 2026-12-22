#!/usr/bin/env node
/* Bundles the site into one self-contained HTML file (fonts, CSS, JS and
   favicon inlined), handy for sending the concept as a single attachment.

   Usage:  node tools/build-preview.js
   Output: preview/flynns-heating-preview.html

   The privacy link can't be bundled, so it points at PRIVACY_URL if you set
   it (e.g. the hosted preview), otherwise it stays as privacy.html. */
const fs = require("fs");
const path = require("path");

const root = path.join(__dirname, "..");
const read = (p) => fs.readFileSync(path.join(root, p), "utf8");
const b64 = (p) => fs.readFileSync(path.join(root, p)).toString("base64");

const css = read("css/styles.css").replace(/url\("\.\.\/assets\/fonts\/([^"]+)"\)/g, (_, f) => `url("data:font/woff2;base64,${b64("assets/fonts/" + f)}")`);
let html = read("index.html");

const swap = (from, to) => {
  if (!html.includes(from)) throw new Error("Not found in index.html: " + from);
  html = html.replace(from, () => to);
};
const swapRe = (re, to) => {
  if (!re.test(html)) throw new Error("Not found in index.html: " + re);
  html = html.replace(re, () => to);
};
html = html.replace(/<link rel="preload"[^>]+>\n/g, "");
swapRe(/<link rel="stylesheet" href="css\/styles\.css\?v=\d+">/, `<style>\n${css}\n</style>`);
swapRe(/<script src="js\/config\.js\?v=\d+"><\/script>/, `<script>\n${read("js/config.js")}\n</script>`);
swapRe(/<script src="js\/main\.js\?v=\d+"><\/script>/, `<script>\n${read("js/main.js")}\n</script>`);
swap('<link rel="icon" href="assets/favicon.ico" sizes="32x32">\n', "");
swap('<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">', `<link rel="apple-touch-icon" href="data:image/png;base64,${b64("assets/apple-touch-icon.png")}">`);
swap('<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">', `<link rel="icon" href="data:image/svg+xml;base64,${b64("assets/favicon.svg")}" type="image/svg+xml">`);
if (process.env.PRIVACY_URL) html = html.replace(/href="privacy\.html"/g, `href="${process.env.PRIVACY_URL}"`);
else console.warn("Note: PRIVACY_URL not set, so the privacy link stays relative (privacy.html).");

fs.mkdirSync(path.join(root, "preview"), { recursive: true });
const out = path.join(root, "preview", "flynns-heating-preview.html");
fs.writeFileSync(out, html);
console.log("Wrote " + path.relative(root, out) + " (" + Math.round(fs.statSync(out).size / 1024) + " KB)");
