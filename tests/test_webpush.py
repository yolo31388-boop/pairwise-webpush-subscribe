import pytest
import fullstack.webpush as mod

CASES = [
    ("wps_validity_check", (1,)),
    ("wps_endpoint_dedupe", (1,)),
    ("wps_auto_resubscribe", (1,)),
    ("wps_payload_route", (1,)),
    ("wps_device_isolate", (1,)),
    ("wps_receipt", (1,)),
    ("load_webpush", (1,)),
    ("build_webpush", (1,)),
    ("render_webpush", (1,)),
    ("validate_webpush", (1,)),
    ("metrics_webpush", (1,)),
    ("audit_webpush", (1,)),
    ("fallback_webpush", (1,)),
    ("determinism_webpush", (1,)),
    ("replay_webpush", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
