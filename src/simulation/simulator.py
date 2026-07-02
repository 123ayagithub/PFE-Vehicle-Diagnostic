import pandas as pd


def generate_normal_frames(num_cycles: int = 100, start_time: int = 0) -> pd.DataFrame:
    rows = []
    timestamp = start_time

    for i in range(num_cycles):
        rows.append({
            "timestamp": timestamp,
            "can_id": "0x0000011a",
            "dlc": 8,
            "data": "4e 40 04 aa 80 00 03 70",
            "source_file": "simulator",
            "label": "simulated_normal"
        })
        timestamp += 10

        rows.append({
            "timestamp": timestamp,
            "can_id": "0x00000120",
            "dlc": 4,
            "data": f"08 f0 {i % 256:02x} 2e",
            "source_file": "simulator",
            "label": "simulated_normal"
        })
        timestamp += 10

        rows.append({
            "timestamp": timestamp,
            "can_id": "0x000001da",
            "dlc": 8,
            "data": "c3 32 18 b9 14 9f 09 b8",
            "source_file": "simulator",
            "label": "simulated_normal"
        })
        timestamp += 10

        rows.append({
            "timestamp": timestamp,
            "can_id": "0x000001d4",
            "dlc": 8,
            "data": "88 1c 16 20 47 44 81 9e",
            "source_file": "simulator",
            "label": "simulated_normal"
        })
        timestamp += 10

    return pd.DataFrame(rows)