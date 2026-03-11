import requests
from models import DNSRecord

class SolidServerClient:
    def __init__(self, url, username, password, dns_view):
        self.url = url.rstrip("/")
        self.auth = (username, password)
        self.dns_view = dns_view

    def _get(self, endpoint, params=None):
        r = requests.get(f"{self.url}/rest/{endpoint}", params=params, auth=self.auth)
        r.raise_for_status()
        return r.json()

    def _post(self, endpoint, data):
        r = requests.post(f"{self.url}/rest/{endpoint}", data=data, auth=self.auth)
        r.raise_for_status()
        return r.json()

    def record_exists(self, record: DNSRecord) -> bool:
        params = {
            "dnsview": self.dns_view,
            "dnszone": record.zone,
            "name": record.name,
            "type": record.type,
        }
        result = self._get("dns_rr_list", params=params)
        return len(result) > 0

    def create_record(self, record: DNSRecord):
        data = {
            "dnsview": self.dns_view,
            "dnszone": record.zone,
            "name": record.name,
            "type": record.type,
            "value": record.value,
        }

        if record.type == "SRV":
            data.update({
                "priority": record.priority,
                "weight": record.weight,
                "port": record.port,
            })

        return self._post("dns_rr_add", data=data)