from src.main import read_failure_log, isolate_vlan_73_udp_sequences, generate_minimal_reproducer, demo

def test_read_failure_log():
    log = '{"vlan": 73, "protocol": "UDP", "data": "test"}'
    assert read_failure_log(log) == {"vlan": 73, "protocol": "UDP", "data": "test"}

def test_isolate_vlan_73_udp_sequences():
    log = {"sequences": [{"vlan": 73, "protocol": "UDP", "data": "test"}, {"vlan": 74, "protocol": "TCP", "data": "ignore"}]}
    assert isolate_vlan_73_udp_sequences(log) == [{"vlan": 73, "protocol": "UDP", "data": "test"}]

def test_generate_minimal_reproducer():
    sequences = [{"vlan": 73, "protocol": "UDP", "data": "test"}]
    assert generate_minimal_reproducer(sequences) == {"sequence": {"vlan": 73, "protocol": "UDP", "data": "test"}}

def test_demo():
    assert demo() == {"sequence": {"vlan": 73, "protocol": "UDP", "data": "test"}}
