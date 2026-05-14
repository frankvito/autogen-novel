from __future__ import annotations

from pathlib import Path

from .novel_workflow import NovelWorkflow


def run_demo(base_dir: Path) -> None:
    config_path = base_dir / "examples" / "demo_book.json"
    workflow = NovelWorkflow.from_config_file(base_dir=base_dir, config_path=config_path)
    workflow.run()
    print(f"Demo completed. Outputs written to: {workflow.output_dir}")
