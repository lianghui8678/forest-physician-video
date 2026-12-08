"""Build shareable ZIP and .skill archives with reproducible file inventory."""
from pathlib import Path
import argparse,hashlib,json,shutil,zipfile
SKILL=Path(__file__).resolve().parents[1]
def main():
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);a=p.parse_args();output=a.output.resolve();output.mkdir(parents=True,exist_ok=True)
    def allowed(f):return f.is_file() and not f.is_symlink() and not any(x in f.parts for x in ('__pycache__','.git','.venv')) and f.suffix!='.pyc' and f.name not in ('SHA256SUMS.json','.local.json')
    files=sorted(f for f in SKILL.rglob('*') if allowed(f))
    manifest=dict(skill='forest-physician-video',version='1.0.0',files=[dict(path=f.relative_to(SKILL).as_posix(),bytes=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest()) for f in files])
    (SKILL/'SHA256SUMS.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
    files.append(SKILL/'SHA256SUMS.json')
    powershell='''param([Parameter(Mandatory=$true)][string]$ProjectRoot,[string]$Python="python")
$ErrorActionPreference="Stop"
& $Python (Join-Path $PSScriptRoot "forest-physician-video/scripts/install_skill.py") --project-root $ProjectRoot
if($LASTEXITCODE -ne 0){throw "Skill installation failed"}
'''
    shell='''#!/bin/sh
set -eu
if [ "$#" -ne 1 ]; then echo 'Usage: sh install.sh /path/to/project'; exit 2; fi
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
exec python3 "$ROOT/forest-physician-video/scripts/install_skill.py" --project-root "$1"
'''
    outer_readme=(SKILL/'references/installation.md').read_text(encoding='utf-8').replace('](environment.md)','](forest-physician-video/references/environment.md)')
    archive=output/'forest-physician-video-v1.0.0-安装包.zip'
    with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for f in files:z.write(f,Path(SKILL.name)/f.relative_to(SKILL))
        z.writestr('安装Skill.ps1',powershell.encode('utf-8-sig'));z.writestr('install.sh',shell);z.writestr('安装与调用说明.md',outer_readme)
    with zipfile.ZipFile(archive) as z:assert z.testzip() is None
    standard=output/'forest-physician-video-v1.0.0.skill'
    with zipfile.ZipFile(standard,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for f in files:z.write(f,Path(SKILL.name)/f.relative_to(SKILL))
    for f in (archive,standard):
        (output/(f.name+'.sha256')).write_text(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+f.name+'\n',encoding='utf-8')
    record=dict(version='1.0.0',skill_files=len(files),zip=str(archive),skill_archive=str(standard),bytes=archive.stat().st_size,personal_voice_or_tokens_included=False)
    (output/'打包记录.json').write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(record,ensure_ascii=False))
if __name__=='__main__':main()
