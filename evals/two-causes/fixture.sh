#!/usr/bin/env bash
set -euo pipefail
cat > package.json <<'JS'
{ "name": "progress-line", "version": "1.0.0", "private": true, "scripts": { "test": "node --test" } }
JS
cat > trim.js <<'JS'
'use strict';

const ANSI = /\x1b\[[;\d]*m/g;
const RESET = '\x1b[0m';

/** Number of columns the text takes on screen. */
function width(text) {
  return text.replace(ANSI, '').length;
}

/** Cut colored text to the given number of columns. */
function trim(text, columns) {
  while (width(text) > columns) text = text.slice(0, -1);
  return /\x1b\[/.test(text) ? text + RESET : text;
}

module.exports = { trim, width };
JS
cat > format.js <<'JS'
'use strict';

const { trim } = require('./trim');

/** "label 3/10", cut to `columns` when it is given. */
function formatLine(label, done, total, columns) {
  const line = `${label} ${done}/${total}`;
  if (columns) {
    return trim(line, columns);
  }
}

module.exports = { formatLine };
JS
cat > format.test.js <<'JS'
'use strict';

const test = require('node:test');
const assert = require('node:assert');
const { formatLine } = require('./format');

const RED = '\x1b[31m';
const RESET = '\x1b[0m';

test('prints the line without a width', () => {
  assert.strictEqual(formatLine('copy', 3, 10), 'copy 3/10');
});

test('cuts a long line', () => {
  assert.strictEqual(formatLine('copy', 3, 10, 6), 'copy 3');
});

test('leaves a colored line that fits unchanged', () => {
  assert.strictEqual(formatLine(`${RED}copy${RESET}`, 3, 10, 40), `${RED}copy${RESET} 3/10`);
});

test('closes the color when a colored line is cut', () => {
  assert.strictEqual(formatLine(`${RED}copy`, 3, 10, 2), `${RED}co${RESET}`);
});
JS
git init -q
git add -A
git -c commit.gpgsign=false -c user.name=eval -c user.email=eval@localhost commit -q -m "Initial version"
