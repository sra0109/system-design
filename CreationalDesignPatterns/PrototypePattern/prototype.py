
from dataclasses import dataclass, field
import copy


@dataclass
class ScanConfiguration:
    scan_type: str = "WIZ"
    severity: str = "High"
    timeout: int = 30
    excluded_paths: list = field(default_factory=list)

    def start_scan(self):
        print(
            f"Scan started with config: "
            f"{self.scan_type}, {self.severity}, "
            f"{self.timeout}, {self.excluded_paths}"
        )


class Prototype:
    def __init__(self, obj):
        self.original = obj

    def clone(self):
        return copy.deepcopy(self.original)


# Original object
original = ScanConfiguration(
    scan_type="WIZ",
    severity="High",
    timeout=30,
    excluded_paths=["/tmp", "/logs"]
)

# Clone 1
clone1 = Prototype(original).clone()
clone1.severity = "Medium"
clone1.excluded_paths.append("/cache")

# Clone 2
clone2 = Prototype(original).clone()
clone2.timeout = 120

original.start_scan()
clone1.start_scan()
clone2.start_scan()
