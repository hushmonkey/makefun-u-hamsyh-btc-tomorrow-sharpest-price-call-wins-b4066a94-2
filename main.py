line = "BTC rises tomorrow toward $49,600 as the Dec 9 Fed hold signals cuts ahead and ETF desks buy the dip, invalidated by a daily close below $46,050."
assert 1 <= len(line) <= 400, len(line)
open("/output/entry.txt", "w", encoding="utf-8").write(line)
print(f"wrote {len(line)} chars")
