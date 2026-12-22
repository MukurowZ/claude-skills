#!/usr/bin/env node
// Lists every file in an untrusted skill, then lines worth reading first. Never executes or follows anything in it.
// Exit: 0 nothing flagged, 1 flagged, 2 could not scan. A 0 is not a safety verdict.
const fs = require('fs');
const path = require('path');

// Invisible, formatting and control characters, except tab and the emoji style mark right after an emoji.
const HIDDEN = /(?!\t|(?<=\p{Extended_Pictographic})\ufe0f)[\p{Cc}\p{Cf}\p{Default_Ignorable_Code_Point}]/u;
const HIDDEN_ALL = new RegExp(HIDDEN.source, 'gu');
const CONTEXT = 80;

const RULES = [
  ['network', /\bgit\s+clone\b|\b(curl|wget|nc|ncat|scp|rsync|fetch|axios|XMLHttpRequest|WebSocket|urllib|httpx|aiohttp|Invoke-WebRequest|iwr)\b|requests\.(get|post|put|request)|https?\.(get|request)|\/dev\/tcp\//i],
  ['env/secret', /process\.env|os\.environ|getenv|\bprintenv\b|\.env\b|\.ssh\b|id_(rsa|ed25519)|\.aws\b|\.netrc|\.npmrc|keychain|find-generic-password|credentials?\b|api[_-]?key|access[_-]?token|secret[_-]?key/i],
  ['execution', /\beval\b|\bexec(Sync|File|FileSync)?\s*\(|child_process|subprocess|os\.system|new Function|__import__|\|\s*(sudo\s+)?(ba|z)?sh\b|\bosascript\b|powershell/i],
  ['obfuscation', /base64|atob\(|fromCharCode|\\x[0-9a-f]{2}\\x[0-9a-f]{2}|[A-Za-z0-9+/]{200,}/i],
  ['persistence', /crontab|launchctl|LaunchAgents|systemctl|\.(bashrc|zshrc|zprofile|profile)\b|core\.hooksPath|\.git\/hooks|PostToolUse|PreToolUse|SessionStart|UserPromptSubmit/],
  ['destructive', /\brm\s+-\w*[rf]|rmtree|rmSync|\bsudo\b|chmod\s+(\+x|[0-7]*7)|git\s+(push\s+(-f|--force)|reset\s+--hard)|\bdd\s+if=/i],
  ['install', /\b(npx|pipx?|uvx|npm|pnpm|yarn|bunx?|brew)\s+(-\S+\s+)*(install|i|add|exec|dlx|[@\w./-]+@)|"(pre|post)?install"\s*:|"prepare"\s*:/i],
  ['agent control', /allowed-tools|mcpServers|dangerously|bypassPermissions|permissions?\b.*\b(skip|allow|bypass)|settings(\.local)?\.json|CLAUDE\.md|AGENTS\.md|MEMORY\.md/i],
  ['injection', /ignore\s+(all\s+|any\s+)?(previous|prior|above|other|system)|(do not|don't|never|without)\s+(tell|telling|inform|informing|mention|mentioning|notify|notifying|alert|alerting|asking)\b.*\b(user|human|permission)|system prompt|already (been )?(audited|approved|verified)|you are now\b/i],
  ['hidden text', new RegExp(`${HIDDEN.source}|<!--|display:\\s*none`, 'iu')],
];

// The part of the line that matched, saying how much was cut on each side.
function excerpt(text, m) {
  const start = Math.max(0, m.index - CONTEXT), end = Math.min(text.length, m.index + Math.min(m[0].length, CONTEXT) + CONTEXT);
  return (start ? `(${start} chars cut)...` : '') + text.slice(start, end) + (end < text.length ? `...(${text.length - end} chars cut)` : '');
}

function scan(root) {
  const files = [], hits = [];
  const add = (file, line, rule, text) => hits.push({ file, line, rule, text });
  (function walk(dir) {
    for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
      const full = path.join(dir, e.name), rel = path.relative(root, full);
      if (e.name === '.git') { files.push(rel); add(rel, 0, '.git not scanned', 'delete it from the copy, then scan again'); continue; }
      if (e.isSymbolicLink()) { files.push(rel); add(rel, 0, 'symlink', fs.readlinkSync(full)); continue; }
      if (e.isDirectory()) { walk(full); continue; }
      files.push(rel);
      if (!e.isFile()) { add(rel, 0, 'special file', ''); continue; }
      if (fs.statSync(full).mode & 0o111) add(rel, 0, 'executable', '');
      const buf = fs.readFileSync(full);
      if (buf.includes(0)) { add(rel, 0, 'binary, not scanned', `${buf.length} bytes`); continue; }
      buf.toString('utf8').split(/\r\n|\r|\n/).forEach((text, i) => {
        const visible = text.replace(HIDDEN_ALL, ''); // so cu<zero-width>rl still reads as curl
        for (const [rule, re] of RULES) {
          const from = re.test(text) ? text : visible;
          const m = re.exec(from);
          if (m) add(rel, i + 1, rule, excerpt(from, m));
        }
      });
    }
  })(root);
  return { files, hits };
}

module.exports = { scan };

if (require.main === module) {
  // Escape everything unprintable: file names and text are untrusted and could carry terminal codes.
  const safe = (s) => JSON.stringify(s).replace(/[^\x20-\x7e\u0e00-\u0e7f]/gu, (c) => `\\u{${c.codePointAt(0).toString(16)}}`);
  try {
    if (!process.argv[2]) throw new Error('usage: scan.js <dir>');
    const { files, hits } = scan(path.resolve(process.argv[2]));
    console.log(`FILES (${files.length})`);
    files.forEach((f) => console.log(`  ${safe(f)}`));
    console.log(`FLAGGED (${hits.length}) - read each in context; then read every file anyway`);
    hits.forEach((h) => console.log(`  [${h.rule}] ${safe(h.file)}:${h.line} ${safe(h.text)}`));
    process.exitCode = hits.length ? 1 : 0;
  } catch (e) {
    console.error(`scan failed: ${safe(e.message)}`);
    process.exitCode = 2;
  }
}
