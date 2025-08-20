from typing import Dict, Any
import os

# Writes markdown files into a local vault folder (configure path in inputs)
async def run(inputs: Dict[str, Any]) -> Dict[str, Any]:
    op = inputs.get("op")
    if op == "write_note":
        path = inputs.get("path", "Notes/Note.md")
        content = inputs.get("content", "")
        vault_root = inputs.get("vault_root", os.getcwd())
        full = os.path.join(vault_root, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as f:
            f.write(content)
        return {"path": full}
    return {"note": "No-op"}
