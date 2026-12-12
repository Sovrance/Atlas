// Exact integer structured complement estimates; analytic proof in MPR v0.6.
function structured(){
 const chk=(v,m)=>{if(!v)throw Error(m)};
 const S=1000000n;
 function logUpper(p){const a=BigInt(p-1),b=BigInt(p+1),J=100;let sum=0n;for(let j=0;j<J;j++){let k=BigInt(2*j+1);const u=2n*S*a**k,v=k*b**k;sum+=(u+v-1n)/v;}let k=BigInt(2*J+1),u=2n*S*a**k*b*b,v=k*b**k*(b*b-a*a);return sum+(u+v-1n)/v;}
 function sqrtFloor(n){let l=0n,h=BigInt(n)*S+1n;while(h-l>1n){let m=(h+l)/2n;if(m*m<=BigInt(n)*S*S)l=m;else h=m;}return l;}
 const rows=[];
 for(const x of [3,9,13]){
  const powers=[];for(const p of [2,3,5,7,11,13])for(let n=p;n<x;n*=p){const u=logUpper(p)*S,v=sqrtFloor(n);powers.push({p,n,w:(u+v-1n)/v});}
  // On the multiplicative interval [1,x], row sum changes only at n and x/n.
  const cuts=[[1,1],[x,1],...powers.flatMap(({n})=>[[n,1],[x,n]])];let max=0n,witness;
  for(const [a,b] of cuts){let sum=0n;for(const {n,w} of powers)sum+=w*BigInt((a>=b*n?1:0)+(x*b>=a*n?1:0));if(sum>max){max=sum;witness=[a,b];}}
  // Including boundary points can overestimate essential supremum, never underestimate.
  const bounds=[];
  for(const k of [8,12,16,20,24,32,48,64]){
   const N=2n**BigInt(k);
   // Scale S bound on -6+ (1-rho)(m_high+6)- prime - pole.
   let best=null;
   for(let j=2;j<=k-4;j++){
    const T=2n**BigInt(k-j),rho=(8n*S+9n*2n**BigInt(j)-1n)/(9n*2n**BigInt(j)); // L<3, pi>3
    const high=693000n*BigInt(k-j)-3100000n; // log2>0.693; m>=log T-3.1 for T>=16
    const pole=(16n*S+3n*N-1n)/(3n*N);
    const lower=-6n*S+(S-rho)*(high+6n*S)/S-max-pole;
    if(!best||lower>best.lower)best={lower,j,T,pole};
   }
   chk(best!==null,"cutoff");
   bounds.push({N:String(N),k,T:String(best.T),lower_units_1e6:String(best.lower),pole_upper_units_1e6:String(best.pole),ratio_exponent:best.j});
  }
  rows.push({x,prime_upper_units_1e6:String(max),witness,weights:powers.map(r=>({...r,w:String(r.w)})),bounds});
 }
 return {scope:"structured Fourier complement form lower bound; not a full spectral gap",rows,status:"PASS"};
}
console.log(JSON.stringify(structured(),null,2));
