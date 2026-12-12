import os, re, pathlib, botocore.session
for line in pathlib.Path("b2.env").read_text(encoding="utf-8").splitlines():
    m = re.match(r'^\s*([A-Z_]+)=(.+)$', line)
    if m: os.environ[m.group(1)] = m.group(2).strip()
c = botocore.session.get_session().create_client(
    "s3", endpoint_url="https://s3.eu-central-003.backblazeb2.com", region_name="eu-central-003")
pg = c.get_paginator("list_objects_v2")
objs, total = [], 0
for page in pg.paginate(Bucket="IntegrationMLOps", Prefix="dvc-storage/iris/"):
    for o in page.get("Contents", []):
        objs.append((o["Key"], o["Size"])); total += o["Size"]
print(f"{'Key':<62}{'Size':>10}")
print("-" * 72)
for k, s in sorted(objs):
    print(f"{k:<62}{s:>10}")
print("-" * 72)
print(f"{len(objs)} objets{'':<46}{total:>10} octets")
