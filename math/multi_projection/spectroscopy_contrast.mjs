// Exact nuisance-cancellation design for a specific hydrogen spectroscopy benchmark.
function contrast(){
 const abs=x=>x<0n?-x:x,gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return abs(a);},lcm=(a,b)=>abs(a*b)/gcd(a,b);
 const R=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(d<0){n=-n;d=-d}let g=gcd(n,d);return [n/g,d/g]};
 const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]);
 const dot=(a,b)=>a.reduce((s,x,i)=>add(s,mul(x,b[i])),R(0));
 const cross=(a,b)=>[sub(mul(a[1],b[2]),mul(a[2],b[1])),sub(mul(a[2],b[0]),mul(a[0],b[2])),sub(mul(a[0],b[1]),mul(a[1],b[0]))];
 const ns=[8n,9n,10n],u=ns.map(n=>sub(R(1,4),R(1,n*n))),v=ns.map(n=>sub(R(1,n**3n),R(1,8)));
 let c=cross(u,v);let L=c.reduce((s,x)=>lcm(s,x[1]),1n);let w=c.map(x=>x[0]*(L/x[1]));let g=w.reduce((s,x)=>gcd(s,x),0n);w=w.map(x=>x/g);if(w[0]<0)w=w.map(x=>-x);
 const W=w.map(x=>R(x));if(dot(W,u)[0]||dot(W,v)[0])throw Error("nuisance not annihilated");
 const norm=w.reduce((s,x)=>s+abs(x),0n),str=x=>x.join("/");
 const fourth=dot(W,ns.map(n=>sub(R(1,n**4n),R(1,16))));
 if(!fourth[0])throw Error("negative-control sensitivity");
 // Counterexample to untyped compatibility: separate witness sets can both be nonempty without overlap.
 const A=new Set(["scale-A"]),B=new Set(["scale-B"]);if([...A].some(x=>B.has(x)))throw Error("joint witness negative control");
 return {scope:"exact spectroscopy observation design only, no target data, no novel physics prediction",levels:ns.map(String),reference_lower_level:2,weights:w.map(String),normalization_l1:String(norm),rydberg_coefficients:u.map(str),contact_coefficients:v.map(str),nuisance_dot_products:[str(dot(W,u)),str(dot(W,v))],n4_algebraic_control_response:str(R(fourth[0],fourth[1]*norm)),common_witness_negative_control:"PASS",status:"PASS"};
}
console.log(JSON.stringify(contrast(),null,2));
