function verify(){
const abs=x=>x<0n?-x:x, max=(a,b)=>a>b?a:b;const matmul=(a,b)=>[a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]];const norm=a=>max(abs(a[0])+abs(a[1]),abs(a[2])+abs(a[3]));
let cases=0,nodes=0;let seed=42;
function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
for(let trial=0;trial<100;trial++){
const g=8+rand(5),rules=[0,1];for(let i=2;i<g;i++)rules.push([rand(i),rand(i)]);
const exact=[];let K=1n;for(const r of rules){let x=typeof r==="number"?{a:r===0?[6n,1n,0n,6n]:[6n,0n,-1n,6n],d:6n}:{a:matmul(exact[r[0]].a,exact[r[1]].a),d:exact[r[0]].d*exact[r[1]].d};exact.push(x);K=max(K,(norm(x.a)+x.d-1n)/x.d)}
let k=0;while((1n<<BigInt(k))<K)k++;const p=(k+2)*(g+1)+8,Q=1n<<BigInt(p),approx=[];
for(let i=0;i<g;i++){const r=rules[i];let x=typeof r==="number"?exact[i].a.map(v=>v*Q/6n):matmul(approx[r[0]],approx[r[1]]).map(v=>v/Q);approx.push(x);const e=exact[i],err=norm(x.map((v,j)=>v*e.d-e.a[j]*Q));if(err*24n>=Q*e.d)throw Error("bound");nodes++}cases++}
return {cases,nodes,failures:0,seed:42,scope:"small synthetic grammars; exact node norms used to choose precision; not source hard instances"}}
console.log(JSON.stringify(verify(),null,2));
