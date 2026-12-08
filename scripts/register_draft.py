"""Register an unopened draft in an explicitly selected local Jianying library."""
from pathlib import Path
import argparse,json,os,subprocess,time,uuid
def atomic(path,data):
    temp=path.with_name('.'+path.name+'.'+uuid.uuid4().hex)
    try:temp.write_text(json.dumps(data,ensure_ascii=False),encoding='utf-8');temp.replace(path)
    finally:temp.unlink(missing_ok=True)
def main():
    p=argparse.ArgumentParser();p.add_argument('draft',type=Path);p.add_argument('--library',type=Path,required=True);p.add_argument('--index',type=Path,required=True);p.add_argument('--allowed-root',type=Path,required=True);a=p.parse_args()
    draft=a.draft.resolve(strict=True);library=a.library.resolve(strict=True);root=a.allowed_root.resolve(strict=True);indexfile=a.index.resolve(strict=True)
    if not draft.is_relative_to(root):raise ValueError('Draft escapes --allowed-root')
    if os.name!='nt':raise ValueError('Automatic Jianying library registration is Windows-only; keep the self-contained draft for manual import on other systems')
    # This explicit CLI does not close applications or change global application settings.
    original=indexfile.read_bytes();index=json.loads(original.decode('utf-8-sig'));entries=index['all_draft_store'];link=library/draft.name
    same=[e for e in entries if Path(e['draft_fold_path'])==link]
    if same:
        if len(same)==1 and link.resolve(strict=True)==draft:print('Already registered: '+str(link));return
        raise FileExistsError('Conflicting draft index entry')
    if link.exists() and link.resolve(strict=True)!=draft:raise FileExistsError(link)
    data=json.loads((draft/'draft_content.json').read_text(encoding='utf-8-sig'));meta=json.loads((draft/'draft_meta_info.json').read_text(encoding='utf-8-sig'))
    now=time.time_ns()//1000;identifier=str(uuid.uuid4()).upper()
    data['id']=identifier
    meta.update(draft_id=identifier,draft_name=draft.name,draft_fold_path=link.as_posix(),draft_root_path=str(library),draft_cover=str(link/'draft_cover.jpg'),tm_draft_create=now,tm_draft_modified=now,tm_duration=data['duration'])
    entry=dict(meta,draft_json_file=str(link/'draft_content.json'),draft_new_version=data.get('new_version',''),draft_timeline_materials_size=sum(f.stat().st_size for f in (draft/'Resources').iterdir() if f.is_file()),draft_is_invisible=False,cloud_draft_cover=False,cloud_draft_sync=False,draft_is_cloud_temp_draft=False,streaming_edit_draft_ready=True)
    if indexfile.read_bytes()!=original:raise RuntimeError('Jianying index changed; exit the app and retry')
    backup=indexfile.with_name(indexfile.name+'.backup-'+uuid.uuid4().hex[:8]);backup.write_bytes(original)
    atomic(draft/'draft_content.json',data);atomic(draft/'draft_meta_info.json',meta)
    if not link.exists():
        env=dict(os.environ,FOREST_DRAFT_LINK=str(link),FOREST_DRAFT_SOURCE=str(draft))
        subprocess.run(['powershell','-NoProfile','-NonInteractive','-Command',"New-Item -ItemType Junction -Path $env:FOREST_DRAFT_LINK -Target $env:FOREST_DRAFT_SOURCE | Out-Null"],env=env,check=True)
    assert link.resolve(strict=True)==draft
    if indexfile.read_bytes()!=original:raise RuntimeError('Index changed while preparing library entry; do not overwrite it')
    entries.insert(0,entry)
    if isinstance(index.get('draft_ids'),int):index['draft_ids']+=1
    atomic(indexfile,index)
    assert sum(e['draft_id']==identifier for e in json.loads(indexfile.read_text(encoding='utf-8'))['all_draft_store'])==1
    print(json.dumps(dict(registered=True,draft=str(draft),library_link=str(link),index_backup=str(backup),ui_open_verified=False),ensure_ascii=False))
if __name__=='__main__':main()
