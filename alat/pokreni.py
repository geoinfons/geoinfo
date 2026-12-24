import runpy,sys,traceback,glob,time,os
os.makedirs('izlaz',exist_ok=True)
for k in open('alat/red.txt').read().split():
    t=time.time();print('=====',k,flush=True)
    try: runpy.run_path('alat/'+k,run_name='__main__')
    except BaseException: traceback.print_exc()
    print('-----',k,round(time.time()-t),'s',flush=True)
