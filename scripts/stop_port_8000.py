import subprocess
import sys

try:
    out = subprocess.check_output("netstat -ano", shell=True, stderr=subprocess.DEVNULL).decode(errors='ignore')
except Exception as e:
    print('Failed to run netstat:', e)
    sys.exit(1)

pids = set()
for line in out.splitlines():
    if ':8000' in line:
        parts = line.split()
        if parts:
            pid = parts[-1]
            if pid.isdigit():
                pids.add(pid)

if not pids:
    print('No process listening on :8000')
    sys.exit(0)

for pid in pids:
    print(f'Killing PID {pid}')
    try:
        subprocess.check_call(['taskkill', '/PID', pid, '/F'])
    except subprocess.CalledProcessError as e:
        print('Failed to kill PID', pid, e)

print('Done')
