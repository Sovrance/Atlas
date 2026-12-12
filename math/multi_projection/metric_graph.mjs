// Exact metric star graph secular polynomial and independent subdivision identity.
function metricGraph(){
 const assert=(v,m)=>{if(!v)throw Error(m)};
 const add=(a,b)=>Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]||0n)+(b[i]||0n));
 const scale=(a,k)=>a.map(x=>x*k),mul=(a,b)=>{const r=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)r[i+j]+=a[i]*b[j];return r;};
 const evalp=(a,t)=>a.reduceRight((s,v)=>s*t+v,0n);
 const T=[[1n],[0n,1n]],U=[[1n],[0n,2n]];for(let i=2;i<=4;i++){T.push(add(mul([0n,2n],T[i-1]),scale(T[i-2],-1n)));U.push(add(mul([0n,2n],U[i-1]),scale(U[i-2],-1n)));}
 function det(A){A=A.map(r=>r.slice());let prev=1n,s=1n;for(let k=0;k<A.length-1;k++){let j=k;while(j<A.length&&A[j][k]===0n)j++;if(j===A.length)return 0n;if(j!==k){[A[k],A[j]]=[A[j],A[k]];s=-s;}const p=A[k][k];for(let i=k+1;i<A.length;i++)for(let h=k+1;h<A.length;h++){let v=p*A[i][h]-A[i][k]*A[k][h];assert(v%prev===0n,"Bareiss exact");A[i][h]=v/prev;}for(let i=k+1;i<A.length;i++)A[i][k]=0n;prev=p;}return s*A[A.length-1][A.length-1];}
 const cases=[
  {lengths:[1,1,1],factors:[[0n,0n,3n]],roots:[{cos:"0",multiplicity:2}]},
  {lengths:[1,1,2],factors:[[0n,1n],[-1n,0n,3n]],constant:2n,roots:[{cos:"+1/sqrt(3)",multiplicity:1},{cos:"0",multiplicity:1},{cos:"-1/sqrt(3)",multiplicity:1}]},
  {lengths:[1,2,2],factors:[[-1n,0n,2n],[-1n,0n,6n]],roots:[{cos:"+1/sqrt(2)",multiplicity:1},{cos:"+1/sqrt(6)",multiplicity:1},{cos:"-1/sqrt(6)",multiplicity:1},{cos:"-1/sqrt(2)",multiplicity:1}]},
  {lengths:[1,1,3],factors:[[0n,0n,1n],[-7n,0n,12n]],roots:[{cos:"+sqrt(7/12)",multiplicity:1},{cos:"0",multiplicity:2},{cos:"-sqrt(7/12)",multiplicity:1}]}
 ];
 const results=[];
 for(const item of cases){
  const l=item.lengths;let n=1,edges=[];for(const length of l){let v=0;for(let i=0;i<length;i++){edges.push([v,n]);v=n++;}}
  const A=Array.from({length:n},()=>Array(n).fill(0n));for(const [i,j] of edges)A[i][j]=A[j][i]=1n;
  const deg=A.map(r=>r.reduce((s,v)=>s+v,0n));
  let p=[0n];for(let i=0;i<l.length;i++){let term=U[l[i]-1];for(let j=0;j<l.length;j++)if(j!==i)term=mul(term,T[l[j]]);p=add(p,term);}
  const factored=scale(item.factors.reduce(mul,[1n]),item.constant||1n);
  assert(p.length===factored.length&&p.every((v,i)=>v===factored[i]),"factorization");
  // det(tD-A) = constant * (t^2-1)*p(t), as polynomial identity
  const q=mul([-1n,0n,1n],p),lead=deg.reduce((s,v)=>s*v,1n);
  assert(q.length===n+1&&lead%q[n]===0n,"degree/leading");
  const k=lead/q[n];for(let i=0;i<=n;i++){const t=BigInt(i-2);assert(det(A.map((r,i)=>r.map((v,j)=>(i===j?t*deg[i]:0n)-v)))===k*evalp(q,t),"independent secular identity");}
  assert(item.roots.reduce((s,r)=>s+r.multiplicity,0)===n-2,"multiplicities");
  results.push({lengths:l,subdivided_vertices:n,secular_coefficients_ascending:p.map(String),determinant_factor:String(k),roots:item.roots,interior_wavenumber_count:n-2,endpoints:{zero_multiplicity:1,pi_multiplicity:1}});
 }
 return {scope:"exact ideal Kirchhoff/Neumann star graphs with integer lengths; dimensionless k in [0,pi]; no physical measurements",prediction:"k = arccos(cos root); no fitted frequencies; energy proportional to k^2",results,status:"PASS"};
}
console.log(JSON.stringify(metricGraph(),null,2));
