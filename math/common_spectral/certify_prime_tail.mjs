/* CSA-05e: exact rational checks for the analytic prime-tail envelope. See v0.10 checkpoint for proof and scope. */
function run(){
const check=(v,m)=>{if(!v)throw Error(m)};
const fact=n=>{let a=1n;for(let i=2n;i<=n;i++)a*=i;return a};
const f=fact(14n);let exp5=0n;
for(let k=0n;k<=14n;k++)exp5+=5n**k*(f/fact(k));
check(exp5>145n*f,"e^5 lower bound");
check(3n**9n<20000n,"log cutoff lower bound via e<3");
const rows=[];
for(const [width2,fmax2,cap] of [[5n,8n,12n],[7n,11n,16n]]){
 // S=width2/2, F=fmax2/2. pi>25/8, log(145)<5.
 check(4n*25n+40n*width2<=25n*cap,"dimension cap");
 check(7n*(cap-1n)<=10n*fmax2,"frequency cap");
 const en=width2**2n*(18n-fmax2)**2n-144n;
 check(en>=70n*32n,"negative exponent >=70");
 const rn=3n*width2**2n*(18n-fmax2)-20n;
 check(rn>=30n*24n,"slope >=30");
 rows.push({width:`${width2}/2`,basis_cap:Number(cap),frequency_bound:`${fmax2}/2`,exponent_lower:`${en}/32`,decay_rate_lower:`${rn}/24`})
}
check(8n+16n*11n/2n<=11n*9n,"linear factor bound");
check(16n+729n*81n<=730n*81n,"second moment polynomial bound");
const den=2n**70n,num=72900n;
check(num*10n**16n<den,"entry tail <1e-16");
check(16n*num*10n**15n<den,"matrix norm tail <1e-15");
return {scope:"analytic omitted prime-power contribution only; exact rational bound checks",rows,cutoffs:[20000,40000],entry_bound:`${num}/${den}`,operator_norm_bound:`${16n*num}/${den}`,entry_less_than:"1e-16",operator_norm_less_than:"1e-15",archimedean_quadrature:"UNBOUNDED",roundoff:"UNBOUNDED",spectral_enclosure:"NOT_CERTIFIED",rh_proof_claim:false}
}
console.log(JSON.stringify(run(),null,2));
