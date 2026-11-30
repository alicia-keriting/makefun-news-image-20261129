// Hand in the day's picture: copy the repository's entry.png to the output.
// Runs twice under the grader; both runs write identical bytes.
import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const entry = join(here, "entry.png");

mkdirSync(outDir, { recursive: true });
copyFileSync(entry, join(outDir, "entry.png"));
