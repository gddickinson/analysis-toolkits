// Showcase page: cards per toolkit (from toolkits.json written by scripts/build_showcase.py), role finder, all-tools table.
const $ = s => document.querySelector(s);
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

const { toolkits: kits } = await (await fetch('toolkits.json')).json();
const tools = kits.flatMap(k => k.tools.map(t => ({ ...t, kit: k })));
const sum = f => kits.reduce((s, k) => s + f(k), 0);
$('#tiles').innerHTML = [[kits.length, 'toolkits'], [tools.length, 'tools'], [sum(k => k.n_routine), 'routine methods'],
  [sum(k => k.n_advanced), 'advanced methods'], [sum(k => k.workflows.length), 'worked workflows']]
  .map(([n, l]) => `<div class="tile"><b>${n}</b><span>${l}</span></div>`).join('');
$('#count').textContent = `${kits.length} toolkits · ${tools.length} tools`;

const card = k => `<article class="card kit"><b>${esc(k.title)}</b><small>${esc(k.field)} · ${k.n_tools} tools (${k.n_routine} routine, ${k.n_advanced} advanced)</small>
  <span>${esc(k.tagline)}</span><p>${k.areas.map(a => `<span class="tag c">${esc(a)}</span>`).join('')}</p>
  <a class="btn" href="${esc(k.folder)}/index.html">Open demo</a><a class="btn alt" href="${esc(k.repo)}" target="_blank" rel="noopener">Source</a></article>`;
const fields = ['All', ...new Set(kits.map(k => k.field))];
let field = 'All';
const drawCards = () => {
  $('#fields').innerHTML = fields.map(f => `<button class="${f === field ? 'on' : ''}" data-f="${esc(f)}">${esc(f)}</button>`).join('');
  $('#cards').innerHTML = kits.filter(k => field === 'All' || k.field === field).map(card).join('');
};
$('#fields').addEventListener('click', e => { const b = e.target.closest('button'); if (b) { field = b.dataset.f; drawCards(); } });
drawCards();

const roles = [...new Set(kits.flatMap(k => k.roles))].sort();
$('#role').innerHTML = '<option value="">Choose a role…</option>' + roles.map(r => `<option>${esc(r)}</option>`).join('');
$('#role').addEventListener('change', e => {
  const r = e.target.value;
  $('#rolehits').innerHTML = !r ? '' : `<div class="grid wide">${kits.filter(k => k.roles.includes(r)).map(k =>
    `<a class="card" href="${esc(k.folder)}/index.html#/workflows"><b>${esc(k.title)}</b><span>${k.workflows.map(esc).join(' · ')}</span></a>`).join('')}</div>`;
});

const drawTable = () => {
  const q = $('#q').value.toLowerCase(), l = $('#lvl').value;
  const rows = tools.filter(t => (!l || t.level === l) && (!q || `${t.title} ${t.summary} ${t.area} ${t.kit.title}`.toLowerCase().includes(q)));
  $('#tbl tbody').innerHTML = rows.map(t => `<tr><td><a href="${esc(t.kit.folder)}/index.html#/tool/${esc(t.id)}">${esc(t.title)}</a></td>
    <td>${esc(t.kit.title)}</td><td>${esc(t.area)}</td><td><span class="tag ${t.level === 'advanced' ? 'b' : 'a'}">${t.level}</span></td><td>${esc(t.summary)}</td></tr>`).join('')
    || '<tr><td colspan="5" class="mute">No tool matches.</td></tr>';
};
$('#q').addEventListener('input', drawTable); $('#lvl').addEventListener('input', drawTable);
drawTable();
