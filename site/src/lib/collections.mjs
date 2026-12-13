const validId = id => typeof id==="string" && /^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(id) && id.length<=150;
const LIMIT=5000, MAX_COLLECTIONS=50;
export function cleanIds(value) {
  if(!Array.isArray(value)||value.length>LIMIT||value.some(id=>!validId(id)))throw new Error("Invalid project IDs");
  return [...new Set(value)];
}
export function cleanName(value) {
  if(typeof value!=="string"||!value.trim()||value.trim().length>80)throw new Error("Invalid collection name");
  return value.trim();
}
export function validateBackup(input) {
  if(!input||input.schema!==1||!Array.isArray(input.collections)||input.collections.length>MAX_COLLECTIONS)throw new Error("Invalid backup schema");
  const names=new Set();
  const collections=input.collections.map(c=>{
    const name=cleanName(c?.name);
    if(names.has(name))throw new Error("Duplicate collection");
    names.add(name);return {name,ids:cleanIds(c.ids)};
  });
  return {schema:1,favorites:cleanIds(input.favorites),collections};
}
export function mergeBackups(a,b) {
  a=validateBackup(a);b=validateBackup(b);
  const merged=new Map(a.collections.map(c=>[c.name,c.ids]));
  for(const c of b.collections)merged.set(c.name,[...new Set([...(merged.get(c.name)||[]),...c.ids])]);
  return validateBackup({schema:1,favorites:[...new Set([...a.favorites,...b.favorites])],collections:[...merged].map(([name,ids])=>({name,ids}))});
}
