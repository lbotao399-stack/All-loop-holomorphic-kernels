"""Direct references to other chapters and citations to the redline master."""
from pathlib import Path
import argparse
import os
import re
import tempfile
import fitz

def link_chapters(directory, master):
    directory=Path(directory)
    master=Path(master)
    relative=os.path.relpath(master, directory).replace(os.sep, '/')
    with fitz.open(master) as pdf:
        targets=pdf.resolve_names()
    files=sorted(directory.glob('*.pdf'))
    assert len(files)==19
    total=0
    for f in files:
        edited=0
        with fitz.open(f) as d:
            for page in d:
                for link in page.get_links():
                    path=link.get('file','')
                    name=link.get('nameddest','')
                    if path and '#nameddest=' in path:
                        name=path.partition('#nameddest=')[2]
                    elif name.startswith('cite.') and not f.name.startswith('19_'):
                        pass
                    else:
                        continue
                    assert name in targets, (f,name)
                    action=f'<</S/GoToR/F{fitz.get_pdf_str(relative)}/D{fitz.get_pdf_str(name)}>>'
                    d.xref_set_key(link['xref'],'A',action)
                    edited+=1
            if edited:
                with tempfile.NamedTemporaryFile(dir=directory,delete=False,suffix='.tmp') as tmp:
                    d.save(tmp.name,garbage=1,deflate=True)
        if edited:
            os.chmod(tmp.name,0o644)
            os.replace(tmp.name,f)
        total+=edited
    print(f'Linked {total} references across {len(files)} PDFs to {relative}.')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory',type=Path,nargs='?',default=Path('pdf_chapters'))
    parser.add_argument('master',type=Path,nargs='?',default=Path('main_redline.pdf'))
    args=parser.parse_args()
    link_chapters(args.directory,args.master)
