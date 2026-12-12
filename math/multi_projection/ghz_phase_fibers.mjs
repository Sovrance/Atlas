// Exact adversarial proper-marginal counterexample and conservative finite-shot design.
function adversarial(){
 const check=(v,m)=>{if(!v)throw Error(m)};
 const phases=[[1,0],[-1,0],[0,1],[0,-1]], labels=["+1","-1","+i","-i"];
 const pop=n=>{let s=0;for(;n;n>>=1)s+=n&1;return s;};
 const mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c], conj=([a,b])=>[a,-b];
 const iPow=[[1,0],[0,1],[-1,0],[0,-1]], obs=[];
 for(let x=0;x<16;x++)for(let z=0;z<16;z++){if(!(x|z))continue;
 const vals=phases.map(phase=>{const v=Array.from({length:16},(_,i)=>i===0?[1,0]:i===15?phase:[0,0]);let a=0,b=0;for(let k=0;k<16;k++){let [r,s]=mul(conj(v[k^x]),mul(iPow[pop(x&z)%4],v[k]));const sign=pop(k&z)%2?-1:1;a+=sign*r;b+=sign*s;}check(b===0&&a%2===0,"expectation");return a/2;});
 obs.push({label:Array.from({length:4},(_,i)=>"IXZY"[(x>>i&1)+2*(z>>i&1)]).join(""),weight:pop(x|z),values:vals});}
 check(obs.filter(o=>o.weight<4).every(o=>o.values.every(v=>v===o.values[0])),"proper marginals");
 const classes=o=>new Set(o.values).size;
 const informative=obs.filter(o=>classes(o)>1);
 check(informative.length===16&&Math.max(...informative.map(classes))===3,"single-query lower bound");
 const a=obs.find(o=>o.label==="XXXX"),b=obs.find(o=>o.label==="YXXX");
 check(new Set(labels.map((_,i)=>[a.values[i],b.values[i]].join(","))).size===4,"two-query sufficiency");
 // Independent +/-1 shots with ideal mean alpha=15/31 times pure expectation.
 // Hoeffding for both queries: failure <=4 exp(-N alpha^2/8).
 // Choose N from alpha^2*N/8 >= 6, and prove e^6>400 by finite series.
 let f=1n,p=1n,num=1n;for(let k=1n;k<=16n;k++){f*=k;p*=6n;num=num*k+p;}
 check(num>400n*f,"e^6 >400");
 const shots=Math.ceil(48*31*31/(15*15));check(BigInt(shots)*225n>=48n*961n,"shot count");
 return {scope:"four labeled GHZ phase Gibbs fixtures; exact Pauli expectations and ideal independent-shot design, no physical experiments",phase_labels:labels,thermal_scale:"15/31",nonidentity_observables:255,proper_support_observables:obs.filter(o=>o.weight<4).length,informative_full_support:informative.length,global_spectrum:{0:1,1:15},chosen:[a,b],minimum_worst_case_exact_queries:2,shots_per_observable:shots,total_shots:2*shots,union_failure_upper:"<1/100 (ideal iid)",status:"PASS"};
}
console.log(JSON.stringify(adversarial(),null,2));
