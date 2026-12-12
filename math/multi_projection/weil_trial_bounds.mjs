import {readFileSync} from 'node:fs';
function mapNorm(p){
 const assert=(v,m)=>{if(!v)throw Error(m)};
 const abs=x=>x<0n?-x:x,gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return abs(a);},lcm=(a,b)=>a/gcd(a,b)*b;
 const C=10n**12n, D=160, Q=1n<<BigInt(D);
 const binom=(n,k)=>{let v=1n;for(let i=1;i<=k;i++)v=v*BigInt(n-i+1)/BigInt(i);return v;};
 const legendre=Array.from({length:81},(_,i)=>{let n=2*i;const p=Array(D+1).fill(0n);for(let k=0;k<=i;k++)p[n-2*k]=(k%2?-1n:1n)*binom(n,k)*binom(2*n-2*k,n)*(Q>>BigInt(n));return p;});
 const rows=[];
 for(const r of p.rows){
  const x=BigInt(r.x),B=r.x===3?3n:r.x===9?5n:7n;
  const coeff=r.modes.map(m=>m.trial_coefficients.map(s=>{const [a,b]=s.split("/").map(BigInt);assert(C%b===0n,"trial grid");return a*(C/b);}));
  const q=coeff[0].map((v,i)=>2n*(coeff[1][0]*v-coeff[0][0]*coeff[1][i]));
  assert(q[0]===0n,"zero mean");
  const pcoeff=Array(D+1).fill(0n);for(let i=0;i<q.length;i++)for(let j=0;j<=D;j++)pcoeff[j]+=q[i]*legendre[i][j];
  const ss=Array(2*D+1).fill(0n);for(let i=0;i<=D;i+=2)for(let j=0;j<=D;j+=2)ss[i+j]+=pcoeff[i]*pcoeff[j];
  let L=1n;for(let i=1;i<=2*D+1;i++)L=lcm(L,BigInt(i));
  const xp=x**BigInt(2*D+1);
  let top=0n;for(let i=0;i<=2*D;i+=2){const k=BigInt(i+1);top+=ss[i]*(L/k)*(xp-x**BigInt(2*D-i));}
  const bot=L*xp*(Q*C*C)**2n;
  assert(top>0n,"positive restricted norm");
  // sqrt via integer lower bound in units 1e-8
  let lo=0n,hi=10n**9n;while(hi-lo>1n){const m=(lo+hi)/2n;if(m*m*bot<=top*10n**16n)lo=m;else hi=m;}
  const trial=lo/B, error=13n*B*100n; // 13e-6*B in units 1e-8
  assert(trial>error,"nonzero exact mapped vector");
  const M=q.reduce((s,v)=>s+abs(v),0n),J=q.reduce((s,v,i)=>s+abs(v)*BigInt(i*(2*i+1)),0n);
  const V=x*(4n*M+J); // derivative P_n bound n(n+1)/2; extension variation
  const Vceil=(V+C*C-1n)/(C*C);
  // Graph-norm tail of m(D): V^2/(pi T) [(8+log T)^2+2(8+log T)+2].
  // T=2^k; log T<k, pi>3. Certify squared truncation error <= 1e-6 (norm <=1e-3)
  let k=1n;while(Vceil*Vceil*((8n+k)**2n+2n*(8n+k)+2n)*10n**6n>=3n*2n**k)k++;
  rows.push({x:r.x,restricted_trial_norm_lower_units_1e8:String(lo),mapped_trial_norm_lower_units_1e8:String(trial),mapped_exact_norm_lower_units_1e8:String(trial-error),mapped_L2_error_units_1e8:String(error),trial_variation_upper:String(Vceil),Fourier_frequency_cutoff_for_error_1e3:String(2n**k),cutoff_exponent:String(k),restricted_norm_squared_numerator:String(top),restricted_norm_squared_denominator:String(bot)});
 }
 return {scope:"exact restricted polynomial norm; nonzero mapped candidate; graph-norm Fourier tail for polynomial trial only",rows,status:"PASS"};
}
const p=JSON.parse(readFileSync(new URL('./prolate-modes-certificate.json',import.meta.url),'utf8'));
console.log(JSON.stringify(mapNorm(p),null,2));
