from pathlib import Path

CLIENT_DIR = Path(__file__).resolve().parent.parent

# Folder sumber data mentah
BASE_DIR = CLIENT_DIR / "raw_data" / "ta" / "all_skenario3"

# Folder hasil ekstraksi
OUTPUT_DIR = CLIENT_DIR / "processed_data" / "all_skenario3"

OUTPUT_CSV = OUTPUT_DIR / "raw_dataset.csv"

# Kolom csv raw dataset
COLUMNS = [
    "experiment_id",
    "packet_size_bytes (bytes)",
    "target_rate (Mbps)",
    "condition",
    "repeat",
    "source",
    "iperf_status",
    "receiver_status",
    "throughput_mbps",
    "jitter_ms",
    "lost_datagrams",
    "total_datagrams",
    "packet_loss_percent",
    "latency_ms",
    "cpu_client_percent",
    "cpu_server_percent",
    "cpu_client_samples",
    "cpu_server_samples",
    "notes",
]
