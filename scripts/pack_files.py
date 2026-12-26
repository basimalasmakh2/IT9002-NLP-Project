"""Packs the project files on my Google Drive into the two zip files that the notebooks download.
I ran it once in Google Colab. You do not need it to run the notebooks."""
from google.colab import drive
drive.mount('/content/drive')
import os, shutil, zipfile

ROOT = '/content/drive/MyDrive'
PROJ, OUT = f'{ROOT}/IT9002_project', f'{ROOT}/IT9002_download'
os.makedirs(OUT, exist_ok=True)

# 1) choose the files: data, models, figures and the result tables. Nothing else in the folder is packed
packs = {'IT9002_files.zip': [], 'IT9002_xlmr.zip': []}
for folder, _, names in os.walk(PROJ):
    for n in sorted(names):
        path = os.path.join(folder, n)
        rel = os.path.relpath(path, PROJ)
        top = rel.split('/')[0]
        wanted = top in ('data', 'models', 'figures') or (top == rel and n.endswith(('.csv', '.json')))
        if not wanted or n == 'sanad_all.parquet' or n.endswith('.ipynb'):      # Step 1 can make sanad_all again
            print('not packed:', rel); continue
        packs['IT9002_xlmr.zip' if rel.startswith('models/xlmr_sanad') else 'IT9002_files.zip'].append((path, rel))

# 2) show every file, so I can check that nothing private is in there
gb = lambda files: sum(os.path.getsize(p) for p, _ in files) / 1e9
for z, files in packs.items():
    print(f'\n===== {z}: {len(files)} files, {gb(files):.2f} GB =====')
    for path, rel in files:
        print(f'{os.path.getsize(path) / 1e6:>9.1f} MB  {rel}')
need, free = sum(gb(f) for f in packs.values()), shutil.disk_usage(ROOT).free / 1e9
print(f'\nSpace needed on Drive: {need:.1f} GB | free: {free:.1f} GB')
assert free > need + 0.5, 'Not enough free space on Drive'

# 3) make each zip in Colab, check it, then copy it to Drive
for z, files in packs.items():
    tmp = f'/content/{z}'
    with zipfile.ZipFile(tmp, 'w', zipfile.ZIP_STORED) as f:
        for path, rel in files:
            f.write(path, f'IT9002_project/{rel}')
    assert zipfile.ZipFile(tmp).testzip() is None, f'{z} is damaged'
    shutil.copy(tmp, f'{OUT}/{z}')
    same = os.path.getsize(tmp) == os.path.getsize(f'{OUT}/{z}')
    print(f'{z}: {os.path.getsize(tmp) / 1e9:.2f} GB, copied correctly: {same}')
drive.flush_and_unmount()                                    # wait until Drive has everything
print('Done. The two files are in MyDrive/IT9002_download')
