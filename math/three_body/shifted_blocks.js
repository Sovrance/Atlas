// Exact development verifier; not a physical simulation.
function verify(){
const abs=x=>x<0n?-x:x;function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}function q(n,d=1n){if(d===0n)throw Error("zero denominator");if(d<0n){n=-n;d=-d}let g=gcd(n,d);return[n/g,d/g]}
const add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),le=(a,b)=>a[0]*b[1]<=b[0]*a[1],eq=(a,b)=>le(a,b)&&le(b,a),mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]);
function bounds(a,s,n,p,r){let k=0n,L=q(0n),U=q(0n),blocks=0;while(k<n){let d=a+k*s,m=1n+(p*d)/(r*s);if(m>n-k)m=n-k;L=add(L,q(m,d+(m-1n)*s));U=add(U,q(m,d));k+=m;blocks++}return{L,U,blocks}}
let cases=0;for(let a of [1n,2n,7n,19n])for(let s of [1n,3n,8n])for(let n of [0n,1n,2n,7n,32n,100n])for(let r of [2n,10n,100n]){let b=q(3n),aa=a,sum=q(0n);for(let k=0n;k<n;k++){b=add(add(b,q(1n,aa)),q(s));aa+=s;sum=add(sum,q(1n,a+k*s))}if(aa!==a+n*s||!eq(b,add(q(3n+n*s),sum)))throw Error("endpoint");let {L,U}=bounds(a,s,n,1n,r);if(!le(L,sum)||!le(sum,U)||!le(U,mul(L,q(r+1n,r))))throw Error("certificate");cases++}
let counts=[];for(let n of [100n,1000n,10000n,1000000n]){let x=bounds(2n,1n,n,1n,10n);counts.push({n:String(n),blocks:x.blocks})}return{cases,failures:0,relative_width:"1/10 for block-count examples",counts}}
console.log(JSON.stringify(verify(),null,2));
