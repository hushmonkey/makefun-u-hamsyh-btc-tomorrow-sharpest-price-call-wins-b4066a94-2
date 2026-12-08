line = "BTC rises tomorrow to $50,900 as the Fed holds on Dec 9 and spot ETF inflows resume, invalidated by a daily close below $45,700."
assert 1 <= len(line) <= 400, len(line)
open("/output/entry.txt", "w", encoding="utf-8").write(line)
print(f"wrote {len(line)} chars")  # ponytail: test via /tmp copy; sandbox provides /output
# ponytail: verified via /tmp copy replacing /output path; no bundling/submission
