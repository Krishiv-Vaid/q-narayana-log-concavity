import re,shutil
from pathlib import Path
d=Path('outputs/stage1')
for name in ['run.sh','elementary.hpp','integrate.cpp','local.cpp','proof.cpp','verify_layers.cpp']:
    s=(Path('work/full')/name).read_text()
    def rename(**pairs):
        global s
        for a,b in pairs.items():
            s=re.sub(r'\b'+a+r'\b',b,s)
    if name=='local.cpp':
        s=s.replace('// T = h^3/6, U=h^5/120, E=h^7/5040','// t, f and e bound T_3, T_5 and T_7, respectively.')
        rename(D='nu',h='eta',hs='mesh_steps',H='span')
        s=s.replace('const int nu=', '// Mesh eta = 1/R. The list mesh_steps is the set of allowed spans in units of 1/nu.\nconst int nu=')
    if name=='proof.cpp':
        s=s.replace('for(int h:', 'for(int span:').replace('if(h>=H)return pre[h]', 'if(span>=H)return pre[span]')
        rename(D='nu',h='eta',C='gamma_cost',H='meshBound',hmax='mesh_ceiling')
        s=s.replace('const int nu=', '// gamma_cost is the compact cost gamma(p). Integers count grid units of 1/nu.\nconst int nu=')
    if name=='verify_layers.cpp':
        rename(D='delta_y')
        s=s.replace('int d=min(t-1,n-1-t),e=min(t-1,n-2*j-3-t);','int i1=min(t-1,n-1-t),i2=min(t-1,n-2*j-3-t);')
        s=s.replace('d>=0','i1>=0').replace('e>=0','i2>=0').replace('g[d]','g[i1]').replace('w[e]','w[i2]')
    if name=='integrate.cpp':
        rename(bound='alpha')
    (d/name).write_text(s)
