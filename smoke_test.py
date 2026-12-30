"""Real AWS smoke tests; requires a deployed stack, API key AND Cognito access token."""
import os,httpx
url=os.environ['AWS_API_ENDPOINT'];key=os.environ['AWS_API_KEY'];token=os.environ['AWS_COGNITO_ACCESS_TOKEN']
h={'x-api-key':key,'Authorization':'Bearer '+token}
r=httpx.post(url,json={'text':'hello world'},headers=h,timeout=20)
print('HTTP',r.status_code,r.text)
assert r.status_code==200 and r.json()['words']==2
assert httpx.post(url,json={'text':'abc'},headers={'x-api-key':key},timeout=20).status_code in (401,403)
