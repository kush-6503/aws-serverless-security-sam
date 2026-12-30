"""Bounded text counting endpoint; no network calls and no text logging."""
import json,re

def analyze(text):
    words=re.findall(r"\b[\w']+\b",text)
    return {'characters':len(text),'words':len(words),'unique_words':len(set(w.casefold() for w in words))}

def response(status,data):
    return {'statusCode':status,'headers':{'Content-Type':'application/json','Cache-Control':'no-store'},'body':json.dumps(data)}

def lambda_handler(event,context):
    if not isinstance(event,dict):return response(400,{'error':'Invalid request'})
    try:
        body=event.get('body')
        if body is None:return response(400,{'error':'JSON object with text is required'})
        payload=json.loads(body) if isinstance(body,str) else body
        if not isinstance(payload,dict):return response(400,{'error':'JSON object required'})
        value=payload.get('text')
        if not isinstance(value,str) or len(value)>10000:
            return response(400,{'error':'text must be a string of up to 10000 characters'})
        return response(200,analyze(value))
    except (ValueError,TypeError,UnicodeDecodeError):
        return response(400,{'error':'Invalid JSON'})
