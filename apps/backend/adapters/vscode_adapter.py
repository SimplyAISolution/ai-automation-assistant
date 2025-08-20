from typing import Dict, Any
import subprocess, os

# Minimal scaffold via filesystem; VS Code CLI integration can be added later.
async def run(inputs: Dict[str, Any]) -> Dict[str, Any]:
    op = inputs.get("op")
    if op == "scaffold_repo":
        name = inputs.get("name", "repo")
        os.makedirs(name, exist_ok=True)
        readme = os.path.join(name, "README.md")
        if not os.path.exists(readme):
            with open(readme, "w", encoding="utf-8") as f:
                f.write(f"# {name}\n")
        # Optional: open in Code
        if inputs.get("open_in_code"):
            try:
                subprocess.Popen(["code", name])
            except Exception as e:
                return {"dir": os.path.abspath(name), "warning": str(e)}
        return {"dir": os.path.abspath(name)}
    return {"note": "No-op"}
