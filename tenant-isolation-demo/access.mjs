// Independent illustrative example; fictional identities and records only.
const permissions = Object.freeze({ owner: ['read', 'create'], viewer: ['read'] });

export function createService(memberships, initialRecords = []) {
  const records = initialRecords.map(record => ({ ...record }));
  const members = memberships.map(member => ({ ...member }));
  function authorize(actorId, tenantId, action) {
    const membership = members.find(m => m.actorId === actorId && m.tenantId === tenantId);
    if (!membership || !Object.hasOwn(permissions, membership.role) || !permissions[membership.role].includes(action)) {
      throw new Error('Access denied');
    }
  }
  return Object.freeze({
    list(actorId, tenantId) {
      authorize(actorId, tenantId, 'read');
      return records.filter(r => r.tenantId === tenantId).map(r => ({ ...r }));
    },
    create(actorId, tenantId, input) {
      authorize(actorId, tenantId, 'create');
      if (typeof input?.id !== 'string' || !input.id.trim() || typeof input.title !== 'string' || !input.title.trim()) {
        throw new Error('Invalid record');
      }
      if (records.some(r => r.tenantId === tenantId && r.id === input.id)) {
        throw new Error('Duplicate record');
      }
      const record = { id: input.id, title: input.title, tenantId };
      records.push(record);
      return { ...record };
    }
  });
}
