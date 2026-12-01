import argparse
import os
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--parallel', action='store_true')
    parser.add_argument('--include', default='')
    parser.add_argument('--browser', choices=['chromium','firefox','webkit'], default='chromium')
    parser.add_argument('--headed', action='store_true')
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        port = os.environ.get('RF_DEMO_PORT', '8765')
        env = dict(os.environ, PORT=port, BASE_URL=f'http://127.0.0.1:{port}', DEMO_DB=str(Path(tmp)/'catalog.sqlite'), BROWSER=args.browser, HEADLESS=str(not args.headed).lower())
        env['PATH'] = str(Path(sys.executable).parent) + os.pathsep + env.get('PATH', '')
        server = subprocess.Popen([sys.executable, 'demo/server.py'], cwd=ROOT, env=env)
        try:
            for _ in range(100):
                if server.poll() is not None:
                    raise RuntimeError('Demo server exited')
                try:
                    with urllib.request.urlopen(env['BASE_URL']+'/health', timeout=1) as response:
                        if response.status == 200:
                            break
                except OSError:
                    time.sleep(.1)
            else:
                raise RuntimeError('Demo server not ready')
            command = [sys.executable, '-m', 'pabot.pabot' if args.parallel else 'robot']
            if args.parallel:
                command += ['--processes', '2', '--command', 'python', '-m', 'robot', '--end-command']
            output = ROOT / 'results' / time.strftime('%Y%m%d-%H%M%S')
            command += ['--pythonpath', str(ROOT), '--outputdir', str(output), '--listener', f'allure_robotframework:{(output / "allure").relative_to(ROOT).as_posix()}']
            if args.include:
                command += ['--include', args.include]
            return subprocess.call(command + ['tests'], cwd=ROOT, env=env)
        finally:
            server.terminate()
            try:
                server.wait(timeout=10)
            except subprocess.TimeoutExpired:
                server.kill()
                server.wait()

if __name__ == '__main__':
    sys.exit(main())




