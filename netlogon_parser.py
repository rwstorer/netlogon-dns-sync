import re
from models import DNSRecord

### TODO: Add CNAME parsing

SRV_PATTERN = re.compile(
    r"^(\S+)\s+SRV\s+(\d+)\s+(\d+)\s+(\d+)\s+(\S+)$"
)

A_PATTERN = re.compile(
    r"^(\S+)\s+A\s+(\d+\.\d+\.\d+\.\d+)$"
)

def parse_netlogon(path: str) -> list[DNSRecord]:
    records = []

    with open(path, "r") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith(";"):
                continue

            # SRV
            m = SRV_PATTERN.match(line)
            if m:
                name, priority, weight, port, target = m.groups()
                zone = name.split(".", 1)[1]
                records.append(
                    DNSRecord(
                        zone=zone,
                        name=name,
                        type="SRV",
                        value=target,
                        priority=int(priority),
                        weight=int(weight),
                        port=int(port),
                    )
                )
                continue

            # A
            m = A_PATTERN.match(line)
            if m:
                name, ip = m.groups()
                zone = name.split(".", 1)[1]
                records.append(
                    DNSRecord(
                        zone=zone,
                        name=name,
                        type="A",
                        value=ip,
                    )
                )
                continue

    return records