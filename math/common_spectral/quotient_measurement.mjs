/* CSO v0.9: exact finite quotient, synthetic phase readout, moment-count collision. */
function run() {
  const eq=(a,b,msg)=>{if(a!==b)throw Error(msg+": "+String(a)+" != "+String(b))};
  const gcd=(a,b)=>b?gcd(b,a%b):a;
  const divs=n=>Array.from({length:n},(_,i)=>i+1).filter(d=>n%d===0);
  const primes=n=>{let ps=[];for(let p=2;p<=n;p++)if(n%p===0){ps.push(p);while(n%p===0)n/=p}return ps};
  const mobius=n=>{const ps=primes(n);return ps.some(p=>n%(p*p)===0)?0:ps.length%2?-1:1};
  const phi=n=>Array.from({length:n},(_,i)=>i).filter(i=>gcd(i,n)===1).length;
  const conv=(a,b)=>{const n=a.length,out=Array(n).fill(0n);for(let i=0;i<n;i++)if(a[i])for(let j=0;j<n;j++)if(b[j])out[(i+j)%n]+=a[i]*b[j];return out};
  const unit=n=>Array.from({length:n},(_,i)=>i===0?1n:0n);
  function projector(n,ps=primes(n)){
    let a=unit(n),den=1n;
    for(const p of ps){const d=n/p,b=Array(n).fill(0n);b[0]=BigInt(p);for(let j=0;j<p;j++)b[j*d]-=1n;a=conv(a,b);den*=BigInt(p)}
    return [a,den];
  }
  const tr=(a,den,k)=>{const n=a.length,v=BigInt(n)*a[(n-k%n)%n];eq(v%den,0n,"integer trace");return v/den};
  const trim=a=>{while(a.length&&a.at(-1)===0n)a.pop();return a};
  function divide(a,b){a=trim(a.slice());const q=Array(Math.max(0,a.length-b.length+1)).fill(0n);while(a.length>=b.length){const k=a.length-b.length,c=a.at(-1);eq(b.at(-1),1n,"monic");q[k]=c;for(let i=0;i<b.length;i++)a[i+k]-=c*b[i];trim(a)}return [trim(q),a]}
  const cache=new Map();
  function cyclo(n){if(cache.has(n))return cache.get(n);let a=Array(n+1).fill(0n);a[0]=-1n;a[n]=1n;for(const d of divs(n))if(d<n){const [q,r]=divide(a,cyclo(d));eq(r.length,0,"cyclotomic divide");a=q}cache.set(n,a);return a}
  function companionTraces(n){
    const f=cyclo(n),r=f.length-1,cs=Array.from({length:r},(_,j)=>Array.from({length:r},(_,i)=>i===j?1n:0n));
    const traces=[];
    for(let k=0;k<n;k++){
      traces.push(cs.reduce((s,c,j)=>s+c[j],0n));
      for(let j=0;j<r;j++){const c=cs[j],h=c[r-1];cs[j]=Array.from({length:r},(_,i)=>(i?c[i-1]:0n)-h*f[i]);}
    }return traces
  }
  const ns=[...Array.from({length:47},(_,i)=>i+2),60,72,84,90,120];
  let traceChecks=0,projectorChecks=0,annihilationChecks=0,rankChecks=0;
  const examples={};
  for(const n of ns){
    const [a,den]=projector(n),aa=conv(a,a);
    for(let i=0;i<n;i++){eq(aa[i],den*a[i],"idempotence");eq(a[i],a[(n-i)%n],"selfadjoint");projectorChecks+=2}
    eq(tr(a,den,0),BigInt(phi(n)),"rank");rankChecks++;
    for(const d of divs(n))if(d<n){
      // periodic lift of one residue class; shifts generate every other lift
      const b=Array.from({length:n},(_,i)=>i%d===0?1n:0n);
      for(const v of conv(a,b)){eq(v,0n,"periodic lift annihilation");annihilationChecks++}
    }
    const c=companionTraces(n),all=[];
    for(let k=0;k<n;k++){
      const fixed=divs(n).filter(d=>k%d===0).reduce((s,d)=>s+BigInt(d*mobius(n/d)),0n);
      const t=tr(a,den,k);eq(t,fixed,"fixed trace");eq(t,c[k],"companion trace");traceChecks+=2;all.push(Number(t))
    }
    if([6,12,30].includes(n))examples[n]={rank:phi(n),traces:all}
  }
  const [bad,bd]=projector(12,[2]);eq(tr(bad,bd,0),6n,"incomplete removal");
  const [good,gd]=projector(12);eq(tr(good,gd,0),4n,"full removal");
  const ordinary=Array.from({length:12},(_,k)=>k===0?12:0);
  eq(tr(good,gd,1),0n,"quotient trace at 1");
  // Same mixed state, two opposite system eigenphases; units are /16 probabilities.
  // direct ancilla path probabilities: each conditional eigenstate yields (1 +/- Re(z))/2.
  const phases=[[1,0],[0,1],[-1,0],[0,-1]];
  const measurements=[];
  for(const [x,y] of phases){
    const xp=3*(1+x)+(1-x),yp=3*(1+y)+(1-y); // denominator 8
    eq(xp,4+2*x,"X plus");eq(yp,4+2*y,"Y plus");
    eq(x*x+y*y,1,"unit phase");
    measurements.push({phase:[x,y],pXplus:`${xp}/8`,pYplus:`${yp}/8`,abs_trace_squared:"1/4"})
  }
  // exact finite moment nonidentifiability: weights in units of 1/8.
  const measures=[[[ -1,4],[1,4]],[[-2,1],[0,6],[2,1]]];
  const moments=measures.map(m=>[0,1,2,3,4].map(k=>m.reduce((s,[x,w])=>s+w*x**k,0)));
  for(let k=0;k<=2;k++)eq(moments[0][k],moments[1][k],"moment collision");
  eq(moments[0][4],8,"fourth moment A");eq(moments[1][4],32,"fourth moment B");
  const supportCounts=measures.map(m=>m.filter(([x])=>2*Math.abs(x)<1).length);
  eq(supportCounts[0],0,"count A");eq(supportCounts[1],1,"count B");
  return {scope:"finite exact regression; no adelic limit, real physical data or L-zero certification",moduli:ns.length,traceChecks,projectorChecks,annihilationChecks,rankChecks,examples,controls:{incompleteRemovalRank:6,correctRank:4,ordinaryTrace:ordinary},measurement:{phaseCases:measurements,reference:"fixed ancilla relative phase; synthetic model"},momentCollision:{momentsNumeratorOver8:moments,supportCountsInMinusHalfToHalf:supportCounts},zeroTargetsUsed:0,physicalBridge:"MATHEMATICAL_MODEL_ONLY",rhProofClaim:false}
}
console.log(JSON.stringify(run(),null,2));
