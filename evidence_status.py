import re

def country_name(value):
    value = str(value).strip()
    return {'UK':'United Kingdom','U.K.':'United Kingdom','US':'USA','United States':'USA','United States of America':'USA'}.get(value,value)

def source_ids(value):
    return list(dict.fromkeys(re.findall(r'\bS\d+\b',str(value))))

def evidence_status(value):
    # Historical labels are not independent proof of verification.
    value = str(value).lower()
    if 'supplied unedasiss screenshots' in value:
        return 'Partially verified — historical supplied evidence; current cycle pending'
    if 'supplied' in value and ('pdf' in value or 'screenshot' in value):
        return 'Partially verified — supplied material; current applicability pending'
    return 'Unverified — independent source recheck required'

def load_sheets(path):
    import pandas as pd
    sheets = pd.read_excel(path,sheet_name=None,dtype=str,keep_default_na=False)
    for frame in sheets.values():
        if 'country' in frame:
            frame['country'] = frame['country'].map(country_name)
        status = next((c for c in ('verification_status','status_check','status') if c in frame),None)
        if status:
            frame['original_evidence_status'] = frame[status]
            frame[status] = frame[status].map(evidence_status)
    return sheets
