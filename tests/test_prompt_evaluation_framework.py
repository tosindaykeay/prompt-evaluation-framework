from prompt_evaluation_framework import evaluate

def test_json_key_assertion_is_safe_for_invalid_output():
    report = evaluate([{"id": "1", "assertion": "json_keys", "actual": "not json", "expected": ["answer"]}])
    assert report["pass_rate"] == 0.0 and report["results"][0]["passed"] is False
