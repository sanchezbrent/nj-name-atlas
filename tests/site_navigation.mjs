import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';

const adapter = fs.readFileSync(new URL('../prototypes/site-navigation/edition-navigation.js', import.meta.url), 'utf8');
let assertions = 0;
function equal(a, b) { assert.deepEqual(a, b); assertions++; }
function fixture(target = '../young-explorers/', town = '0308', route = null) {
  const listeners = new Map();
  const link = {href: target, writes: 0, getAttribute() { return this.href; }, setAttribute(key, value) { assert.equal(key, 'href'); this.href = value; this.writes++; }};
  const nav = {querySelector: () => link, addEventListener(type, fn) { listeners.set(type, fn); }};
  const model = {town};
  const context = vm.createContext({document: {querySelector: () => nav}, URLSearchParams,
    location: {hash: route || ''}, selectedTown: () => model.town,
    hasTown: code => new Set(['0308', '1913', '1417']).has(code)});
  const bind = vm.runInContext(adapter + '\nattachAtlasEditionNavigation(' +
    (route === null ? '{selectedTown, hasTown}' : '') + ');', context);
  return {link, listeners, model, bind};
}
const f = fixture();
equal(f.link.href, '../young-explorers/#town=0308');
equal([...f.listeners.keys()], ['pointerdown', 'focusin', 'click']);
f.listeners.get('focusin')();
equal(f.link.writes, 1);
f.model.town = '1913';
f.listeners.get('focusin')();
equal(f.link.href, '../young-explorers/#town=1913');
f.model.town = '1417';
f.listeners.get('pointerdown')({button: 1});
equal(f.link.href, '../young-explorers/#town=1417');
f.model.town = '0308';
f.listeners.get('click')({metaKey: true, preventDefault() { throw new Error('Native navigation must not be intercepted'); }});
equal(f.link.href, '../young-explorers/#town=0308');
for (const town of ['9999', '308', '', null, '0308&event=T123', '__proto__', '<script>']) {
  f.model.town = town;
  f.listeners.get('click')();
  equal(f.link.href, '../young-explorers/');
}
equal(fixture('../primary/').link.href, '../primary/#town=0308');
const foreign = fixture('https://example.invalid/');
equal(foreign.listeners.size, 0);
equal(foreign.link.writes, 0);
const loading = fixture('../primary/', '', '#town=1913&event=T1582');
equal(loading.link.href, '../primary/#town=1913');
loading.bind({selectedTown: () => '0308', hasTown: code => code === '0308'});
equal(loading.link.href, '../primary/#town=0308');
equal(fixture('../primary/', '', '#town=9999').link.href, '../primary/#town=9999');
equal(fixture('../primary/', '', '#town=0308%26event%3DT1582').link.href, '../primary/');
loading.listeners.get('pointerdown')();
equal(loading.link.href, '../primary/#town=0308');
console.log(JSON.stringify({status: 'PASS', assertions, scope: 'Actual edition adapter with invented town identities; native links, fresh selection and invalid-route fallback. No browser storage or network.'}));
