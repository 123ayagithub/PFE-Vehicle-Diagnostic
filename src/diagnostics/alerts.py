from dataclasses import dataclass


@dataclass
class Alert:
    timestamp: float
    can_id: str
    message_name: str
    anomaly_type: str
    description: str
    severity: str
    source_file: str = ""

    def to_dict(self):
        return {
            "timestamp": self.timestamp,
            "can_id": self.can_id,
            "message_name": self.message_name,
            "anomaly_type": self.anomaly_type,
            "description": self.description,
            "severity": self.severity,
            "source_file": self.source_file,
        }