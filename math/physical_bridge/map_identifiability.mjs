// Exact first bridge gate, no measured input.
function mapAudit(){
 const abs=x=>x<0n?-x:x;function gcd(a,b){while(b)[a,b]=[b,a%b];return abs(a);}
 const R=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero denominator");if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return [a/g,b/g];};
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),div=(a,b)=>R(a[0]*b[1],a[1]*b[0]),str=a=>a.join("/");
 const check=(x,m)=>{if(!x)throw Error(m)};
 const weights=[12544n,-29160n,16625n],ns=[8n,9n,10n],L=weights.reduce((s,w)=>s+abs(w),0n);check(L===58329n,"protocol normalization");
 const rows=[];
 for(const s of [1n,2n,3n,4n,5n,6n]){
  const b=n=>R(1,n**s),ref=sub(b(1n),b(2n)),ratio=n=>div(sub(b(2n),b(n)),ref);
  let count=0;for(let n=1n;n<=32n;n++)for(let m=1n;m<=32n;m++){check(str(b(m*n))===str(mul(b(m),b(n))),"composition");count++;}
  check(str(div(sub(b(1n),b(2n)),ref))==="1/1","calibration");
  const D=div(ns.reduce((sum,n,i)=>add(sum,mul(R(weights[i]),ratio(n))),R(0)),R(L));
  rows.push({exponent:String(s),composition_checks:count,calibrated_1S_2S:"1/1",normalized_transitions:ns.map(n=>str(ratio(n))),contrast:str(D)});
 }
 check(rows[1].contrast==="0/1"&&rows[2].contrast==="0/1","known nuisance blindness");check(rows[3].contrast!=="0/1","nonidentifiability witness");
 const multiplicities=Array.from({length:10},(_,i)=>{let n=i+1,hydrogen=0;for(let l=0;l<n;l++)hydrogen+=2*l+1;check(hydrogen===n*n,"shell degeneracy");return {n,arithmetic:1,coulomb_spinless:hydrogen};});
 return {status:"PASS",scientific_verdict:"NONIDENTIFIABLE_NO_PREDICTION",scope:"candidate family F_s(H_ar)=-exp(-s H_ar), s>0; exact rational integer-exponent witnesses only; no measured spectroscopy data read or fitted",rows,multiplicities,composition_checks_total:rows.reduce((s,r)=>s+r.composition_checks,0),note:"All maps preserve positive normalized binding magnitude multiplication and the same single transition calibration. Distinct contrast values prove those premises do not force a target. s=2 is a known Coulomb match, not an arithmetic prediction."};
}
console.log(JSON.stringify(mapAudit(),null,2));
