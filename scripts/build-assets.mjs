// Usage: node scripts/build-assets.mjs /path/to/dirdeck-web
import { writeFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import { createHash } from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { resolve } from 'node:path';
const [website] = process.argv.slice(2).map(p => resolve(p));
if (!website) throw new Error('Provide the website checkout');
const sharp = createRequire(`${website}/package.json`)('sharp');
// Use the reviewed source commit; never silently follow a moving branch.
const commit = '4469a104ae08619ac5dbc9d8609cdc089c67ba7a';
const hash = b => createHash('sha256').update(b).digest('hex');
const ids = ['workspaces', 'nested-bookmarks', 'file-mind-map', 'side-folder', 'archive-browser', 'dd-search', 'image-tools', 'pdf-tools', 'batch-rename', 'space-management', 'disk-cleaner', 'app-uninstaller', 'desktop-organizer', 'floating-window'];
const screenshots = [];
for (const id of ids) {
  const source = `assets-orig/screenshots-v2/zh/${id}.png`;
  const original = execFileSync('git', ['show', `${commit}:${source}`], { cwd: website, maxBuffer: 30*1024*1024 });
  const output = `assets/screenshots/${id}.webp`;
  const buffer = await sharp(original).resize({ width: 1800, withoutEnlargement: true }).webp({ quality: 82 }).toBuffer();
  writeFileSync(output, buffer);
  screenshots.push({ id, source, sourceSha256: hash(original), output, outputSha256: hash(buffer) });
}
writeFileSync('assets/sources.json', JSON.stringify({ sourceRepository: 'https://github.com/fuxiaoai/dirdeck-web', sourceCommit: commit, screenshots, conversion: { maxWidth: 1800, format: 'webp', quality: 82, crop: false } }, null, 2)+'\n');
console.log(`Built ${screenshots.length} screenshots from ${commit}`);
