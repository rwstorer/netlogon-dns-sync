from dataclasses import dataclass
from typing import Optional

@dataclass
class DNSRecord:
    zone: str
    name: str
    type: str
    value: str
    priority: Optional[int] = None
    weight: Optional[int] = None
    port: Optional[int] = None