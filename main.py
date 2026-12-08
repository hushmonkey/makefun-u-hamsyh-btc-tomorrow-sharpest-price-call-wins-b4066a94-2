line = "BTC rises tomorrow to $49,800 as a dovish Fed hold on Dec 9 revives spot ETF inflows, invalidated by a daily close below $46,200."
assert 1 <= len(line) <= 400, len(line)
open("/output/entry.txt", "w", encoding="utf-8").write(line)
print(f"wrote {len(line)} chars")  # ponytail: test via /tmp copy; sandbox provides /output
