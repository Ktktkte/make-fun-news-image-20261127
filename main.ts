// The World Today — Saturday 28 November 2026 (make.fun program/v1)
// The entry image is drawn by draw-v3.py (PIL, in-session) and committed as
// entry.png; this program only copies it to the grader's output directory.
// The grader runs node /bot/main.ts from an arbitrary working directory, so
// every path is resolved relative to this script file, never process.cwd().

import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const scriptDir = dirname(fileURLToPath(import.meta.url));

// The grader mounts the output directory at $MAKEFUN_OUTPUT_DIR.
// Write only there; never delete or recreate the mount itself.
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(join(scriptDir, "entry.png"), join(outDir, "entry.png"));
