import test from 'node:test';
import assert from 'node:assert/strict';
import { createService } from './access.mjs';

function fixture() {
  return createService([
    { actorId: 'alice', tenantId: 'alpha', role: 'owner' },
    { actorId: 'bob', tenantId: 'alpha', role: 'viewer' },
    { actorId: 'carol', tenantId: 'beta', role: 'owner' },
  ], [
    { id: '1', title: 'Alpha demo', tenantId: 'alpha' },
    { id: '1', title: 'Beta demo', tenantId: 'beta' },
  ]);
}
test('list is tenant-scoped', () => assert.deepEqual(fixture().list('alice', 'alpha').map(r => r.title), ['Alpha demo']));
test('cross-tenant read denied', () => assert.throws(() => fixture().list('alice', 'beta'), /Access denied/));
test('unknown actor denied', () => assert.throws(() => fixture().list('unknown', 'alpha'), /Access denied/));
test('viewer can read but cannot create', () => {
  const s = fixture();
  assert.equal(s.list('bob', 'alpha').length, 1);
  assert.throws(() => s.create('bob', 'alpha', { id: '2', title: 'Test' }), /Access denied/);
});
test('tenant in request body cannot override trusted scope', () => {
  const s = fixture();
  assert.equal(s.create('alice', 'alpha', { id: '2', title: 'Test', tenantId: 'beta' }).tenantId, 'alpha');
  assert.equal(s.list('carol', 'beta').length, 1);
});
test('duplicate IDs rejected within tenant', () => assert.throws(() => fixture().create('alice', 'alpha', { id: '1', title: 'Test' }), /Duplicate/));
test('invalid title rejected', () => assert.throws(() => fixture().create('alice', 'alpha', { id: '2', title: '' }), /Invalid/));
test('returned records do not mutate stored state', () => {
  const s = fixture();
  s.list('alice', 'alpha')[0].title = 'Changed';
  assert.equal(s.list('alice', 'alpha')[0].title, 'Alpha demo');
});
test('cross-tenant create denied', () => assert.throws(() => fixture().create('alice', 'beta', { id: '2', title: 'Test' }), /Access denied/));
