"""Audit offset pagination integrity in offline job snapshots."""
import re

def analyze(payload):
    if not isinstance(payload,dict) or set(payload)!={'page_size','pages'}: raise ValueError('invalid payload')
    size,rows=payload['page_size'],payload['pages']
    if type(size) is not int or not 1<=size<=1000 or not isinstance(rows,list) or not 1<=len(rows)<=10000: raise ValueError('invalid page size or count')
    offsets=set(); seen=set(); duplicates=set(); totals=set(); short=[]; count=0
    for row in rows:
        if not isinstance(row,dict) or set(row)!={'offset','total','ids'}: raise ValueError('invalid page')
        off,total,ids=row['offset'],row['total'],row['ids']
        if type(off) is not int or not 0<=off<=10**7 or off%size or off in offsets or type(total) is not int or not 0<=total<=10**7 or not isinstance(ids,list) or len(ids)>size: raise ValueError('invalid offset, total or ids')
        offsets.add(off); totals.add(total)
        if len(ids)!=max(0,min(size,total-off)) or (off>=total and not (off==0 and total==0)): short.append(off)
        for ident in ids:
            if not isinstance(ident,str) or not re.fullmatch(r'job-[0-9]{1,12}',ident): raise ValueError('invalid posting id')
            if ident in seen: duplicates.add(ident)
            seen.add(ident); count+=1
    total=max(totals)
    expected=max(1,(total+size-1)//size)
    missing_count=expected-sum(off//size<expected for off in offsets)
    # Report missing count, not a potentially huge list of offsets.
    return {'observed_records':count,'unique_records':len(seen),'duplicate_ids':sorted(duplicates),'missing_page_count':missing_count,'inconsistent_totals':len(totals)>1,'page_length_mismatch_offsets':sorted(short),'complete':not duplicates and missing_count==0 and len(totals)==1 and not short and len(seen)==total}


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('duplicate JSON key')
        result[key] = value
    return result


def main():
    import argparse
    import json
    from pathlib import Path
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    args = parser.parse_args()
    try:
        if not args.input.is_file():
            raise ValueError('regular input file required')
        with args.input.open('rb') as handle:
            data = handle.read(2_000_001)
        if len(data) > 2_000_000:
            raise ValueError('input too large')
        result = analyze(json.loads(data, object_pairs_hook=_unique_object))
        print(json.dumps(result, indent=2, allow_nan=False))
    except (OSError, ValueError, TypeError, OverflowError, RecursionError) as exc:
        parser.exit(2, f'Invalid input: {type(exc).__name__}\n')


if __name__ == '__main__':
    main()
