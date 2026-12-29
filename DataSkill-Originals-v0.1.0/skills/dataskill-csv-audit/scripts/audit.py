"""Report only counts and record positions. Never write to the input."""
import csv, json, argparse
from collections import Counter

def audit(path, key=None, delimiter=','):
    if len(delimiter)!=1 or delimiter in '\r\n"':
        raise ValueError('Invalid delimiter')
    with open(path, encoding='utf-8-sig', newline='') as f:
        rows=csv.reader(f,delimiter=delimiter,strict=True)
        names=[v.strip() for v in next(rows,[])]
        if not names or not all(names) or len(set(names))!=len(names):
            raise ValueError('Need unique, non-empty column names')
        if key is not None and key not in names:
            raise ValueError('Unknown key')
        n=good=bad=repeats=0
        seen=set()
        missing=Counter()
        positions=[]
        for row in rows:
            n+=1
            if len(row)!=len(names):
                bad+=1
                if len(positions)<10: positions.append(n+1)
                continue
            good+=1
            record=dict(zip(names,map(str.strip,row)))
            missing.update(k for k,v in record.items() if not v)
            if key is not None and record[key]:
                if record[key] in seen: repeats+=1
                seen.add(record[key])
        return dict(records=n,width_valid=good,bad_width=bad,first_bad_records=positions,
                    blanks=dict(missing),duplicate_keys=repeats if key is not None else None)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('path')
    p.add_argument('--key')
    p.add_argument('--delimiter',default=',')
    try: print(json.dumps(audit(**vars(p.parse_args())),ensure_ascii=False,indent=2))
    except (ValueError,OSError,csv.Error) as err:p.error(str(err))
