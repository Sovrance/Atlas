// Exact finite MPR-01/02 pilot. Run: node math/multi_projection/validate.mjs
function runMPR() {
  const assert=(x,m)=>{if(!x)throw Error(m)};
  const graph=(n,rule)=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>j).filter(j=>j!==i&&rule(i,j)));
  const cycle=graph(5,(i,j)=>Math.abs(i-j)===1&&Math.max(i,j)<=2||i+j===2||i===2&&j===3||i===3&&j===2||i===3&&j===4||i===4&&j===3);
  const triangle=graph(3,()=>true);
  const path=graph(5,(i,j)=>Math.abs(i-j)===1);
  const k4=graph(4,()=>true);
  const rook=graph(16,(i,j)=>i%4===j%4||Math.floor(i/4)===Math.floor(j/4));
  const shr=graph(16,(i,j)=>{const x=(j%4-i%4+4)%4,y=(Math.floor(j/4)-Math.floor(i/4)+4)%4;return [[1,0],[3,0],[0,1],[0,3],[1,1],[3,3]].some(([a,b])=>a===x&&b===y)});
  function traces(g,L,nb) {
    const states=nb?g.flatMap((ns,i)=>ns.map(j=>[i,j])):g.map((_,i)=>[i]);
    const next=states.map(s=>states.flatMap((t,j)=>(nb?s[1]===t[0]&&s[0]!==t[1]:g[s[0]].includes(t[0]))?[j]:[]));
    const tr=Array(L+1).fill(0n);
    for(let i=0;i<states.length;i++){
      let v=states.map((_,j)=>i===j?1n:0n);
      for(let k=1;k<=L;k++){
        const w=states.map(()=>0n);
        for(let j=0;j<v.length;j++)if(v[j])for(const h of next[j])w[h]+=v[j];
        v=w;tr[k]+=v[i];
      }
    }return tr;
  }
  function mobius(n){let sign=1;for(let p=2;p<=n;p++)if(n%p===0){n/=p;sign=-sign;if(n%p===0)return 0;}return sign;}
  function invert(t){return t.map((_,m)=>{if(!m)return 0n;let s=0n;for(let d=1;d<=m;d++)if(m%d===0)s+=BigInt(mobius(d))*t[m/d];assert(s>=0n&&s%BigInt(m)===0n,"invalid primitive count");return s/BigInt(m);});}
  function enumerate(g,L){
    const sets=Array.from({length:L+1},()=>new Set());
    function visit(w){
      const k=w.length, first=w[0],last=w[k-1];
      if(k>=3&&g[last].includes(first)&&w[k-2]!==first&&last!==w[1]){
        let periodic=false;
        for(let d=1;d<k;d++)if(k%d===0&&w.every((v,i)=>v===w[i%d]))periodic=true;
        if(!periodic){const rotations=w.map((_,i)=>w.slice(i).concat(w.slice(0,i)).join(","));sets[k].add(rotations.sort()[0]);}
      }
      if(k<L)for(const v of g[last])if(k===1||v!==w[k-2])visit([...w,v]);
    }
    for(let i=0;i<g.length;i++)visit([i]);
    return sets.map(s=>BigInt(s.size));
  }
  const same=(a,b)=>a.length===b.length&&a.every((v,i)=>v===b[i]);
  const out=a=>a.slice(1).map(String);
  const fixtures={};
  for(const [name,g] of Object.entries({triangle,path,triangle_with_tail:cycle,k4})){
    const t=traces(g,8,true),p=invert(t),e=enumerate(g,8);
    assert(same(p,e),name+" independent enumeration mismatch");
    for(let m=1;m<=8;m++){let s=0n;for(let d=1;d<=m;d++)if(m%d===0)s+=BigInt(d)*p[d];assert(s===t[m],"forward identity");}
    fixtures[name]={traces:out(t),primitive:out(p),independent_enumeration:out(e)};
  }
  assert(same(traces(triangle,8,true),traces(cycle,8,true)),"tail invariance");
  assert(!same(traces(triangle,8,false),traces(cycle,8,false)),"adjacency distinguishes tail");
  const srg=g=>g.length===16&&g.every((ns,i)=>ns.length===6&&g.every((ms,j)=>i===j||ns.filter(x=>ms.includes(x)).length===2));
  assert(srg(rook)&&srg(shr),"SRG parameters");
  function cliques4(g){let c=0;for(let a=0;a<g.length;a++)for(let b=a+1;b<g.length;b++)for(let d=b+1;d<g.length;d++)for(let e=d+1;e<g.length;e++)if([[a,b],[a,d],[a,e],[b,d],[b,e],[d,e]].every(([i,j])=>g[i].includes(j)))c++;return c;}
  const a=traces(rook,16,false),b=traces(shr,16,false),r=traces(rook,8,true),s=traces(shr,8,true),rc=cliques4(rook),sc=cliques4(shr);
  assert(same(a,b)&&same(r,s)&&rc===8&&sc===0,"cospectral control");
  const t=traces(triangle,8,true);t[3]+=1n;let rejected=false;try{invert(t)}catch{rejected=true}assert(rejected,"corrupt trace accepted");
  const coherent=traces(triangle,8,true);for(let k=3;k<=8;k+=3)coherent[k]+=6n;
  assert(!same(invert(coherent),enumerate(triangle,8)),"coherent corruption missed");
  return {scope:"E0 finite exact exploratory regression; no physical bridge",lengths:[1,2,3,4,5,6,7,8],orientation:"oriented cycles modulo rotation; reversal distinct",fixtures,tail_control:{same_nonbacktracking:true,adjacency_distinguishes:true},cospectral_control:{pair:"4x4 rook and Shrikhande",srg:[16,6,2,2],adjacency_traces_1_to_16:out(a),nonbacktracking_traces_1_to_8:out(r),primitive_1_to_8:out(invert(r)),four_cliques:{rook:rc,shrikhande:sc},candidate_set_before_clique:2,candidate_set_after_clique:1},negative_controls:{nonintegral_trace_rejected:rejected,coherent_trace_corruption_detected_by_enumeration:true},status:"PASS"};
}
console.log(JSON.stringify(runMPR(), null, 2));
