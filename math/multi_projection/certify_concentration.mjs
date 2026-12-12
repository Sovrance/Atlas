// MPR rigorous continuum Slepian certificate. Node 22+, no packages.
import {readFileSync} from 'node:fs';
function certify(pilot){
 const insist=(v,m)=>{if(!v)throw Error(m)};
 const abs=x=>x<0n?-x:x, fact=n=>{let p=1n;for(let i=2;i<=n;i++)p*=BigInt(i);return p;},df=n=>{let p=1n;for(let i=n;i>0;i-=2)p*=BigInt(i);return p;};
 const gcd=(a,b)=>b===0n?abs(a):gcd(b,a%b), lcm=(a,b)=>a/gcd(a,b)*b;
 const S=10n**18n, P=3141592653589793238n, U=10n**26n;
 // Rational interval for atan(1/q) via term floors and alternating remainder.
 function atan(q,N){let lo=0n,hi=0n;for(let k=0;k<N;k++){const d=BigInt(2*k+1)*BigInt(q)**BigInt(2*k+1),v=U/d;if(k%2===0){lo+=v;hi+=v+1n;}else{lo-=v+1n;hi-=v;}}
 const rem=U/(BigInt(2*N+1)*BigInt(q)**BigInt(2*N+1))+1n;if(N%2===0)hi+=rem;else lo-=rem;return [lo,hi];}
 const a=atan(5,24),b=atan(239,12),plo=16n*a[0]-4n*b[1],phi=16n*a[1]-4n*b[0];
 insist(plo*S>P*U&&phi*S<(P+1n)*U,"Machin pi interval");
 // Exact fraction-free symmetric elimination, no pivot needed at these thresholds;
 // zero pivot is a hard refusal, not a guessed sign.
 function pos(A){A=A.map(r=>r.slice());let prev=1n,count=0;for(let k=0;k<A.length;k++){const p=A[k][k];insist(p!==0n,"zero inertia pivot");if((p>0n)===(prev>0n))count++;for(let i=k+1;i<A.length;i++)for(let j=i;j<A.length;j++){const num=A[i][j]*p-A[i][k]*A[j][k];insist(num%prev===0n,"nonexact Bareiss division");A[i][j]=A[j][i]=num/prev;}prev=p;}return count;}
 insist(JSON.stringify(pilot.rows.map(r=>r.c))===JSON.stringify([1,2,4,8,16]),"fixed certificate grid");
 const rows=[];
 for(const r of pilot.rows){
  const c=r.c, C=BigInt(c);insist(Number.isInteger(c)&&c>=1&&c<=16,"c scope");
  let D=0;while(C**BigInt(D+1)*10n**13n>fact(D+1))D++;insist(D<=65,"degree bound");
  const Q=fact(2*D+1);let L=1n;for(let k=1;k<=2*D+1;k+=2)L=lcm(L,BigInt(k));
  const blocks=[];
  let sqnum=0n;
  for(let parity=0;parity<=1;parity++){
   const ids=Array.from({length:D+1},(_,i)=>i).filter(i=>i%2===parity);
   const F=ids.map(i=>ids.map(k=>{if(k<i)return 0n;const den=df(k-i)*df(k+i+1);insist(Q%den===0n,"moment denominator");return (Math.floor(k/2)%2?-1n:1n)*2n*C**BigInt(k)*(Q/den);}));
   const T=ids.map(k=>ids.map(j=>L/BigInt(k+j+1)));
   const FT=F.map(row=>ids.map((_,j)=>row.reduce((s,v,k)=>s+v*T[k][j],0n)));
   const den=P*Q*Q*L;
   const H=FT.map(row=>F.map(f=>C*S*S*row.reduce((s,v,k)=>s+v*f[k],0n)/den));
   for(let i=0;i<ids.length;i++)for(let j=0;j<ids.length;j++){insist(H[i][j]===H[j][i],"matrix symmetry");sqnum+=H[i][j]**2n*BigInt(2*ids[i]+1)*BigInt(2*ids[j]+1);}
   blocks.push({ids,H});
  }
  // H is the bilinear-form matrix rounded toward zero on grid 1/S.
  // Norm/HS error <= 2c/3*(2e+e^2) + 2c*(1+e)^2/(9S)
  // + (D+1)(2D+1)/(2S). Verify against delta = 1e-11 exactly,
  // using e<=1e-13 and pi,pi0>=3.
  const E=10n**13n, deltaDen=10n**11n;
  const common=18n*S*E*E;
  const bound=12n*C*S*(2n*E+1n)+4n*C*(E+1n)**2n+9n*E*E*BigInt((D+1)*(2*D+1));
  insist(bound*deltaDen<common,"operator and HS bound");
  // Threshold t in units 1e-11; matrix congruence by positive diagonal metric.
  const grid=10n**11n;const memo=new Map();
  function count(t){const key=String(t);if(memo.has(key))return memo.get(key);
   let n=0;for(const {ids,H} of blocks){const A=H.map((row,i)=>row.map((h,j)=>h*L-(i===j?t*(S/grid)*2n*(L/BigInt(2*ids[i]+1)):0n)));n+=pos(A);}memo.set(key,n);return n;}
  const intervals=[];
  for(let j=0;j<8;j++){
   // Floating pilot proposes grid cells only. Exact inertia certifies or refuses.
   const mid=BigInt(Math.floor(r.gauss64.first_eight[j]*1e10))*10n;
   const l=mid-10n,u=mid+20n;
   const lc=l<=0n?null:count(l),uc=count(u);
   insist((lc===null||lc>=j+1)&&uc<=j,"eigenvalue interval failed c="+c+" j="+j);
   intervals.push({index:j+1,lower_units:String(l>1n?l-1n:0n),upper_units:String(u+1n<grid?u+1n:grid),approximate_inertia_at_lower:lc,approximate_inertia_at_upper:uc});
  }
  const ranks={};for(const t of [50000000000n,1000000000n]){const n1=count(t-1n),n2=count(t+1n);insist(n1===n2,"rank threshold unresolved");ranks[String(t)]=n1;}
  insist(count(grid+1n)===0,"upper bound control");
  const sqden=4n*S*S;
  // ||K||_HS <11, ||Khat||_HS <11+delta; difference of squares <23 delta.
  const sqlo=sqnum*grid-23n*sqden, sqhi=sqnum*grid+23n*sqden;
  rows.push({c,degree:D,eigenvalue_units:"1e-11",eigenvalue_intervals:intervals,rank_threshold_units:"1e-11",certified_ranks:ranks,trace_square_interval:{lower_numerator:String(sqlo),upper_numerator:String(sqhi),denominator:String(sqden*grid)},trace_square_center_decimal:Number(sqnum)/Number(sqden),inertia_queries:memo.size});
 }
 return {scope:"rigorous analytic truncation plus exact BigInt finite inertia; fixed c grid and first eight continuum eigenvalues, not physical evidence",pi_interval:{lower:String(P),upper:String(P+1n),denominator:String(S),method:"Machin alternating arctan"},operator_and_hilbert_schmidt_error:"<1e-11",matrix_rounding:"1e-18 toward zero",rows,status:"PASS"};
}
const pilot=JSON.parse(readFileSync(new URL('./concentration-result.json',import.meta.url),'utf8'));
console.log(JSON.stringify(certify(pilot),null,2));
