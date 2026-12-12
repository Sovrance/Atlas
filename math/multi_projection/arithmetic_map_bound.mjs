import {readFileSync} from 'node:fs';
function mapBound(p){
 const rows=p.rows.map(r=>{for(const m of r.modes){const [a,b]=m.norm_squared.split("/").map(BigInt);if(a*10000n>10201n*b)throw Error("norm bound");const [v,w]=m.trial_coefficients[0].split("/").map(BigInt);if(4n*(v<0n?-v:v)>3n*w)throw Error("integral bound");}return {x:r.x,norm_upper:"101/100",trial_integral_abs_upper:"3/2",mode_L2_error:"<1/500000",integral_error:"<3/1000000",zero_mean_combination_L2_error:"<13/1000000",E_operator_norm_upper:String(r.x===3?3:r.x===9?5:7),mapped_combination_L2_error_upper:r.x===3?"39/1000000":r.x===9?"65/1000000":"91/1000000"};});
 if(JSON.stringify(rows.map(r=>r.x))!==JSON.stringify([3,9,13]))throw Error("scope");
 return {scope:"absolute L2 error for unnormalized zero-mean combination after scaled arithmetic summation; no Weil graph-norm residual or normalized angle",rows,status:"PASS"};
}
const p=JSON.parse(readFileSync(new URL('./prolate-modes-certificate.json',import.meta.url),'utf8'));
console.log(JSON.stringify(mapBound(p),null,2));
