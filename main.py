import yaml
import argparse
from netlogon_parser import parse_netlogon
from solidserver_client import SolidServerClient
from reconcile import reconcile

def load_config():
    with open("config.yaml") as f:
        return yaml.safe_load(f)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("netlogon_file")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    cfg = load_config()

    client = SolidServerClient(
        url=cfg["solidserver"]["url"],
        username=cfg["solidserver"]["username"],
        password=cfg["solidserver"]["password"],
        dns_view=cfg["solidserver"]["dns_view"],
    )

    records = parse_netlogon(args.netlogon_file)
    actions = reconcile(records, client, dry_run=args.dry_run)

    for action, record in actions:
        print(f"{action.upper()}: {record.name} {record.type} → {record.value}")

if __name__ == "__main__":
    main()