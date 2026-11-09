const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const root = path.resolve(__dirname, '..');
const docs = fs.readFileSync(path.join(root, 'SYSTEM_DOCUMENTATION.md'), 'utf8');
for (const marker of ['docs-check: lab5-student-manager', '1.0.0', 'src/student.py', 'src/main.py', 'add_student', 'search_student', 'main', 'develop']) {
  assert(docs.includes(marker), `Missing documentation: ${marker}`);
}
for (const file of ['README.md', 'SYSTEM_DOCUMENTATION.md']) {
  assert(!/^(<<<<<<<|=======|>>>>>>>)(?:\s|$)/m.test(fs.readFileSync(path.join(root, file), 'utf8')), `Unresolved conflict in ${file}`);
}
console.log('docs-check: PASS');
