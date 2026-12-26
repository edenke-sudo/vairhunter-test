import fs from "fs";
import path from "path";

const AVATAR_DIR = "/srv/data/avatars";

export const loadAvatar = (name: string): Buffer => {
  const file = path.join(AVATAR_DIR, name);
  return fs.readFileSync(file);
};
