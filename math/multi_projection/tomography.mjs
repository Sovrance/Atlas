// MPR-02b exploratory exhaustive finite graph tomography.
function tomography(){
const check=(v,m)=>{if(!v)throw Error(m)};
const perm=(a)=>a.length===0?[[]]:a.flatMap((v,i)=>perm(a.filter((_,j)=>i!==j)).map(p=>[v,...p]));
const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
const rows=[], coll=[];
for(let n=1;n<=6;n++){
 const pairs=[];const bit=Array.from({length:n},()=>Array(n).fill(0));for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){bit[i][j]=bit[j][i]=1<<pairs.length;pairs.push([i,j]);}
 const all=1<<pairs.length, seen=new Uint8Array(all), perms=perm(Array.from({length:n},(_,i)=>i)), records=[];let labeled=0;
 const graph=m=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>j).filter(j=>m&bit[i][j]));
 const connected=g=>{let s=new Set([0]);for(const v of s)for(const u of g[v])s.add(u);return s.size===n;};
 function traces(next,L,root=false){
  const tr=Array(L).fill(0n), diag=[];
  for(let i=0;i<next.length;i++){let v=next.map((_,j)=>i===j?1n:0n),d=[];for(let k=0;k<L;k++){const w=next.map(()=>0n);for(let j=0;j<v.length;j++)if(v[j])for(const h of next[j])w[h]+=v[j];v=w;tr[k]+=v[i];d.push(String(v[i]));}diag.push(d.join(","));}
  return {trace:tr.map(String),rooted:root?diag.sort():[]};
 }
 function motifs(g){let k4=0;for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)for(let c=b+1;c<n;c++)for(let d=c+1;d<n;d++)if([[a,b],[a,c],[a,d],[b,c],[b,d],[c,d]].every(([i,j])=>g[i].includes(j)))k4++;return k4;}
 function diameter(g){let max=0;for(let i=0;i<n;i++){const q=[i],d=Array(n).fill(-1);d[i]=0;for(const v of q)for(const u of g[v])if(d[u]<0){d[u]=d[v]+1;q.push(u);}max=Math.max(max,...d);}return max;}
 function signature(g){const a=traces(g,n,true), edges=g.flatMap((ns,i)=>ns.map(j=>[i,j]));const nb=edges.map(([i,j])=>edges.flatMap(([u,v],k)=>u===j&&v!==i?[k]:[]));const b=traces(nb,edges.length);return {a:a.trace,b:[edges.length,...b.trace],degrees:g.map(x=>x.length).sort((a,b)=>a-b),rooted:a.rooted,k4:motifs(g),diameter:diameter(g)};}
 for(let m=0;m<all;m++){if(seen[m])continue;const g=graph(m);if(!connected(g))continue;
  const es=pairs.filter(([i,j])=>m&bit[i][j]),orbit=new Set();
  for(const p of perms){let v=0;for(const [i,j] of es)v|=bit[p[i]][p[j]];orbit.add(v);}
  check(Math.min(...orbit)===m,"canonical representative");for(const v of orbit){check(!seen[v],"orbit overlap");seen[v]=1;}labeled+=orbit.size;
  const sig=signature(g);const reversed=g.map((_,i)=>g[n-1-i].map(j=>n-1-j));check(same(sig,signature(reversed)),"relabel invariant");
  records.push({mask:m,orbit_size:orbit.size, ...sig});
 }
 let brute=0;for(let m=0;m<all;m++)if(connected(graph(m)))brute++;
 check(brute===labeled,"connected coverage");
 const stages=[["adjacency",r=>[r.a]],["plus_nonbacktracking",r=>[r.a,r.b]],["plus_degree",r=>[r.a,r.b,r.degrees]],["plus_rooted",r=>[r.a,r.b,r.degrees,r.rooted]]];
 const summaries={};for(const [name,key] of stages){const buckets=new Map();for(const r of records){const k=JSON.stringify(key(r));if(!buckets.has(k))buckets.set(k,[]);buckets.get(k).push(r);}
  let unique=0,amb=0,max=0,diamForced=0,cliqueForced=0;
  for(const group of buckets.values()){if(group.length===1)unique++;else {amb+=group.length;coll.push({n,stage:name,masks:group.map(r=>r.mask),diameters:group.map(r=>r.diameter),k4:group.map(r=>r.k4)});}
  max=Math.max(max,group.length);if(new Set(group.map(r=>r.diameter)).size===1)diamForced+=group.length;if(new Set(group.map(r=>r.k4)).size===1)cliqueForced+=group.length;}
  summaries[name]={classes:buckets.size,unique_objects:unique,ambiguous_objects:amb,max_candidates:max,diameter_forced_within_universe:diamForced,k4_forced_within_universe:cliqueForced};}
 rows.push({n,labeled_connected:labeled,unlabeled_connected:records.length,stages:summaries});
}
check(same(rows.map(r=>r.unlabeled_connected),[1,1,2,6,21,112]),"known counts");
check(same(rows.map(r=>r.labeled_connected),[1,1,4,38,728,26704]),"known labeled counts");
return {scope:"E0 exhaustive exploratory universe, not blind confirmation or theorem beyond n<=6",conventions:"simple connected undirected graphs, n known; integer traces through matrix order; exact permutation orbits; masks lexicographic edge pairs",rows,collisions:coll,status:"PASS"};
}
console.log(JSON.stringify(tomography(),null,2));
