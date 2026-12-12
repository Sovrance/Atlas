// Exact rational residual and Schur inertia checks for regular even prolate modes.
function prolateCert(scales=[3,9,13]){
 const assert=(v,m)=>{if(!v)throw Error(m)};
 const abs=x=>x<0n?-x:x;function gcd(a,b){while(b){[a,b]=[b,a%b]}return abs(a);}
 const R=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);assert(b!==0n,"zero denominator");if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return [a/g,b/g];};
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]), neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)), mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),div=(a,b)=>R(a[0]*b[1],a[1]*b[0]),lt=(a,b)=>a[0]*b[1]<b[0]*a[1],str=a=>a.map(String).join("/"),num=a=>Number(a[0])/Number(a[1]);
 const z=R(0), S=10n**18n, P=3141592653589793238n, U=10n**26n;
 function atan(q,N){let l=0n,h=0n;for(let k=0;k<N;k++){const d=BigInt(2*k+1)*BigInt(q)**BigInt(2*k+1),v=U/d;if(k%2){l-=v+1n;h-=v;}else{l+=v;h+=v+1n;}}const e=U/(BigInt(2*N+1)*BigInt(q)**BigInt(2*N+1))+1n;if(N%2)l-=e;else h+=e;return [l,h];}
 const a=atan(5,24),b=atan(239,12);assert((16n*a[0]-4n*b[1])*S>P*U&&(16n*a[1]-4n*b[0])*S<(P+1n)*U,"pi proof");
 function coeff(n){const up=R((n+1)*(n+2),(2*n+1)*(2*n+3)),down=n<2?z:R(n*(n-1),(2*n+1)*(2*n-1)),mid=add(R((n+1)**2,(2*n+1)*(2*n+3)),n?R(n*n,(2*n+1)*(2*n-1)):z);return {up,down,mid};}
 const rows=[];
 for(const x of scales){
  const k=R(4n*BigInt(x*x)*P*P,S*S),kHi=R(4n*BigInt(x*x)*(P+1n)**2n,S*S),delta=R(1,10n**12n);assert(lt(sub(kHi,k),delta),"pi coefficient error");
  const N=80, g=Array.from({length:N+1},(_,i)=>R(2,4*i+1)), co=g.map((_,i)=>coeff(2*i)), diagonal=g.map((_,i)=>add(R(2*i*(2*i+1)),mul(k,co[i].mid))),off=g.slice(0,-1).map((_,i)=>mul(mul(g[i+1],k),co[i].up));
  // Numerical symmetric tridiagonal via dense Jacobi: proposal only.
  const M=Array.from({length:N+1},(_,i)=>Array.from({length:N+1},(_,j)=>i===j?num(diagonal[i]):Math.abs(i-j)===1?num(off[Math.min(i,j)])/Math.sqrt(num(g[i])*num(g[j])):0));
  const V=M.map((r,i)=>r.map((_,j)=>i===j?1:0));
  for(let sw=0;sw<60;sw++){let max=0;for(let i=0;i<=N;i++)for(let j=i+1;j<=N;j++){const v=M[i][j];max=Math.max(max,Math.abs(v));if(Math.abs(v)<1e-11)continue;const q=(M[j][j]-M[i][i])/(2*v),t=(q<0?-1:1)/(Math.abs(q)+Math.hypot(1,q)),cs=1/Math.hypot(1,t),sn=t*cs;M[i][i]-=t*v;M[j][j]+=t*v;M[i][j]=M[j][i]=0;for(let h=0;h<=N;h++){if(h!==i&&h!==j){const u=M[h][i],w=M[h][j];M[h][i]=M[i][h]=cs*u-sn*w;M[h][j]=M[j][h]=sn*u+cs*w;}const u=V[h][i],w=V[h][j];V[h][i]=cs*u-sn*w;V[h][j]=sn*u+cs*w;}}if(max<1e-9)break;}
  const order=M.map((r,i)=>i).sort((i,j)=>M[i][i]-M[j][j]);
  const tail=R((2*N+2)*(2*N+3));
  // Exact inertia of finite block and a lower Schur bound on full operator.
  function inertia(t,correction){let p=sub(mul(g[0],sub(diagonal[0],t)),N===0?correction:z),count=0;assert(p[0]!==0n,"zero pivot");if(p[0]<0n)count++;
    for(let i=1;i<=N;i++){let d=mul(g[i],sub(diagonal[i],t));if(i===N)d=sub(d,correction);p=sub(d,div(mul(off[i-1],off[i-1]),p));assert(p[0]!==0n,"zero pivot");if(p[0]<0n)count++;}return count;}
  function fullCount(t){assert(lt(t,tail),"tail gap");const corr=div(mul(mul(k,k),mul(co[N].up,co[N].up)),sub(tail,t));const gTail=R(2,4*N+5),c=mul(corr,gTail);const lo=inertia(t,z),hi=inertia(t,c);assert(lo===hi,"Schur count ambiguous");return lo;}
  const modes=[];
  for(const j of [0,2]){
   const idx=order[j],mu=R(BigInt(Math.round(M[idx][idx]*1e8)),100000000n);
   const d=1000000000000n, v=V.map((row,i)=>R(BigInt(Math.round(row[idx]/Math.sqrt(num(g[i]))*Number(d))),d));
   let norm=z,res=z;for(let i=0;i<=N+1;i++){let w=i<=N?mul(sub(diagonal[i],mu),v[i]):z;if(i>0)w=add(w,mul(mul(k,co[i-1].up),v[i-1]));if(i<N)w=add(w,mul(mul(k,co[i+1].down),v[i+1]));const gi=R(2,4*i+1);res=add(res,mul(gi,mul(w,w)));if(i<=N)norm=add(norm,mul(gi,mul(v[i],v[i])));}
   assert(lt(div(res,norm),R(1,10n**14n)),"residual > 1e-7");
   const eps=R(1,1000000), gap=R(1);const l=sub(mu,gap),u=add(mu,gap);assert(fullCount(l)===j&&fullCount(u)===j+1,"mode isolation");
   // Full true operator differs by delta. residual <1e-7+delta <1e-6.
   assert(lt(add(R(1,10000000),delta),eps),"residual budget");
   const evLo=sub(mu,eps),evHi=add(mu,eps); // existence from residual, unique target via inertia at +-1 shifted by delta
   assert(fullCount(sub(l,delta))===j&&fullCount(add(l,delta))===j&&fullCount(sub(u,delta))===j+1&&fullCount(add(u,delta))===j+1,"perturbation count");
   modes.push({mode:2*j,mu:str(mu),eigenvalue_interval:[str(evLo),str(evHi)],residual_upper:"1/1000000",other_spectrum_distance_lower:"999999/1000000",sin_angle_upper:"1/999999",norm_squared:str(norm),residual_squared_over_norm_squared:str(div(res,norm)),trial_coefficients:v.map(str)});
  }
  rows.push({x,even_legendre_degree:2*N,modes});
 }
 return {scope:"regular even prolate operator at c=2*pi*x; rigorous full differential operator eigenvalue and L2 eigenvector residual certificates, not Weil operator",rows,status:"PASS"};
}
console.log(JSON.stringify(prolateCert(),null,2));
