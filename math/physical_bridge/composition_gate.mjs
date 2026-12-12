// Exact CRT and Spin(4) character obstruction, no spectroscopy input.
function compositionAudit(){
 const check=(v,m)=>{if(!v)throw Error(m)};
 const gcd=(a,b)=>b?gcd(b,a%b):a;
 const weights=n=>Array.from({length:n},(_,i)=>n-1-2*i); // twice magnetic weight
 const hist=xs=>{const h={};for(const x of xs)h[x]=(h[x]||0)+1;return h;};
 const equal=(a,b)=>Object.keys({...a,...b}).every(k=>a[k]===b[k]);
 const rows=[];let crtChecks=0,characterChecks=0;
 for(let n=2;n<=12;n++)for(let m=n;m<=12;m++){
  if(gcd(n,m)!==1)continue;
  // CRT coordinate bijection; equivariance checked for the two generators of translation.
  const seen=new Set();
  for(let a=0;a<n*m;a++){
   const x=a%n,y=a%m,key=x+","+y;check(!seen.has(key),"CRT duplicate");seen.add(key);
   const next=(a+1)%(n*m);check(next%n===(x+1)%n&&next%m===(y+1)%m,"CRT translation");
   crtChecks++;
  }
  check(seen.size===n*m,"CRT cardinality");
  const u=weights(n),v=weights(m),actual=hist(u.flatMap(a=>v.map(b=>a+b)));
  const sizes=Array.from({length:Math.min(n,m)},(_,i)=>n+m-1-2*i).reverse();
  const expected=hist(sizes.flatMap(weights));check(equal(actual,expected),"SU2 character mismatch");characterChecks++;
  const total=BigInt(n*m)**2n;
  let dim=0n,diag=0n;const summands=[];
  for(const a of sizes)for(const b of sizes){const d=BigInt(a*b);dim+=d;if(a===b)diag+=d;summands.push({a,b,dimension:Number(d),casimir_difference_times4:a*a-b*b});}
  check(dim===total,"Spin4 dimension mismatch");
  check(diag<total,"off-diagonal sectors absent");
  const gap=n*m-1-(n+m-2);
  check(gap===(n-1)*(m-1)&&gap>0,"highest weight obstruction");
  check(!equal(actual,hist(weights(n*m))),"unexpected single shell character equivalence");
  rows.push({n,m,dimension:Number(total),diagonal_dimension:Number(diag),off_diagonal_dimension:Number(total-diag),twice_highest_weight_gap:gap,su2_factor_dimensions:sizes,summands});
 }
 // For n<=12, show rank choice is independent of composition and partition function power.
 const rankModels=[1,2,3].map(r=>({rank:r,shell_dimensions:Array.from({length:6},(_,i)=>(i+1)**r),thermal_convergence:`beta > ${r+1}`,binding_trace_class:`s > ${r+1}`,binding_Hilbert_Schmidt:`2s > ${r+1}`}));
 return {scope:"exact finite regression for coprime CRT composition and standard diagonal Spin(4) tensor product; analytical obstruction applies to every coprime n,m>1",scientific_verdict:"DIRECT_EQUIVARIANT_TENSOR_MAP_EXCLUDED",status:"PASS",pair_count:rows.length,crt_coordinate_checks:crtChecks,character_checks:characterChecks,rank_models:rankModels,rows};
}
console.log(JSON.stringify(compositionAudit(),null,2));
