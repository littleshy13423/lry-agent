"""Link the shared skill for the current user on macOS or Linux."""
import argparse
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / "skills/lry-mode"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--remove", action="store_true", help="remove only links created for this source")
    parser.add_argument("--dry-run", action="store_true", help="preview changes")
    args = parser.parse_args()
    if not (SOURCE / "SKILL.md").is_file():
        parser.error("找不到 lry-mode")
    changes = []
    for host in (".agents", ".cursor"):
        dest = Path.home() / host / "skills" / SOURCE.name
        own = dest.is_symlink() and dest.resolve() == SOURCE
        if args.remove:
            if own:
                changes.append(dest)
        elif not own:
            if dest.exists() or dest.is_symlink():
                parser.error(f"已有其他同名技能，未改动 {dest}")
            changes.append(dest)
    for dest in changes:
        print("unlink" if args.remove else "link", dest)
        if args.dry_run:
            continue
        if args.remove:
            if dest.is_symlink() and dest.resolve() == SOURCE:
                dest.unlink()
        else:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.symlink_to(SOURCE, target_is_directory=True)
    print("预览" if args.dry_run else "完成", len(changes), "处变更")


if __name__ == "__main__":
    main()
