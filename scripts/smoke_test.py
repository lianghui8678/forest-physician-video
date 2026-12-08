"""Eight-second integration test using AI reference stills and a synthetic tone, no voice clone."""
from pathlib import Path
import argparse,json,shutil,subprocess,sys,os
os.environ.setdefault('PYTHONUTF8','1')
HERE=Path(__file__).resolve().parent
SKILL=HERE.parent
def main():
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);p.add_argument('--font',type=Path);p.add_argument('--8k',dest='eightk',action='store_true');a=p.parse_args();run=a.output.resolve()
    if run.exists():raise FileExistsError('Smoke test uses a fresh isolated output directory')
    run.parent.mkdir(parents=True,exist_ok=True)
    script=run.parent/(run.name+'-script.txt');script.write_text('庭院里草木繁茂。\n老先生整理药案。\n骨骼模型仅作示意。\n',encoding='utf-8')
    def cli(*args):subprocess.run([sys.executable,str(HERE/'video_workflow.py'),*map(str,args)],check=True)
    extra=['--font',str(a.font)] if a.font else []
    cli('init',run,'--script',script,'--title','技术验收短片',*extra)
    audio=run/'qa/synthetic-fixture.m4a'
    subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i','sine=frequency=330:sample_rate=44100:duration=8','-c:a','aac','-b:a','96k',str(audio)],check=True)
    cli('ingest',run,'--audio',audio)
    words=[dict(text='庭院里草木繁茂',start=.1,end=2.3),dict(text='老先生整理药案',start=2.6,end=4.6),dict(text='骨骼模型仅作示意',start=5.0,end=7.8)]
    # Explicit technical fixture, not ASR claimed to have heard speech in a tone.
    (run/'asr-raw.json').write_text(json.dumps(words,ensure_ascii=False),encoding='utf-8')
    cli('review',run);cli('captions',run);cli('align',run)
    for image,id in [('physician.png','P01'),('bone.png','B01')]:cli('import-image',run,'--source',SKILL/'assets/reference'/image,'--id',id,'--generator','packaged AI reference; technical fixture only')
    board=dict(title='技术验收',scenes=[dict(start=0,file='assets/P01.png',meaning='技术测试人物',shot_size='中'),dict(start=2.6,file='assets/P01.png',meaning='技术测试药案',shot_size='近')],bone_library=[dict(file='assets/B01.png',meaning='技术测试骨模型',shot_size='特')],titles=[dict(start=.1,end=2,text='技术验收',size=80,native_pop=True)],require_bone_visuals=True)
    storyboard=run/'qa/storyboard.json';storyboard.write_text(json.dumps(board,ensure_ascii=False),encoding='utf-8')
    cli('plan',run,'--storyboard',storyboard);cli('contact-sheet',run);cli('render',run);cli('verify',run)
    # A meaningful negative check: never silently slice an eleven-character caption.
    good=(run/'caption-source.txt').read_text(encoding='utf-8')
    (run/'caption-source.txt').write_text('庭院里草木繁茂老先生整理药案骨骼模型仅作示意',encoding='utf-8')
    rejected=subprocess.run([sys.executable,str(HERE/'video_workflow.py'),'captions',str(run)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL).returncode!=0
    (run/'caption-source.txt').write_text(good,encoding='utf-8')
    assert rejected
    # A source altered after rendering must fail the cache/provenance check.
    source=run/'assets/B01.png';stamp=source.stat().st_mtime_ns
    os.utime(source,ns=(stamp+1000000000,stamp+1000000000))
    stale_rejected=subprocess.run([sys.executable,str(HERE/'video_workflow.py'),'verify',str(run)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL).returncode!=0
    os.utime(source,ns=(stamp,stamp));assert stale_rejected
    subprocess.run([sys.executable,str(HERE/'core/export_jianying.py'),str(run),'--draft-name','技术验收草稿','--no-archive'],check=True)
    draft=run/'剪映工程/技术验收草稿'
    subprocess.run([sys.executable,str(HERE/'check_draft.py'),str(draft)],check=True)
    relocated=run/'qa/relocated/技术验收草稿';relocated.parent.mkdir(parents=True,exist_ok=True);shutil.copytree(draft,relocated)
    subprocess.run([sys.executable,str(relocated/'修复素材路径.py')],check=True)
    subprocess.run([sys.executable,str(HERE/'check_draft.py'),str(relocated),'--report',str(run/'qa/relocated-check.json')],check=True)
    if a.eightk:subprocess.run([sys.executable,str(HERE/'export_8k.py'),str(run)],check=True)
    report=dict(passed=True,fixture_audio='synthetic sine; not speech or a cloned voice',duration=8,original_aac_integrity=True,ten_character_guard=True,stale_source_guard=True,self_contained_draft=True,relocated_draft=True,ui_review='not_performed_by_this_test',eightk_requested=a.eightk)
    (run/'qa/smoke-result.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(report,ensure_ascii=False))
if __name__=='__main__':main()
