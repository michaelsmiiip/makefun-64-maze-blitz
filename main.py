import sys, os
from collections import deque

def solve_one(grid, R, C):
    sr=sc=er=ec=-1
    for r in range(R):
        row=grid[r]
        s=row.find('S'); e=row.find('E')
        if s>=0: sr,sc=r,s
        if e>=0: er,ec=r,e
    if sr<0 or er<0: return -1
    # bidirectional BFS, flat distance arrays for speed
    dist_f=[-1]*(R*C)
    dist_b=[-1]*(R*C)
    dist_f[sr*C+sc]=0; dist_b[er*C+ec]=0
    qf=deque([(sr,sc)]); qb=deque([(er,ec)])
    while qf and qb:
        # expand smaller frontier
        if len(qf)<=len(qb):
            for _ in range(len(qf)):
                r,c=qf.popleft(); d=dist_f[r*C+c]
                for nr,nc in ((r-1,c),(r+1,c),(r,c-1),(r,c+1)):
                    if 0<=nr<R and 0<=nc<C and grid[nr][nc]!='#':
                        i=nr*C+nc
                        if dist_f[i]<0:
                            if dist_b[i]>=0: return d+1+dist_b[i]
                            dist_f[i]=d+1; qf.append((nr,nc))
        else:
            for _ in range(len(qb)):
                r,c=qb.popleft(); d=dist_b[r*C+c]
                for nr,nc in ((r-1,c),(r+1,c),(r,c-1),(r,c+1)):
                    if 0<=nr<R and 0<=nc<C and grid[nr][nc]!='#':
                        i=nr*C+nc
                        if dist_b[i]<0:
                            if dist_f[i]>=0: return d+1+dist_f[i]
                            dist_b[i]=d+1; qb.append((nr,nc))
    return -1

def solve_text(text):
    lines=text.splitlines()
    if not lines: return []
    idx=0
    T=int(lines[idx].strip()); idx+=1
    out=[]
    for _ in range(T):
        if idx>=len(lines): break
        R,C=map(int,lines[idx].split()); idx+=1
        grid=lines[idx:idx+R]; idx+=R
        out.append(str(solve_one(grid,R,C)))
    return out

def main():
    inp='/input'; outp='/output'
    if os.path.isdir(inp):
        os.makedirs(outp,exist_ok=True)
        for fn in sorted(os.listdir(inp)):
            if fn.endswith('.in'):
                text=open(os.path.join(inp,fn)).read()
                res=solve_text(text)
                open(os.path.join(outp,fn[:-3]+'.out'),'w').write('\n'.join(res)+'\n')
    else:
        sys.stdout.write('\n'.join(solve_text(sys.stdin.read()))+'\n')

if __name__=='__main__':
    main()
