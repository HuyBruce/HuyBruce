"""Read the sample receipt with the base model and the fine-tuned one; save the raw answers.

Usage: run_model.py IMAGE OUT.json RECEIPT_REPO
"""
import json
import sys
from pathlib import Path
from PIL import Image

img, out, repo = sys.argv[1], sys.argv[2], Path(sys.argv[3])
sys.path.insert(0, str(repo / "src"))
from receipt_vlm.extract import DEFAULT_MODEL, ReceiptExtractor  # noqa: E402

res = {}
for name, adapter in (("base", None), ("fine_tuned", str(repo / "outputs/adapters/lora_r16/epoch2"))):
    ex = ReceiptExtractor(adapter=adapter)
    image = Image.open(img)
    ex(image)  # warm-up, not timed
    p = ex(image)
    res[name] = {"fields": p.fields, "raw": p.raw, "confidence": p.conf, "latency_s": round(p.latency_s, 2)}
    del ex
Path(out).write_text(json.dumps({"model": DEFAULT_MODEL, **res}, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(res, ensure_ascii=True, indent=1))
