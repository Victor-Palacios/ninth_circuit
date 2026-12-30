"""Bad JSON from the model is retried instead of failing the case (extract.py),
and the pre-filter eval's email step runs (it once shadowed audit())."""
import json

import pytest

extract = pytest.importorskip("pipeline.extract")


def test_retries_until_valid_json_and_retries_use_json_mode():
    replies = iter(['{"a": "x" and "y"}', '{"a": 1}'])
    modes = []

    def ask(json_mode):
        modes.append(json_mode)
        return json.loads(next(replies))

    assert extract.with_json_retries(ask) == {"a": 1}
    assert modes == [False, True]


def test_gives_up_after_the_last_attempt(capsys):
    calls = []

    def bad(json_mode):
        calls.append(json_mode)
        return json.loads('{"a": "said "no""}')

    with pytest.raises(json.JSONDecodeError):
        extract.with_json_retries(bad, attempts=3)
    assert calls == [False, True, True]
    assert "near:" in capsys.readouterr().out


def test_prefilter_eval_does_not_shadow_audit():
    """main() calls audit(); a local variable of that name made it crash."""
    import ast
    from pathlib import Path

    src = Path(__file__).resolve().parents[1] / "experiments" / "keyword_prefilter_eval.py"
    main = next(n for n in ast.parse(src.read_text()).body
                if isinstance(n, ast.FunctionDef) and n.name == "main")
    assigned = {t.id for n in ast.walk(main) if isinstance(n, ast.Assign)
                for t in n.targets if isinstance(t, ast.Name)}
    module_funcs = {n.name for n in ast.parse(src.read_text()).body if isinstance(n, ast.FunctionDef)}
    assert not assigned & module_funcs
