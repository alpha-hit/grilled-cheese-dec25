import os, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main import LINE

def test_line():
    assert LINE.strip() == LINE and "\n" not in LINE
    assert len(LINE) <= 200, len(LINE)
    print(len(LINE), LINE)

def test_run_writes_entry():
    with tempfile.TemporaryDirectory() as td:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=td)
        out = subprocess.run([sys.executable, "main.py"], capture_output=True, text=True, env=env,
                             cwd=os.path.dirname(os.path.abspath(__file__)))
        assert out.returncode == 0, out.stderr
        assert out.stdout.strip() == LINE
        assert open(os.path.join(td, "entry.txt"), encoding="utf-8").read().strip() == LINE

if __name__ == "__main__":
    test_line(); test_run_writes_entry(); print("OK")
