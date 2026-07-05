from pathlib import Path
import importlib.util


def load_generated_module():
    module_path = Path(__file__).resolve().parents[1] / "generated" / "message.py"
    assert module_path.exists(), "Expected generated module to exist"
    spec = importlib.util.spec_from_file_location("generated_message", module_path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def test_round_trip_serialization():
    module = load_generated_module()
    payload = module.Telemetry(7, "sensor", 21.5, True)

    raw = payload.serialize()
    restored = module.Telemetry.deserialize(raw)

    assert restored.device_id == 7
    assert restored.name == "sensor"
    assert restored.temperature == 21.5
    assert restored.active is True
