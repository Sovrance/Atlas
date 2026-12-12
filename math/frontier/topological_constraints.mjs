/* FRONTIER: exact finite Abelian topological response and magnetic-translation constraints. See frontier checkpoint for scope. */
function run(){
const ok=(v,m)=>{if(!v)throw Error(m)};
const mod=(a,n)=>((a%n)+n)%n;
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
function data(a,b,d){
 const det=a*d-b*b,D=Math.abs(det),s=Math.sign(det),M=2*D;
 const adj=[s*d,-s*b,s*a];
 const dot=(v,w)=>adj[0]*v[0]*w[0]+adj[1]*(v[0]*w[1]+v[1]*w[0])+adj[2]*v[1]*w[1];
 const key=v=>[mod(adj[0]*v[0]+adj[1]*v[1],D),mod(adj[1]*v[0]+adj[2]*v[1],D)].join(",");
 const rep=[[0,0]],seen=new Set([key(rep[0])]);
 for(let i=0;i<rep.length;i++)for(const e of [[1,0],[0,1]]){
 const w=rep[i].map((x,j)=>x+e[j]),k=key(w);if(!seen.has(k)){seen.add(k);rep.push(w)}
 }
 ok(rep.length===D,"quotient order"); 
 return {D,M,rep,dot,key,q:v=>mod(dot(v,v),M),charge:(t,v)=>mod(dot(t,v),D)};
}
function hist(n,values){const a=Array(n).fill(0);for(const v of values)a[mod(v,n)]++;return a}
let matrices=0,sectors=0,shiftChecks=0,characterChecks=0,nondegChecks=0,representativeChecks=0;
for(let a=-4;a<=4;a+=2)for(let d=-4;d<=4;d+=2)for(let b=-3;b<=3;b++){
 const D=Math.abs(a*d-b*b);if(!D||D>24)continue;
 const z=data(a,b,d);matrices++;sectors+=D;
 const {rep,M,q,charge,dot,key}=z;
 const base=hist(M,rep.map(q));
 const chars=new Set();
 for(const t of rep){
 const h=hist(M,rep.map(v=>q(v)+2*charge(t,v)));
 const shifted=hist(M,rep.map(v=>q(v)-q(t)));
 ok(eq(h,shifted),"charged Gauss shift");shiftChecks++;
 const ch=rep.map(v=>charge(t,v));const id=ch.join(",");
 ok(!chars.has(id),"nondegenerate pairing");chars.add(id);nondegChecks++;
 for(const v of rep){
 const w=[v[0]+a,v[1]+b],u=[v[0]+b,v[1]+d];
 ok(key(v)===key(w)&&key(v)===key(u)&&q(v)===q(w)&&q(v)===q(u)&&charge(t,v)===charge(t,w)&&charge(t,v)===charge(t,u),"representative invariant");representativeChecks+=2;
 ok(mod(q([t[0]+v[0],t[1]+v[1]])-q(t)-q(v),M)===mod(2*dot(t,v),M),"polarization");characterChecks++;
 }
 }
 ok(chars.size===D,"character completeness");
 ok(base.reduce((s,x)=>s+x,0)===D,"count");
}
// exact leading principal minors of E8 Cartan, arms lengths 1,2,4.
const E=Array.from({length:8},(_,i)=>Array.from({length:8},(_,j)=>i===j?2n:0n));
for(const [i,j] of [[0,1],[0,2],[2,3],[0,4],[4,5],[5,6],[6,7]])E[i][j]=E[j][i]=-1n;
function det(A){const B=A.map(r=>r.slice());let prev=1n,sign=1n;
 for(let i=0;i<B.length-1;i++){if(!B[i][i]){const j=B.findIndex((r,j)=>j>i&&r[i]);if(j<0)return 0n;[B[i],B[j]]=[B[j],B[i]];sign=-sign}
 const p=B[i][i];for(let j=i+1;j<B.length;j++)for(let k=i+1;k<B.length;k++){const v=p*B[j][k]-B[j][i]*B[i][k];ok(v%prev===0n,"Bareiss");B[j][k]=v/prev}
 for(let j=i+1;j<B.length;j++)B[j][i]=0n;prev=p}
 return sign*B.at(-1).at(-1)}
const minors=Array.from({length:8},(_,i)=>det(E.slice(0,i+1).map(r=>r.slice(0,i+1))));ok(minors.every(x=>x>0n)&&minors[7]===1n,"E8");
const tc=data(0,2,0),ds=data(2,0,-2);
const spins=z=>z.rep.map(z.q).sort((a,b)=>a-b);
ok(eq(spins(tc),[0,0,0,4]),"TC spin");
ok(eq(spins(ds),[0,0,2,6]),"DS spin");
const tcT=[0,1],dsT=[1,0];
ok(tc.rep.every(v=>tc.charge(tcT,v)===ds.charge(dsT,v)),"same charge map");
ok(tc.dot(tcT,tcT)===0&&ds.dot(dsT,dsT)===2,"response");
const U=data(0,1,0);ok(U.D===1&&U.dot([1,1],[1,1])===2,"BIQH");
// rho and background charge in units 1/(D*q), s0 in units 1/D,
// phi=p/q. Solve 2p k = q(rho-Q)-p s0 modulo q.
function solve(D,p,q,s,r,b){
 const x=r-b-p*s;if(x%D!==0)return [];
 const y=x/D;return Array.from({length:q/gcd(2*p,q)},(_,k)=>k).filter(k=>mod(2*p*k-y,q)===0)
}
let congruences=0;
for(let D=1;D<=8;D++)for(let q=1;q<=12;q++)for(let p=0;p<q;p++){
 if(gcd(p,q)!==1)continue;
 const period=q/gcd(2*p,q);
 for(let s=0;s<2*D;s++)for(let r=0;r<D*q;r++){
 const got=solve(D,p,q,s,r,0),brute=Array.from({length:q},(_,k)=>k).filter(k=>mod(p*(s+2*D*k)-r,D*q)===0);
 ok(eq(brute,Array.from({length:q},(_,k)=>k).filter(k=>got.includes(k%period))),"congruence");congruences++;
 }
}
const cases=[
 {model:"toric code",D:2,p:1,q:3,s:0,r:1,b:0},
 {model:"double semion",D:2,p:1,q:3,s:1,r:1,b:0},
 {model:"toric code; alternate background",D:2,p:1,q:3,s:0,r:1,b:3},
 {model:"double semion; flux quarter, vacuum background",D:2,p:1,q:4,s:1,r:1,b:0},
 {model:"double semion; flux quarter, charged background",D:2,p:1,q:4,s:1,r:1,b:4}
].map(o=>({...o,kResidues:solve(o.D,o.p,o.q,o.s,o.r,o.b),period:o.q/gcd(2*o.p,o.q)}));
ok(eq(cases.map(x=>x.kResidues),[[],[0],[1],[0],[1]]),"fixture");
return {scope:"exact finite mathematical development fixtures, not physical predictions or empirical tests",matrices,sectors,shiftChecks,nondegChecks,characterChecks,representativeChecks,congruences,e8LeadingMinors:minors.map(String),stacking:{neutralE8:{deltaC:8,deltaSigma:0},chargedHyperbolic:{deltaC:0,deltaSigma:2}},fixtures:{toricCode:{spinNumeratorsOver8:spins(tc),sigma:"0"},doubleSemion:{spinNumeratorsOver8:spins(ds),sigma:"1/2"},cases},scientificVerdict:"NONIDENTIFIABLE_NO_NEW_PREDICTION",targetMeasurementsUsed:0}
}
console.log(JSON.stringify(run(),null,2));
