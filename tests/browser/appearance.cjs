const assert = require("node:assert/strict");

module.exports = async function checkAppearance(reader) {
  const url = new URL(reader.url()).origin;
  const context = reader.context();
  const library = await context.newPage();
  const fresh = await context.browser().newContext();

  const openReadingSettings = async (page, fromReader) => {
    if (fromReader) {
      await page.locator('#bar [data-act="settings"]').click();
      await page.locator('[data-open-settings="reading"]').click();
    } else {
      await page.locator("#settingsBtn").click();
      await page.locator('[data-set-tab="reading"]').click();
    }
    await page.locator("[data-appearance=accent]").waitFor();
  };
  const select = (page, name, value) => page.locator(`[data-appearance="${name}"]`).selectOption(value);
  const expectStyle = (page, selector, style, expected) =>
    page.waitForFunction(({ selector, style, expected }) =>
      getComputedStyle(document.querySelector(selector))[style] === expected, { selector, style, expected });
  const expectChoices = (page, prefs) =>
    page.waitForFunction(prefs =>
      Object.entries(prefs).every(([key, value]) => document.documentElement.dataset[key] === value), prefs);

  try {
    await library.goto(url);
    const row = library.locator("#list > .row").first();
    await row.waitFor();
    const defaultHeight = (await row.boundingBox()).height;
    await openReadingSettings(reader, true);
    await reader.locator("#themeSel").selectOption("dark");
    await select(reader, "accent", "slate");
    await select(reader, "readingBackground", "neutral");
    await expectStyle(reader, ".accent-swatch", "backgroundColor", "rgb(188, 202, 221)");
    await expectStyle(reader, "body", "backgroundColor", "rgb(29, 32, 37)");
    await reader.keyboard.press("Escape");
    await reader.locator("#settingsDlg.open").waitFor({ state: "hidden" });
    await expectChoices(reader, { accent: "green", readingBackground: "default", theme: "light" });
    assert.equal((await (await reader.request.get(url + "/api/prefs")).json()).ui?.appearance, undefined);

    await openReadingSettings(library, false);
    await select(library, "libraryDensity", "comfortable");
    assert.ok((await row.boundingBox()).height > defaultHeight);
    await select(library, "libraryDensity", "compact");
    assert.ok((await row.boundingBox()).height < defaultHeight);
    await select(library, "accent", "blue");
    await select(library, "readingBackground", "warm");
    await library.locator("#setSave").click();
    await library.locator("#settingsDlg.open").waitFor({ state: "hidden" });
    const saved = { accent: "blue", readingBackground: "warm", libraryDensity: "compact" };
    assert.deepEqual((await (await library.request.get(url + "/api/prefs")).json()).ui.appearance, saved);
    await expectChoices(reader, saved);
    await expectStyle(reader, "body", "backgroundColor", "rgb(252, 242, 226)");
    await reader.locator(".theme-btn").click();
    await expectChoices(reader, { accent: "blue", theme: "dark" });
    await expectStyle(reader, "body", "backgroundColor", "rgb(39, 33, 29)");

    const freshLibrary = await fresh.newPage();
    await freshLibrary.goto(url);
    await expectChoices(freshLibrary, saved);
    await freshLibrary.setViewportSize({ width: 390, height: 800 });
    await openReadingSettings(freshLibrary, false);
    assert.equal(await freshLibrary.locator('[data-appearance="accent"]').inputValue(), "blue");
    assert.equal(await freshLibrary.locator(".appearance-settings").evaluate(el => el.scrollWidth <= el.clientWidth), true);
    await select(freshLibrary, "accent", "violet");
    await freshLibrary.locator("#setCancel").click();
    await expectChoices(freshLibrary, saved);
    return { preview: true, cancel: true, persistence: true, darkMode: true, density: true, openTabs: true, narrow: true };
  } finally {
    await fresh.close();
    await library.close();
  }
};
