from solidserver_client import SolidServerClient
from models import DNSRecord

def reconcile(records, client: SolidServerClient, dry_run=False):
    actions = []

    for record in records:
        exists = client.record_exists(record)

        if not exists:
            actions.append(("create", record))
            if not dry_run:
                client.create_record(record)

    return actions