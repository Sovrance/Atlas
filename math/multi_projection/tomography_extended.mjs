// Independent connected-extension enumeration and determinant signatures.
function extended(){
 const check=(x,m)=>{if(!x)throw Error(m)};
 const permutations=a=>a.length?a.flatMap((x,i)=>permutations(a.filter((_,j)=>j!==i)).map(p=>[x,...p])):[[]];
 const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 function det(A){A=A.map(r=>r.slice());let s=1n,prev=1n;for(let k=0;k<A.length-1;k++){let j=k;while(j<A.length&&!A[j][k])j++;if(j===A.length)return 0n;if(j!==k){[A[k],A[j]]=[A[j],A[k]];s=-s;}const p=A[k][k];for(let i=k+1;i<A.length;i++)for(let h=k+1;h<A.length;h++){let v=A[i][h]*p-A[i][k]*A[k][h];check(v%prev===0n,"det division");A[i][h]=v/prev;}for(let i=k+1;i<A.length;i++)A[i][k]=0n;prev=p;}return s*A[A.length-1][A.length-1];}
 const rows=[],collisions=[];let prev=[{edges:[]}];
 for(let n=1;n<=7;n++){
  const pairs=[],bit=Array.from({length:n},()=>Array(n).fill(0));for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){bit[i][j]=bit[j][i]=1<<pairs.length;pairs.push([i,j]);}
  const ps=permutations(Array.from({length:n},(_,i)=>i));const seen=new Uint8Array(1<<pairs.length),records=[];let labeled=0;
  const candidates=n===1?[0]:prev.flatMap(r=>{let base=0;for(const [a,b] of r.edges)base|=bit[a][b];return Array.from({length:(1<<(n-1))-1},(_,i)=>{let m=base;for(let j=0;j<n-1;j++)if((i+1)&(1<<j))m|=bit[j][n-1];return m;});});
  function sig(m){const edges=pairs.filter(([i,j])=>m&bit[i][j]), g=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>j).filter(j=>m&bit[i][j])),deg=g.map(r=>r.length);
   const A=g.map((r,i)=>Array.from({length:n},(_,j)=>r.includes(j)?1n:0n));
   // Characteristic polynomial and Bass numerator: enough distinct integer evaluations.
   const a=Array.from({length:n+1},(_,t)=>det(A.map((row,i)=>row.map((v,j)=>(i===j?BigInt(t):0n)-v))).toString());
   const b=Array.from({length:2*n+1},(_,t)=>{const u=BigInt(t);return det(A.map((row,i)=>row.map((v,j)=>(i===j?1n+u*u*BigInt(deg[i]-1):0n)-u*v))).toString();});
   const root=[];for(let i=0;i<n;i++){let v=A.map((_,j)=>i===j?1n:0n),d=[];for(let k=1;k<=n;k++){v=A.map(row=>row.reduce((s,x,j)=>s+x*v[j],0n));d.push(String(v[i]));}root.push(d.join(","));}root.sort();
   let diam=0,k4=0;for(let i=0;i<n;i++){const q=[i],d=Array(n).fill(-1);d[i]=0;for(const v of q)for(const w of g[v])if(d[w]<0){d[w]=d[v]+1;q.push(w);}check(q.length===n,"connected");diam=Math.max(diam,...d);}
   for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let k=j+1;k<n;k++)for(let h=k+1;h<n;h++)if([[i,j],[i,k],[i,h],[j,k],[j,h],[k,h]].every(([v,w])=>A[v][w]===1n))k4++;
   return {mask:m,edges,a,b,deg:deg.sort((x,y)=>x-y),root,diam,k4};
  }
  for(const candidate of candidates){if(seen[candidate])continue;const es=pairs.filter(([i,j])=>candidate&bit[i][j]),orb=new Set();for(const p of ps){let m=0;for(const [i,j] of es)m|=bit[p[i]][p[j]];orb.add(m);}let min=Infinity;for(const m of orb){check(!seen[m],"orbit overlap");seen[m]=1;min=Math.min(min,m);}labeled+=orb.size;records.push(sig(min));}
  const summaries={};for(const [name,key] of [["adjacency",r=>r.a],["plus_bass",r=>[r.a,r.b]],["plus_degree",r=>[r.a,r.b,r.deg]],["plus_rooted",r=>[r.a,r.b,r.deg,r.root]]]){
    const groups=new Map();for(const r of records){const k=JSON.stringify(key(r));if(!groups.has(k))groups.set(k,[]);groups.get(k).push(r);}
    let unique=0,diamForced=0,k4Forced=0;for(const g of groups.values()){if(g.length===1)unique++;else collisions.push({n,stage:name,masks:g.map(r=>r.mask),diameters:g.map(r=>r.diam),four_cliques:g.map(r=>r.k4)});if(new Set(g.map(r=>r.diam)).size===1)diamForced+=g.length;if(new Set(g.map(r=>r.k4)).size===1)k4Forced+=g.length;}
    summaries[name]={classes:groups.size,unique,ambiguous:records.length-unique,diameter_forced:diamForced,k4_forced:k4Forced};
  }
  rows.push({n,labeled,unlabeled:records.length,stages:summaries});prev=records;
 }
 check(eq(rows.map(r=>r.unlabeled),[1,1,2,6,21,112,853]),"unlabeled counts");check(eq(rows.map(r=>r.labeled),[1,1,4,38,728,26704,1866256]),"labeled counts");
 return {scope:"exact exploratory enumeration of connected simple graphs through seven vertices; no universal uniqueness",method:"connected vertex extension, permutation orbits, exact characteristic and Bass polynomial evaluations",rows,collisions,status:"PASS"};
}
console.log(JSON.stringify(extended(),null,2));
