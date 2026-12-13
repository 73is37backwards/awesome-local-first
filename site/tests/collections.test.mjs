import test from 'node:test';
import assert from 'node:assert/strict';
import {validateBackup,mergeBackups,cleanIds} from '../src/lib/collections.mjs';
const backup=(favorites=[],collections=[])=>({schema:1,favorites,collections});
test('deduplicates IDs and trims collection names',()=>assert.deepEqual(validateBackup(backup(['yjs','yjs'],[{name:' Work ',ids:['yjs']}])) ,backup(['yjs'],[{name:'Work',ids:['yjs']}])));
test('merges without deleting existing data',()=>assert.deepEqual(mergeBackups(backup(['yjs'],[{name:'Work',ids:['yjs']}]),backup(['sqlite'],[{name:'Work',ids:['sqlite']}])),backup(['yjs','sqlite'],[{name:'Work',ids:['yjs','sqlite']}])));
test('rejects invalid IDs, unknown schemas, duplicate names and excessive sizes',()=>{assert.throws(()=>cleanIds(['../bad']));assert.throws(()=>validateBackup({...backup(),schema:2}));assert.throws(()=>validateBackup(backup([], [{name:'x',ids:[]},{name:'x',ids:[]}])));assert.throws(()=>cleanIds(Array(5001).fill('yjs')))});
