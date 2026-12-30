import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from handler import lambda_handler

def invoke(payload):return lambda_handler({'body':json.dumps(payload)},None)
def test_counts():
    r=invoke({'text':'Hi there hi'})
    assert r['statusCode']==200
    assert json.loads(r['body'])=={'characters':11,'words':3,'unique_words':2}
def test_empty_string():
    assert json.loads(invoke({'text':''})['body'])['words']==0
def test_missing_text():assert invoke({})['statusCode']==400
def test_non_string():
    for value in (None,123,[],{}):assert invoke({'text':value})['statusCode']==400
def test_length_boundary():
    assert invoke({'text':'x'*10000})['statusCode']==200
    assert invoke({'text':'x'*10001})['statusCode']==400
def test_invalid_json():assert lambda_handler({'body':'{'},None)['statusCode']==400
def test_non_object_json():
    for x in ('null','[]','"text"'):
        assert lambda_handler({'body':x},None)['statusCode']==400
def test_non_dict_event():assert lambda_handler(None,None)['statusCode']==400

def test_sam_security_contract():
    # Inspect template text, not a substitute for SAM/cloud deployment validation.
    t=(Path(__file__).resolve().parents[1]/'template.yaml').read_text()
    assert 'ApiKeyRequired: true' in t
    assert 'AWSLambdaBasicExecutionRole' in t
    assert 'Action: s3:GetObject' in t and 'AWS:SourceArn:' in t
    assert 'S3ReadPolicy' not in t
    assert 'PublicAccessBlockConfiguration:' in t
    assert 'AWS::CloudWatch::Alarm' in t
    assert 'AWS::SNS::Topic' in t
