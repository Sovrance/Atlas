"use strict";
function verifyBound() {
  // Synthetic geometry only. Unit initial pair separation, grid denominator 64.
  // All shifts have Euclidean norm <=1/16, matching h <= r/(16V).
  let seed=32415; const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed;};
  const sq=v=>v.reduce((s,x)=>s+x*x,0n);
  const sub=(a,b)=>a.map((x,i)=>x-b[i]);
  const units=64n; let fixtures=0, left=0,right=0, failures=0;
  for(const dim of [2,3]) for(let i=0;i<6000;i++){
    const a=Array(dim).fill(0n), b=[units,...Array(dim-1).fill(0n)];
    const c=Array.from({length:dim},()=>BigInt(Number(rand()%321)-128));
    if(sq(sub(c,a))===0n||sq(sub(c,b))===0n)continue;
    // Choose singleton side of a gap >= half the initial pair separation.
    const target=c[0]>=32n?0:1, direction=target===0?1n:-1n;
    // For c >= 32, singleton a has both points to its right; otherwise b has both to left.
    const orig=[a,b,c];
    const perturb=()=>{for(;;){let d=Array.from({length:dim},()=>BigInt(Number(rand()%9)-4));if(sq(d)<=16n)return d;}};
    const displaced=orig.map(o=>{const d=perturb();return o.map((x,j)=>x+d[j]);});
    const near=sub(displaced[1-target],displaced[target]), other=sub(displaced[2],displaced[target]);
    const proj=direction*near[0], projOther=direction*other[0], norm2=sq(near);
    const ok=proj>=56n && projOther>=24n && norm2<=72n*72n &&
        4n*proj*proj*units**4n>=norm2**3n;
    fixtures++;if(target===0)left++;else right++;if(!ok)failures++;
  }
  // Check the no-integration approximate distance inequality on synthetic
  // scalar positive distance pairs with |D-d0|<=2VT and both >= rho.
  let distanceFixtures=0;
  for(let rho=1n;rho<=8n;rho++)for(let w=1n;w<=12n;w++)for(let d0=rho;d0<=32n;d0++)for(let d=rho;d<=32n;d++){
    if(d-d0>w||d0-d>w)continue;
    // rational factor 2(1+w/rho); y is between d0 and 2d0
    for(const y of [d0,2n*d0]){
      if(y*rho>2n*(rho+w)*d || d*rho>2n*(rho+w)*y)failures++;
      distanceFixtures++;
    }
  }
  // Exact constants in projected-force estimate and two integration branches.
  if(2n*7n*64n<9n**3n)failures++; // 2*(7/8)/(9/8)^3 >= 1
  return {seed:32415,geometry_fixtures:fixtures,singleton_left:left,singleton_right:right,coarse_distance_fixtures:distanceFixtures,failures,scope:"synthetic exact integer geometry and arithmetic; no integrated trajectories or source PIVP execution"};
}
const result=verifyBound(); console.log(JSON.stringify(result,null,2)); if(result.failures)process.exitCode=1;
