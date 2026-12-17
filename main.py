"""Fastest CSV dedupe sprint: entry.txt is the Node program (gate: <=1000 chars)."""

import os

ENTRY = """import{readFileSync,writeFileSync,readdirSync,mkdirSync}from'node:fs';
// Line dedupe, first wins; header not in seen-set, CRLF normalised.
const a=process.argv[2],ids=a?[a.replace(/^.*\\/|\\.in$/g,'')]
:readdirSync('/input').filter(f=>f.endsWith('.in')).map(f=>f.slice(0,-3));
mkdirSync('/output',{recursive:true});
for(const id of ids){
const l=readFileSync(`/input/${id}.in`,'utf8').split('\\n');
if(l.at(-1)==='')l.pop();
const r=l.map(x=>x.endsWith('\\r')?x.slice(0,-1):x);
if(!r.length){writeFileSync(`/output/${id}.out`,'');continue}
const s=new Set,o=[r[0]];
for(let i=1;i<r.length;i++){const n=s.size;s.add(r[i]);if(s.size>n)o.push(r[i])}
writeFileSync(`/output/${id}.out`,o.join('\\n')+'\\n')}
"""

assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(ENTRY)
print(len(ENTRY))
