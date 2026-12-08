"""Verify the manifest and install into a project or an explicitly chosen empty target."""
from pathlib import Path
import argparse,hashlib,json,os,shutil,uuid
SOURCE=Path(__file__).resolve().parents[1]
NAME='forest-physician-video'
def sha(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''):h.update(chunk)
    return h.hexdigest()
def verify(root,manifest):
    for row in manifest['files']:
        relative=Path(row['path'])
        if relative.is_absolute() or '..' in relative.parts:raise ValueError('Unsafe manifest path')
        path=root/relative
        if path.is_symlink() or not path.resolve().is_relative_to(root.resolve()):raise ValueError('Manifest path escapes skill directory')
        if not path.is_file() or path.stat().st_size!=row['bytes'] or sha(path)!=row['sha256']:raise ValueError('Manifest mismatch: '+row['path'])
    return len(manifest['files'])
def main():
    p=argparse.ArgumentParser();p.add_argument('--project-root',type=Path);p.add_argument('--target',type=Path);p.add_argument('--verify-only',action='store_true');a=p.parse_args()
    if a.project_root and a.target:raise ValueError('Choose --project-root OR --target')
    manifest=json.loads((SOURCE/'SHA256SUMS.json').read_text(encoding='utf-8'))
    count=verify(SOURCE,manifest)
    if a.verify_only:print(json.dumps(dict(verified=True,files=count,source=str(SOURCE)),ensure_ascii=False));return
    if not (a.project_root or a.target):raise ValueError('Specify a project root or an explicit skill target')
    target=(a.target.expanduser() if a.target else a.project_root.expanduser()/'.agents/skills'/NAME).resolve()
    if target==SOURCE:print('Already installed in this project: '+str(target));return
    parent=target.parent;parent.mkdir(parents=True,exist_ok=True)
    if target.exists():
        try:verify(target,manifest)
        except Exception as error:raise FileExistsError('Target contains another revision. Preserve it and choose a new target: '+str(target)) from error
        print('Identical skill already installed: '+str(target));return
    staging=parent/('.'+NAME+'-install-'+uuid.uuid4().hex)
    staging.mkdir()
    for row in manifest['files']+[{'path':'SHA256SUMS.json'}]:
        source=SOURCE/row['path'];dest=staging/row['path'];dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(source,dest)
    verify(staging,manifest)
    # Both directory endpoints must remain under the explicitly selected parent.
    for folder in (staging,target):
        if not folder.resolve().is_relative_to(parent.resolve()):raise ValueError('Install directory escaped selected target parent')
    os.replace(staging,target)
    print(json.dumps(dict(installed=True,skill=str(target),files=count,invocation='$forest-physician-video',note='Refresh or reopen the host Agent session if skill discovery is cached. No account, application, model or voice was installed.'),ensure_ascii=False))
if __name__=='__main__':main()
