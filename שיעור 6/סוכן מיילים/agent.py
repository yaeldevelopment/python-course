import argparse

import yaml

from classifier import classify_email
from gmail_client import get_gmail_service, ensure_labels, fetch_unsorted


def load_config(path="config.yaml"):
    """Read the settings from the YAML file into a dict."""
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def parse_args(default_limit):
    """Read command-line options. --limit falls back to the value in config.yaml."""
    parser = argparse.ArgumentParser(description="Sort Gmail inbox into labels.")
    parser.add_argument(
        "--limit",
        type=int,
        default=default_limit,
        help=f"max number of emails to process (default: {default_limit})",
    )
    return parser.parse_args()


def main():
    config = load_config()
    args = parse_args(config.get("limit", 5))
    service = get_gmail_service()

    # Make sure every category has a Gmail label, and print their IDs
    category_names = [c["name"] for c in config["categories"]]
    label_ids = ensure_labels(service, config["label_prefix"], category_names)
    print("Labels:", label_ids)
    print("=" * 40)

    # Get inbox messages that don't have any of our labels yet
    emails = fetch_unsorted(service, args.limit, set(label_ids.values()))

    if not emails:
        print("No unsorted messages found.")
        return

    # Classify each email (nothing is changed in Gmail yet)
    for email in emails:
        category = classify_email(email, config["categories"])
        print(f"{category} | {email['from']} | {email['subject']}")


if __name__ == "__main__":
    main()
