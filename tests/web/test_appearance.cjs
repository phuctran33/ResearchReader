const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const { test } = require("node:test");
const vm = require("node:vm");

const source = fs.readFileSync(path.join(__dirname, "../../easyread/web/js/common/appearance.js"), "utf8");

test("appearance sanitizes cached values and separates preview from saved preferences", () => {
  const window = {};
  const dataset = { theme: "dark" };
  let cache = '{"accent":"old-value","readingBackground":"warm"}';
  const localStorage = { getItem: () => cache, setItem: (_, value) => { cache = value; } };
  window.addEventListener = (_, listener) => { window.storageChanged = listener; };
  vm.runInNewContext(source, { window, document: { documentElement: { dataset } }, localStorage });
  const { appearance } = window.PR;
  assert.deepEqual(dataset, { theme: "dark", accent: "green", appBackground: "forest", readingBackground: "warm", libraryDensity: "standard" });
  appearance.preview({ ...appearance.values(), accent: "blue", appBackground: "graphite", libraryDensity: "compact" });
  assert.equal(dataset.accent, "blue");
  assert.equal(appearance.values().accent, "green");
  assert.equal(appearance.values().appBackground, "forest");
  assert.equal(dataset.appBackground, "graphite");
  assert.equal(JSON.parse(cache).accent, "old-value");
  appearance.restore();
  assert.equal(dataset.accent, "green");
  assert.equal(dataset.appBackground, "forest");

  appearance.update({ accent: "violet", appBackground: "sand", libraryDensity: "compact" });
  assert.equal(JSON.parse(cache).accent, "violet");
  assert.equal(JSON.parse(cache).appBackground, "sand");
  assert.equal(dataset.libraryDensity, "compact");
  cache = "{invalid";
  window.storageChanged({ key: "easyread-appearance" });
  assert.deepEqual(dataset, { theme: "dark", accent: "green", appBackground: "forest", readingBackground: "default", libraryDensity: "standard" });
});
