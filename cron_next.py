#!/usr/bin/env python3
"""cron_next - Calculate next cron run times."""
import sys
from datetime import datetime, timedelta
def matches(dt, expr):
    parts=expr.split()
    if len(parts)!=5: return False
    checks=[dt.minute,dt.hour,dt.day,dt.month,(dt.weekday()+1)%7]
    for val,check in zip(parts,checks):
        if val=="*": continue
        nums=set()
        for item in val.split(","):
            if "/" in item:
                base,step=item.split("/"); base=0 if base=="*" else int(base)
                nums.update(range(base,60,int(step)))
            elif "-" in item:
                lo,hi=item.split("-"); nums.update(range(int(lo),int(hi)+1))
            else: nums.add(int(item))
        if check not in nums: return False
    return True
def next_runs(expr, count=5):
    now=datetime.now().replace(second=0,microsecond=0)+timedelta(minutes=1)
    results=[]
    for _ in range(525600):
        if matches(now,expr): results.append(now)
        if len(results)>=count: break
        now+=timedelta(minutes=1)
    return results
if __name__=="__main__":
    if len(sys.argv)<2: print("Usage: cron_next '<expr>' [count]"); sys.exit(1)
    expr=sys.argv[1]; count=int(sys.argv[2]) if len(sys.argv)>2 else 10
    runs=next_runs(expr,count)
    print(f"Next {len(runs)} runs for '{expr}':")
    for r in runs: print(f"  {r.strftime('%Y-%m-%d %H:%M (%a)')}")
