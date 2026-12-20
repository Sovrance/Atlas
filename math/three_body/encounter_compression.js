// Exact development check; no physical simulation.
function verify(){
const abs=x=>x<0n?-x:x;
function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
function q(n,d=1n){if(!d)throw Error("zero denominator");if(d<0n){n=-n;d=-d}let g=gcd(n,d);return [n/g,d/g]}
const add=(x,y)=>q(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),mul=(x,y)=>q(x[0]*y[0],x[1]*y[1]),div=(x,y)=>q(x[0]*y[1],x[1]*y[0]),eq=(x,y)=>x[0]===y[0]&&x[1]===y[1],one=q(1n),neg=q(-1n);
function direct(a,b,w){for(let c of w){if(c==="A")b=add(b,div(one,a));else a=add(a,div(neg,b));if(!a[0]||!b[0])return null}return [a,b]}
function compress(a,b,w){let z=mul(a,b),start=z,counts=new Map();for(let c of w){let next=add(z,c==="A"?one:neg);if(!next[0])return null;if(c==="B"){let k=z.join("/");let old=counts.get(k);counts.set(k,[z,(old?.[1]??0)+1])}z=next}for(let [v,n] of counts.values()){let factor=div(add(v,neg),v);for(let j=0;j<n;j++)a=mul(a,factor)}return [a,div(z,a)]}
let checked=0,excluded=0,loops=0;
for(let [a0,b0] of [[2n,3n],[4n,5n],[1n,2n],[-2n,3n]])for(let n=0;n<=8;n++)for(let i=0;i<2**n;i++){let w=Array.from({length:n},(_,j)=>(i>>j)&1?"A":"B").join(""),a=q(a0),b=q(b0),d=direct(a,b,w),c=compress(a,b,w);if(!d||!c){if(d||c)throw Error("domain mismatch");excluded++;continue}if(!eq(d[0],c[0])||!eq(d[1],c[1]))throw Error("mismatch");checked++;if(w.split("A").length===w.split("B").length){if(!eq(mul(...d),mul(a,b)))throw Error("loop mismatch");loops++}}
let ab=direct(q(2n),q(3n),"AB"),ba=direct(q(2n),q(3n),"BA");
let shiftProduct=([a,b])=>mul(add(a,one),add(b,one)).join("/");
let result={checked,excluded,closed_product_loops:loops,shift_after_AB:shiftProduct(ab),shift_after_BA:shiftProduct(ba)};
if(result.shift_after_AB!=="171/14"||result.shift_after_BA!=="184/15")throw Error("shift check");
return result}
console.log(JSON.stringify(verify(),null,2));
