import json, sys
items = []
for line in sys.stdin:
    if line.startswith("+") and ":" in line and not line.startswith("+++"):
        k, v = line[1:].strip().split(":", 1)
        items.append((k, v))
items.sort()
print(json.dumps(dict(items), separators=(",", ":"), sort_keys=True))