"""Read a checksum-pinned workbook or the corresponding IRW v4.0 tables.

Torun & Zorlu (2026), DOI 10.5281/zenodo.24116589, CC BY 4.0.
IRW row IDs are 1-based workbook order. No timestamps are reconstructed.
"""
import hashlib
import io
import json
from pathlib import Path
from urllib.request import urlopen
import pandas as pd

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
SOURCE = DATA / "source.xlsx"
SOURCE_SHA = "b09c78d4d5b3d7408fa99418ab4b3d2d3664990b6c4ff9a7e23590194f690490"
URL = "https://zenodo.org/records/24116589/files/%C3%87al%C4%B1%C5%9Fma%20verileri.xlsx?download=1"
IRW = "https://redivis.com/api/v1/tables/datapages.item_response_warehouse_10:v4_0.torun_2026_{}/rows?format=csv"
BLOCKS = ["short_video_addiction", "academic_procrastination", "ok", "bis11"]
DIGEST = "ee2efd0d0e6fb52ce429bbc054f10ee2ad91868a978e1aa1958f7f97fce20c20"
COV = ["cov_gender","cov_year","cov_income_perception","cov_main_platform","cov_daily_short_video_hours"]

def digest(frame):
    rows = frame.iloc[:, 1:].fillna("").values.tolist()
    return hashlib.sha256(json.dumps(rows, ensure_ascii=False, separators=(",",":")).encode()).hexdigest()

def fetch(url):
    with urlopen(url, timeout=60) as response:
        return response.read()

def from_irw(labels, cache=DATA / "irw"):
    """Decode the original labels from IRW codes; preserve the real missing value."""
    cache.mkdir(exist_ok=True, parents=True)
    book = pd.read_csv(DATA / "codebook.csv")
    headers = book.source_question.tolist()
    ids = list(range(1,572))
    parts, pending = [], {}
    cov = None
    for block in BLOCKS:
        path = cache / (block + ".csv")
        if path.exists():
            raw = path.read_bytes()
        else:
            raw = pending[path] = fetch(IRW.format(block))
        table = pd.read_csv(io.BytesIO(raw))
        c = table[["id", *COV]].drop_duplicates().set_index("id").sort_index()
        if c.index.tolist() != ids or (cov is not None and not cov.equals(c)):
            raise ValueError("IRW covariate mismatch: " + block)
        cov = c
        parts.append(table.pivot(index="id",columns="item",values="resp"))
    items = pd.concat(parts, axis=1).sort_index()
    if items.shape != (571,75) or items.isna().any().any():
        raise ValueError("Incomplete IRW items")
    result = pd.DataFrame({"timestamp_unavailable":[None]*571},index=ids)
    result["gender"] = cov.iloc[:,0].map({"kad_n":"Kadın","erkek":"Erkek"})
    result["year"] = cov.iloc[:,1].map({f"{i}_s_n_f":f"{i}. Sınıf" for i in range(1,5)})
    result["income"] = cov.iloc[:,2].map({"alt":"Alt","orta":"Orta","st":"Üst"})
    result["platform"] = cov.iloc[:,3]
    result["duration"] = cov.iloc[:,4]
    for header in headers:
        code = header.split(".")[0]
        block = next(i for i,prefix in enumerate(["KVB","AEÖ","ÖK","BD"]) if code.startswith(prefix))
        result[header] = items[code].map(dict(enumerate(labels[block],1)))
    result = result.reset_index(drop=True)
    if digest(result) != DIGEST:
        raise ValueError("IRW data differ from audited values. Check the source version.")
    for path, raw in pending.items():
        path.write_bytes(raw)
    return result

def read_survey(labels, path=SOURCE):
    path = Path(path)
    if path == SOURCE and not path.exists():
        if not all((DATA / "irw" / (b + ".csv")).exists() for b in BLOCKS):
            try:
                raw = fetch(URL)
                if hashlib.sha256(raw).hexdigest() != SOURCE_SHA:
                    raise ValueError("Unexpected workbook version")
                path.write_bytes(raw)
            except (OSError, ValueError) as err:
                print("Zenodo unavailable or changed:", err)
        if not path.exists():
            print("Using IRW v4.0 (no timestamps).")
            return from_irw(labels)
    if hashlib.sha256(path.read_bytes()).hexdigest() != SOURCE_SHA:
        raise ValueError("Unrecognized workbook. Check data/source.xlsx.")
    frame = pd.read_excel(path)
    if frame.iloc[:,0].isna().any() or frame.iloc[:,0].duplicated().any():
        raise ValueError("Missing or duplicate timestamp")
    if digest(frame) != DIGEST:
        raise ValueError("Unexpected survey values")
    return frame
