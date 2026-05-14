from pathlib import Path

from novel_agent.workflows.demo import run_demo


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    run_demo(base_dir=base_dir)


if __name__ == "__main__":
    main()
