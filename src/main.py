import json

def read_failure_log(log: str) -> dict:
    """Reads a failure log and returns its content as a dictionary."""
    return json.loads(log)

def isolate_vlan_73_udp_sequences(log: dict) -> list:
    """Isolates UDP sequences from VLAN 73 in the log."""
    return [seq for seq in log.get("sequences", []) if seq.get("vlan") == 73 and seq.get("protocol") == "UDP"]

def generate_minimal_reproducer(sequences: list) -> dict:
    """Generates a minimal reproducer from the isolated sequences."""
    return {"sequence": sequences[0]} if sequences else {}

def demo() -> dict:
    """Runs the workflow on small built-in realistic sample data."""
    log = '{"sequences": [{"vlan": 73, "protocol": "UDP", "data": "test"}, {"vlan": 74, "protocol": "TCP", "data": "ignore"}]}'
    sequences = isolate_vlan_73_udp_sequences(read_failure_log(log))
    return generate_minimal_reproducer(sequences)

if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
