# stats from an explicit price list: stats2.py p1 p2 ...
import sys
ps=sorted(int(x) for x in sys.argv[1:])
def q(a,x):
    k=(len(a)-1)*x; lo=int(k); hi=min(lo+1,len(a)-1); return round(a[lo]+(a[hi]-a[lo])*(k-lo))
print(len(ps),'P25',q(ps,.25),'median',q(ps,.5))
