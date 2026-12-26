const fs = require("fs");
const path = require("path");

const REPORT_DIR = "/srv/data/reports";

function readReport(name) {
  const file = path.join(REPORT_DIR, name);
  return fs.readFileSync(file, "utf8");
}

module.exports = { readReport };
