// Exact finite observation fibers with calibrated Pauli observables.
function relationalFibers(){
 const check=(x,m)=>{if(!x)throw Error(m)};
 const pairs=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]];
 const pop=n=>{let s=0;while(n){s+=n&1;n>>=1;}return s;};
 const phase=(mask,b)=>{let parity=0;for(let i=0;i<6;i++){const [u,v]=pairs[i];if((mask>>i&1)&&(b>>u&1)&&(b>>v&1))parity^=1;}return parity?-1:1;};
 const paulis=[];for(let x=0;x<16;x++)for(let z=0;z<16;z++){const weight=pop(x|z);if(weight)paulis.push({x,z,weight,label:Array.from({length:4},(_,i)=>"IXZY"[(x>>i&1)+2*(z>>i&1)]).join("")});}
 const records=[];
 for(let mask=0;mask<64;mask++){
  const deg=Array(4).fill(0);for(let j=0;j<6;j++)if(mask>>j&1){const [a,b]=pairs[j];deg[a]++;deg[b]++;}
  if(deg.includes(0))continue;
  const v=Array.from({length:16},(_,i)=>phase(mask,i)),expect=paulis.map(({x,z})=>{const ys=pop(x&z);let s=0;for(let i=0;i<16;i++)s+=v[i]*v[i^x]*(pop(i&z)%2?-1:1);if(ys%2){check(s===0,"real state odd Y");return 0;}check(s%16===0,"stabilizer expectation");return s/16*(ys%4===2?-1:1);});
  const reducedPurity=Array.from({length:6},(_,j)=>{const [a,b]=pairs[j],mask=(1<<a)|(1<<b);let count=1;for(let i=0;i<paulis.length;i++)if(((paulis[i].x|paulis[i].z)&~mask)===0&&expect[i])count++;return 961+225*(count-1);}); // thermal pair purity numerator / (4*31^2)
  check(paulis.every((p,i)=>p.weight!==1||expect[i]===0),"single marginals");
  // Independently check every graph generator.
  for(let a=0;a<4;a++){let z=0;for(let j=0;j<6;j++)if(mask>>j&1){const [u,w]=pairs[j];if(u===a)z|=1<<w;if(w===a)z|=1<<u;}check(expect[paulis.findIndex(p=>p.x===(1<<a)&&p.z===z)]===1,"graph generator");}
  records.push({mask,expect,reducedPurity});
 }
 const stages=[],collisions=[];
 for(const [name,pred] of [["thermal_and_singles",p=>p.weight===1],["plus_ZZ",p=>p.weight===1||p.weight===2&&p.x===0],["all_weight_2",p=>p.weight<=2],["all_weight_3",p=>p.weight<=3],["all_weight_4",p=>true]]){
  const inds=paulis.map((p,i)=>pred(p)?i:-1).filter(i=>i>=0),groups=new Map();for(const r of records){const k=inds.map(i=>r.expect[i]).join(",");if(!groups.has(k))groups.set(k,[]);groups.get(k).push(r);}
  let unique=0,forced=0;for(const g of groups.values()){if(g.length===1)unique++;else collisions.push({stage:name,masks:g.map(r=>r.mask)});if(new Set(g.map(r=>r.reducedPurity.join(","))).size===1)forced+=g.length;}
  stages.push({name,observables:inds.length,classes:groups.size,unique,ambiguous:records.length-unique,all_pair_purities_forced:forced});
 }
 // Greedy adaptive test on exact expectation labels, no statistical sampling claim.
 const candidates=paulis.map((p,i)=>({p,i})).filter(({p})=>pop(p.x)===1&&p.z!==0&&(p.x&p.z)===0);
 function tree(g){if(g.length===1)return {mask:g[0].mask,depth:0};let best=null;for(const {p,i} of candidates){const groups=new Map();for(const r of g){const k=r.expect[i];if(!groups.has(k))groups.set(k,[]);groups.get(k).push(r);}if(groups.size===1)continue;const max=Math.max(...Array.from(groups.values(),a=>a.length));if(!best||max<best.max)best={p,i,groups,max};}check(best,"indistinguishable");const branches=Array.from(best.groups.entries()).map(([value,group])=>({value,child:tree(group)}));return {pauli:best.p.label,depth:1+Math.max(...branches.map(b=>b.child.depth)),branches};}
 const policy=tree(records);check(stages.at(-1).unique===records.length,"full tomography");
 return {scope:"exact finite labeled four-qubit graph-state Gibbs family; fixed tensor factors and calibrated Pauli axes, no finite-shot claim",q:"1/16",expectation_scale:"15/31",pair_purity_denominator:3844,graphs:records.length,stages,collisions,adaptive_policy:policy,status:"PASS"};
}
console.log(JSON.stringify(relationalFibers(),null,2));
