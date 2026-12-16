"""One-command reproduction after installing requirements. Logs all steps."""
from pathlib import Path
import subprocess,sys,time
ROOT=Path(__file__).resolve().parent
(ROOT/'results').mkdir(exist_ok=True)
start=time.perf_counter()
steps=[(['analysis.py'],'run_log.txt'),(['simulation.py'],'simulation_run_log.txt'),(['-m','unittest','-v','test_analysis','test_simulation'],'test_log.txt'),(['verify_results.py'],'verification_log.txt')]
for args,log in steps:
    print('Running',*args,flush=True)
    with (ROOT/'results'/log).open('w',encoding='utf-8') as f:
        subprocess.run([sys.executable,'-X','utf8',*args],cwd=ROOT,stdout=f,stderr=subprocess.STDOUT,check=True)
    print('PASS:',log,flush=True)
print(f'All checks passed in {time.perf_counter()-start:.2f} seconds.')
