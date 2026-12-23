"""Download three Singapore Department of Statistics tables from data.gov.sg, the government's open-data portal.
    python3 scripts/fetch.py        (standard library only, no key)

One request at a time with a pause between them, because data.gov.sg limits request rates. Each table needs its
notes, then a download asked for, polled and fetched. Writes archive/<name>.csv as downloaded, archive/<name>-notes.json
(title, notes, dates) and archive/sources.json (URL, bytes, sha256, date). Stops at once if a request is refused.
"""
import datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets)"
NOTES = "https://api-production.data.gov.sg/v2/public/api/datasets/{}/metadata"
API = "https://api-open.data.gov.sg/v1/public/api/datasets/{}/{}"
PAUSE = 12  # seconds between requests
# file name: dataset id, title on data.gov.sg, the SingStat table it is adapted from
TABLES = {
    "births-and-fertility-rates": ("d_e39eeaeadb571c0d0725ef1eec48d166", "Births And Fertility Rates, Annual", "M810091"),
    "live-births-monthly": ("d_74bb972253e5501fbf87450ffdb1c7f6", "Live-Births By Sex And Ethnic Group, Monthly", "M810051"),
    "median-age-first-birth": ("d_d032130d8b6425287566bd439f13d21c", "Median Age Of Mothers At First Birth, Annual", "M810741"),
}


def get(url, tries=5):
    for attempt in range(1, tries + 1):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=90) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001 - wait and retry (429 means too many requests), then fail loudly
            if attempt == tries or getattr(e, "code", None) in (401, 403, 404):
                raise SystemExit(f"fetch: {url.split('?')[0]}: {e}")
            time.sleep(20 * attempt)


def download(dataset):
    get(API.format(dataset, "initiate-download"))
    for _ in range(15):
        time.sleep(PAUSE)
        data = json.loads(get(API.format(dataset, "poll-download"))).get("data") or {}
        if data.get("url"):
            time.sleep(2)
            return get(data["url"])
    raise SystemExit(f"fetch: {dataset}: the download never became ready")


files = []
for name, (dataset, title, table) in TABLES.items():
    if files:
        time.sleep(PAUSE)
    notes = json.loads(get(NOTES.format(dataset)))["data"]
    if notes["name"] != title or table not in notes["description"] or notes.get("isDeprecated"):
        raise SystemExit(f"fetch: {dataset} is now {notes['name']!r}, expected {title!r} from {table}")
    time.sleep(PAUSE)
    body = download(dataset)
    if not body.lstrip(b"\xef\xbb\xbf").startswith(b"DataSeries,"):
        raise SystemExit(f"fetch: {name}: not the expected file ({len(body)} bytes, {body[:80]!r})")
    (ARCHIVE / f"{name}.csv").write_bytes(body)
    keep = {k: notes[k] for k in ("datasetId", "name", "description", "lastUpdatedAt", "coverageStart", "coverageEnd")}
    (ARCHIVE / f"{name}-notes.json").write_text(json.dumps(keep, indent=2, ensure_ascii=False) + "\n")
    files.append({"name": f"{name}.csv", "title": title, "page": f"https://data.gov.sg/datasets/{dataset}/view",
                  "url": API.format(dataset, "initiate-download"), "singstatTable": table, "updatedBySource": notes["lastUpdatedAt"],
                  "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()})
    print(f"{name}: {len(body)} bytes, updated {notes['lastUpdatedAt']}", flush=True)

(ARCHIVE / "sources.json").write_text(json.dumps(
    {"retrieved": datetime.date.today().isoformat(), "userAgent": UA, "files": files}, indent=2) + "\n")
