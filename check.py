# Run before pushing: python3 check.py  (fails if README and index.html prompts drift)
import re, html
r = re.findall(r"```text\n(.*?)```", open("README.md").read(), re.S)
h = [html.unescape(x) for x in re.findall(r"<pre>(.*?)</pre>", open("index.html").read(), re.S)]
assert len(r) == len(h), f"README has {len(r)} prompts, index.html has {len(h)}"
for i, (a, b) in enumerate(zip(r, h), 1):
    assert a.strip() == b.strip(), f"prompt {i} differs"
print(f"{len(r)} prompts in sync")
