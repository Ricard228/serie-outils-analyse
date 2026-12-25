import re
L=open('/mnt/user-data/uploads/661a4ead-1794591706306_verification_execution.log',encoding='utf-8',errors='replace').read().replace('\r','').split('\n')
def out(n,keep=None,maxw=80,drop_iter=True):
    """Sortie de la commande situee a la ligne n (1-indexee), jusqu'a la commande suivante."""
    j=n
    while j<len(L) and not (L[j].startswith('. ') or L[j]=='.'): j+=1
    # lignes de continuation de la commande
    k=n
    while k<j and L[k].startswith('>'): k+=1
    body=L[n-1:j]
    if drop_iter: body=[l for l in body if not re.match(r'^(Iteration|Fitting|Refining|Computing|Bootstrap|Permutation|\(running|Warning)',l.strip()) or l.startswith('. ')]
    # compresser les lignes vides multiples
    res=[]
    for l in body:
        if l.strip()=='' and res and res[-1].strip()=='': continue
        res.append(l[:maxw])
    while res and res[-1].strip()=='': res.pop()
    if keep: res=[res[0]]+res[keep[0]:keep[1]]
    return res
if __name__=='__main__':
    import sys
    for n in map(int,sys.argv[1:]):
        o=out(n); print(n,len(o),'|',o[0][:60],'||',o[-1][:50])
