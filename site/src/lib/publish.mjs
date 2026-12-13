const keys=['category','status','crdt','license','sort'];
export function readFilters(query,choices){
  const p=new URLSearchParams(query),out={};
  const q=(p.get('q')||'').trim().slice(0,300);if(q)out.q=q;
  for(const key of keys){const v=p.get(key);if(v&&choices[key]?.includes(v))out[key]=v;}
  return out;
}
export function filterParams(state,choices){
  const out=new URLSearchParams();const q=String(state.q||'').trim().slice(0,300);if(q)out.set('q',q);
  for(const key of keys){const v=state[key];if(v&&choices[key]?.includes(v)&&!(key==='sort'&&v==='name'))out.set(key,v);}
  return out;
}
export function csvCell(value){let s=String(value??'');if(/^[\s\uFEFF]*[=+@-]/.test(s)||/^[\t\r\n]/.test(s))s="'"+s;return '"'+s.replace(/"/g,'""')+'"';}
export const csvHeader=['id','name','category','description','license','crdt','sync','status','url','source','last_activity'];
export function csvCatalogue(entries,categories,lang){
  const rows=entries.map(e=>[e.id,e.name,categories.find(c=>c.id===e.category)?.[lang]||e.category,e.description[lang],e.license,e.crdt,e.sync[lang],e.status,e.url,e.source,e.github?.pushed_at||'']);
  return '\uFEFF'+[csvHeader,...rows].map(row=>row.map(csvCell).join(',')).join('\r\n');
}
