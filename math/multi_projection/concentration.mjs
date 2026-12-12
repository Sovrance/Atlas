// MPR-03a exploratory Slepian concentration, two quadratures plus trace-square check.
function concentration(){
const pi=Math.PI, assert=(x,m)=>{if(!x)throw Error(m)};
function rule(n,kind){if(kind==="midpoint")return Array.from({length:n},(_,i)=>[-1+(2*i+1)/n,2/n]);
 const a=[];for(let k=1;k<=Math.ceil(n/2);k++){let x=Math.cos(pi*(k-.25)/(n+.5)),d=0;
 for(let it=0;it<50;it++){let p=1,q=0;for(let j=1;j<=n;j++){const r=q;q=p;p=((2*j-1)*x*q-(j-1)*r)/j;}d=n*(x*p-q)/(x*x-1);const y=x-p/d;if(Math.abs(y-x)<2e-15){x=y;break;}x=y;}
 let p=1,q=0;for(let j=1;j<=n;j++){const r=q;q=p;p=((2*j-1)*x*q-(j-1)*r)/j;}d=n*(x*p-q)/(x*x-1);const w=2/((1-x*x)*d*d);a.push([x,w]);if(a.length<n&&!(n%2&&k===Math.ceil(n/2)))a.push([-x,w]);}return a.sort((a,b)=>a[0]-b[0]);}
const kernel=(c,x)=>x===0?c/pi:Math.sin(c*x)/(pi*x);
function solve(c,n,kind){const r=rule(n,kind),A=r.map(([x,w])=>r.map(([y,v])=>Math.sqrt(w*v)*kernel(c,x-y)));assert(r.length===n,"quadrature length");const trace=A.reduce((s,row,i)=>s+row[i],0),sq=A.reduce((s,row)=>s+row.reduce((z,v)=>z+v*v,0),0);
let max=0, sweeps=0;for(;sweeps<80;sweeps++){max=0;for(let p=0;p<n;p++)for(let q=p+1;q<n;q++){const z=A[p][q];max=Math.max(max,Math.abs(z));if(Math.abs(z)<1e-14)continue;const theta=(A[q][q]-A[p][p])/(2*z),t=(theta<0?-1:1)/(Math.abs(theta)+Math.hypot(1,theta)),cs=1/Math.hypot(1,t),sn=t*cs;const ap=A[p][p],aq=A[q][q];for(let j=0;j<n;j++)if(j!==p&&j!==q){const u=A[j][p],v=A[j][q];A[j][p]=A[p][j]=cs*u-sn*v;A[j][q]=A[q][j]=sn*u+cs*v;}A[p][p]=ap-t*z;A[q][q]=aq+t*z;A[p][q]=A[q][p]=0;}if(max<1e-12)break;}
 const eig=A.map((row,i)=>row[i]).sort((a,b)=>b-a);assert(sweeps<80,"jacobi convergence");assert(Math.abs(trace-2*c/pi)<1e-10,"trace");assert(Math.abs(eig.reduce((s,x)=>s+x,0)-trace)<1e-10,"trace preservation");assert(Math.abs(eig.reduce((s,x)=>s+x*x,0)-sq)<1e-10,"squared trace preservation");
 return {n,kind,trace,trace_square:sq,largest:eig[0],smallest:eig[n-1],rank_at_0_5:eig.filter(x=>x>=.5).length,rank_at_0_01:eig.filter(x=>x>=.01).length,first_eight:eig.slice(0,8),sweeps};
}
function traceSquare(c){const N=16384,h=2/N;let z=0;for(let i=0;i<=N;i++){const u=i*h;z+=(i===0||i===N?1:i%2?4:2)*2*(2-u)*kernel(c,u)**2;}return z*h/3;}
const rows=[];for(const c of [1,2,4,8,16]){const g32=solve(c,32,"gauss"),g64=solve(c,64,"gauss"),m32=solve(c,32,"midpoint"),m64=solve(c,64,"midpoint"),sq=traceSquare(c);assert(g64.smallest>=-1e-10&&g64.largest<=1+1e-10,"concentration bounds");assert(Math.abs(g64.trace_square-sq)<1e-9,"independent trace square");const gap=Math.max(...g32.first_eight.map((v,i)=>Math.abs(v-g64.first_eight[i])));assert(gap<1e-8,"gauss refinement");rows.push({c,exact_trace:2*c/pi,trace_square_simpson:sq,gauss32:g32,gauss64:g64,midpoint32:m32,midpoint64:m64,gauss_refinement_top8:gap,midpoint64_max_top8_difference:Math.max(...m64.first_eight.map((v,i)=>Math.abs(v-g64.first_eight[i])))});}
return {scope:"Exploratory floating point quadrature; not interval-certified or preregistered confirmation",kernel:"sin(c(x-y))/(pi(x-y)), interval [-1,1], c=TW",rows,status:"PASS"};
}
console.log(JSON.stringify(concentration(),null,2));
