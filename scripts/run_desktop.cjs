const { spawn } = require("node:child_process");
const path = require("node:path");

const env = { ...process.env };
delete env.ELECTRON_RUN_AS_NODE;
const desktop = spawn(require("electron"), [path.join(__dirname, ".."), ...process.argv.slice(2)], {
  env, stdio: "inherit",
});
desktop.on("error", error => {
  console.error(error.message);
  process.exitCode = 1;
});
desktop.on("exit", (code, signal) => { process.exitCode = signal ? 1 : code; });
