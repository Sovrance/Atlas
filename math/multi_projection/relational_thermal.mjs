// Exact rational finite thermal and entanglement counterexample.
function relational(){
 const check=(x,m)=>{if(!x)throw Error(m)};
 // Four qubits. Projector P = vv^T/s, v has integer amplitudes.
 // q=1/16, rho=(I+15P)/31; all entries represented over denominator 124.
 const ghz=Array.from({length:16},(_,i)=>[0,15].includes(i)?1n:0n);
 const bells=Array.from({length:16},(_,i)=>[0,3,12,15].includes(i)?1n:0n);
 const den=124n;
 function partial(A,keep){
   const dim=1<<keep.length, rest=[0,1,2,3].filter(i=>!keep.includes(i));
   const put=(u,v)=>keep.reduce((x,k,j)=>x|(((u>>(keep.length-1-j))&1)<<(3-k)),0)|rest.reduce((x,k,j)=>x|(((v>>(rest.length-1-j))&1)<<(3-k)),0);
   return Array.from({length:dim},(_,i)=>Array.from({length:dim},(_,j)=>Array.from({length:1<<rest.length},(_,k)=>A[put(i,k)][put(j,k)]).reduce((s,x)=>s+x,0n)));
 }
 const trace=A=>A.reduce((s,r,i)=>s+r[i],0n), sq=A=>A.reduce((s,r)=>s+r.reduce((t,v)=>t+v*v,0n),0n);
 const string=A=>A.map(r=>r.map(String));
 function data(v){
  const n=v.reduce((s,x)=>s+x*x,0n);check(4n%n===0n,"projector scale");
  const P=v.map(a=>v.map(b=>4n*a*b/n));
  for(let i=0;i<16;i++)for(let j=0;j<16;j++)check(P[i].reduce((s,w,k)=>s+w*P[k][j],0n)===4n*P[i][j],"projector identity");
  check(trace(P)===4n,"rank-one trace");
  const rho=P.map((r,i)=>r.map((x,j)=>15n*x+(i===j?4n:0n)));
  check(trace(rho)===den,"normalized Gibbs state");
  const singles=[0,1,2,3].map(i=>partial(rho,[i]));for(const a of singles)check(a[0][0]===62n&&a[1][1]===62n&&a[0][1]===0n&&a[1][0]===0n,"local thermal marginal");
  const pair=partial(rho,[0,1]),pt=pair.map((r,i)=>r.map((_,j)=>pair[(i&2)|(j&1)][(j&2)|(i&1)]));
  check(trace(pair)===den,"pair trace");
  const witness=[0n,1n,-1n,0n],expect=witness.reduce((s,x,i)=>s+x*pt[i].reduce((t,y,j)=>t+y*witness[j],0n),0n);
  const zz=pair.reduce((s,r,i)=>s+r[i]*([0,3].includes(i)?1n:-1n),0n);
  return {global_thermal_purity_numerator:String(sq(rho)),pair_numerator:string(pair),partial_transpose_numerator:string(pt),pair_purity_numerator:String(sq(pair)),partial_transpose_antisymmetric_expectation_numerator:String(expect),expectation_denominator:String(2n*den),zz_numerator:String(zz),single_qubit_marginals:"I/2"};
 }
 const a=data(ghz),b=data(bells);
 check(a.global_thermal_purity_numerator===b.global_thermal_purity_numerator,"same global purity");
 check(a.partial_transpose_numerator.every((r,i)=>r.every((v,j)=>i===j?BigInt(v)>=0n:v==="0")),"GHZ reduced state separable diagonal");
 check(BigInt(b.partial_transpose_antisymmetric_expectation_numerator)===-28n,"Bell pair PPT witness");
 check(a.pair_purity_numerator!==b.pair_purity_numerator,"different reduced purity");
 check(a.zz_numerator===b.zz_numerator,"one correlation also insufficient");
 return {scope:"exact finite four-qubit ideal thermal models, no empirical claim",hamiltonian:"H=I-P, P rank-one ground projector",energy_spectrum:{0:1,1:15},partition_function:"1+15 exp(-beta)",q:"1/16",matrix_denominator:String(den),purity_denominator:String(den*den),GHZ:a,two_Bell_pairs:b,status:"PASS"};
}
console.log(JSON.stringify(relational(),null,2));
