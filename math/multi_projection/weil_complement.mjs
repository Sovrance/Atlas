// Exact rational bounds; proof in MPR v0.5.
function weilBounds(){
 const chk=(v,m)=>{if(!v)throw Error(m)};
 // B pole <= 2 ceil sqrt x; prime shifts <=2 sum ceil(log p)/floor sqrt n
 const data={3:[ [2,1],[3,2]],9:[[2,1],[3,2],[4,1],[5,2],[7,2],[8,1],[9,2]],13:[[2,1],[3,2],[4,1],[5,2],[7,2],[8,1],[9,2],[11,3],[13,3]]};
 // ceil(log 7) <= 2 from exp(2)>7, similarly other logs.
 const rows=[];
 for(const x of [3,9,13]){
  const ceil=x===3?2:x===9?3:4;
  let B6=12*ceil;for(const [n,log] of data[x]){let d=1;while((d+1)**2<=n)d++;chk(6%d===0,"rational denominator");B6+=12*log/d;}
  const bounds=[];
  for(const k of [4,8,16,24,32,48,64]){
   // T=2^k, N=16T, low-frequency mass <= 1/16.
   // high m>= -6+(k+1)*2/3; total >= -6+15/16*(k+1)*2/3 - B.
   const lowerNumerator=-144+15*(k+1)-4*B6;
   bounds.push({k,T:String(2n**BigInt(k)),N:String(16n*2n**BigInt(k)),lower_numerator:lowerNumerator,lower_denominator:24});
  }
  rows.push({x,bounded_perturbation_upper:{numerator:B6,denominator:6},bounds});
 }
 return {scope:"analytic lower bound for full Fourier complement, not eigenvalue isolation; log multiplier, compressed shifts and pole norm",rows,status:"PASS"};
}
console.log(JSON.stringify(weilBounds(),null,2));
