"""Controlled small load ONLY against an authorized endpoint you own; not executed without AWS credentials."""
import os,time,statistics,concurrent.futures
import httpx
url=os.environ['AWS_API_ENDPOINT'];key=os.environ['AWS_API_KEY']
def call(_):
    start=time.perf_counter()
    r=httpx.post(url,json={'text':'controlled smoke test'},headers={'x-api-key':key},timeout=10)
    return r.status_code,(time.perf_counter()-start)*1000
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:results=list(pool.map(call,range(10)))
lat=[ms for status,ms in results]
print({'requests':len(results),'http_statuses':[s for s,_ in results],'mean_ms':round(statistics.mean(lat),2),'p95_ms':round(sorted(lat)[-1],2)})
