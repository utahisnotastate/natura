import importlib.util
from pathlib import Path

_CORE = Path(__file__).resolve().parents[1] / "natura" / "core.py"
_spec = importlib.util.spec_from_file_location("natura_core_isolated", _CORE)
_core = importlib.util.module_from_spec(_spec)
assert _spec.loader is not None
_spec.loader.exec_module(_core)


class _Brain:
    def think(self, prompt: str) -> str:
        return f"echo:{prompt}"


def test_sovereign_model_wraps_brain():
    model = _core.SovereignModel(_Brain())
    resp = model.generate_content("hello")
    assert isinstance(resp, _core.GenerationResponse)
    assert resp.text == "echo:hello"
