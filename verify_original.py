"""Recompute clean balanced accuracies from all seven frozen prediction ledgers."""
from collections import defaultdict
from pathlib import Path
import hashlib, io, csv, statistics, zipfile

here = Path(__file__).resolve().parent
archive = here / 'original_experiments.zip'
blocks = ['run_20260912_001', 'geometry_001', 'closest_002', 'spectral5_001',
          'external_002', 'bridge_001', 'phase_20260914_001']

def sha(data):
    return hashlib.sha256(data).hexdigest()

def summarize(z):
    output = io.StringIO()
    writer = csv.writer(output, lineterminator='\n')
    writer.writerow(['run','prefix','model','method','n_tasks','clean_BA_percent'])
    total = 0
    for block in blocks:
        names = [p for p in z.namelist() if p.endswith('/'+block+'/predictions.csv')]
        if len(names) != 1:
            raise ValueError(block)
        classes = defaultdict(lambda: [0,0])
        with io.TextIOWrapper(z.open(names[0]),encoding='utf-8',newline='') as fp:
            for row in csv.DictReader(fp):
                total += 1
                if float(row.get('amplitude',0)) != 0 or row.get('condition','clean') != 'clean':
                    continue
                key = (int(row['k']),row.get('kernel','rbf'),row['method'],
                       row.get('task','Hannover'),row.get('repeat','single'),row['label'])
                counts = classes[key]
                counts[0] += int(row['prediction'] == row['label'])
                counts[1] += 1
        # Within each repeat, pool held-out folds before averaging class recalls.
        values = {k: correct / n for k,(correct,n) in classes.items()}
        for i in range(2):
            grouped = defaultdict(list)
            for key,x in values.items():
                grouped[key[:-1]].append(x)
            values = {k: statistics.mean(v) for k,v in grouped.items()}
        tasks = defaultdict(list)
        for key,x in values.items():
            tasks[key[:-1]].append(x)
        for key,entries in sorted(tasks.items()):
            writer.writerow([block,*key,len(entries),f'{100*statistics.mean(entries):.5f}'])
    if total != 667512:
        raise ValueError(f'Unexpected number of archived prediction rows: {total}')
    return output.getvalue()

if __name__=='__main__':
    expected = (here/'original.sha256').read_text().split()[0]
    if sha(archive.read_bytes()) != expected:
        raise ValueError('Archive checksum mismatch')
    with zipfile.ZipFile(archive) as z:
        if z.testzip() is not None:
            raise ValueError('ZIP integrity check failed')
        result = summarize(z)
    if result != (here/'clean_scores.csv').read_text():
        raise ValueError('Score mismatch')
    print(result)
    print('Verified all seven ledgers and 667,512 prediction rows.')
