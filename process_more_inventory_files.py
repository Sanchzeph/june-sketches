import json
import subprocess
import sys
from pathlib import Path


PYTHON = Path(r"C:\Users\HomePC\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe")
WORKBENCH = Path(__file__).with_name("drug_list_workbench.py")
GENERICS = Path(__file__).with_name("june_generics_cleaned.json")
MASTER = Path(__file__).with_name("June_Master_Drug_List_Cleaned.xlsx")


def safe_name(path: Path) -> str:
    return path.stem.replace(" ", "_").replace("-", "_")


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python process_more_inventory_files.py <inventory1.csv> [inventory2.csv ...]")
        sys.exit(1)

    inputs = [Path(p) for p in sys.argv[1:]]
    base_out = Path(__file__).with_name("more_inventory_outputs")
    base_out.mkdir(exist_ok=True)
    summaries = []

    for inventory in inputs:
        out_dir = base_out / safe_name(inventory)
        cmd = [
            str(PYTHON),
            str(WORKBENCH),
            "--inventories",
            str(inventory),
            "--generics-json",
            str(GENERICS),
            "--master-list",
            str(MASTER),
            "--output-dir",
            str(out_dir),
        ]
        subprocess.run(cmd, check=True)
        summary_path = out_dir / "summary.json"
        if summary_path.exists():
            summaries.append(json.loads(summary_path.read_text(encoding="utf-8")))

    summary_file = base_out / "all_runs_summary.json"
    summary_file.write_text(json.dumps(summaries, indent=2), encoding="utf-8")
    print(json.dumps({"runs": len(summaries), "summary": str(summary_file)}, indent=2))


if __name__ == "__main__":
    main()
