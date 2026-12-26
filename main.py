import argparse
from organizer import organize_files


def main():
    parser = argparse.ArgumentParser(
        description="Automatically organize files by type."
    )

    parser.add_argument(
        "directory",
        help="Directory to organize"
    )

    parser.add_argument(
        "--execute",
        action="store_true",
        help="Move files instead of previewing changes"
    )

    args = parser.parse_args()

    try:
        results = organize_files(
            args.directory,
            dry_run=not args.execute
        )

        if not results:
            print("No files to organize.")
            return

        print("Organization results:\n" if args.execute
              else "Dry-run preview:\n")

        for source, destination in results:
            print(
                f"{source.name} -> "
                f"{destination.parent.name}/{destination.name}"
            )

        action = "organized" if args.execute else "to organize"
        print(f"\nTotal files {action}: {len(results)}")

        if not args.execute:
            print("Use --execute to apply changes.")

    except (OSError, ValueError) as error:
        parser.exit(1, f"Error: {error}\n")


if __name__ == "__main__":
    main()