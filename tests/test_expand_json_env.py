import json
import subprocess
import sys


def test_expand_json_env_values_are_not_executed(tmp_path, repo_root):
    location = {
        "name": "my-location",
        "registry": "reg.io/a b;touch injected",
        "build_folder": "x$(touch injected2)",
    }
    subprocess.run(
        [sys.executable, str(repo_root / "src/expand_json_env.py")],
        cwd=tmp_path,
        env={"INPUT_LOCATION": json.dumps(location)},
        check=True,
    )
    out = subprocess.run(
        ["bash", "-c", 'source ./json_env; echo "$INPUT_NAME|$INPUT_REGISTRY|$INPUT_BUILD_FOLDER"'],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()
    assert out == "my-location|reg.io/a b;touch injected|x$(touch injected2)"
    assert not (tmp_path / "injected").exists()
    assert not (tmp_path / "injected2").exists()
