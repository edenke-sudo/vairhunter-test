const fs = require("fs");
const path = require("path");

const REPORT_DIR = "/srv/data/reports";

function readReport(name) {
  const file = path.resolve(REPORT_DIR, name);
  if (!file.startsWith(REPORT_DIR + path.sep)) {
    throw new Error("invalid report name");
  }
  return fs.readFileSync(file, "utf8");
}

module.exports = { readReport };
