import sys,json,shutil,traceback,contextlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3];sys.path.insert(0,str(ROOT))
R=Path(__file__).resolve().parent
status={}
for task in ['hk_artifacts','live','public']:
 try:
  with (R/(task+'_export.log')).open('w') as log,contextlib.redirect_stdout(log),contextlib.redirect_stderr(log):
   if task=='hk_artifacts':
    from scripts import update_hkconnect_artifacts as m
    m.TRACKED_JSON=R/'hk_tracked_validation.json'
    m.OUTPUT_PATHS={k:R/('hk_'+k+'.png') for k in m.OUTPUT_PATHS}
   elif task=='live':
    from scripts import export_live_platform_data as m
    m.LIVE_DIR=R/'live_validation'
   else:
    from scripts import generate_public_snapshot as m
    dest=R/'public_details_validation';shutil.copytree(m.STRATEGIES_DIR,dest,dirs_exist_ok=True)
    m.STRATEGIES_DIR=dest;m.OUTPUT_PATH=R/'public_snapshot_validation.json'
   m.main()
  status[task]={'status':'pass','isolated':True}
 except Exception as exc:
  status[task]={'status':'blocked','error':str(exc),'isolated':True}
  with (R/(task+'_export.log')).open('a') as log:traceback.print_exc(file=log)
(R/'export_validation.json').write_text(json.dumps(status,ensure_ascii=False,indent=2))
print(json.dumps(status,ensure_ascii=False))
