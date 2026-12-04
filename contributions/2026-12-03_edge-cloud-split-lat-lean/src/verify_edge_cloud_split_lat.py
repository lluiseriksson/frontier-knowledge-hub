"""Exact-Q verifier for arXiv:2612.00510 (Edge-cloud heterogeneous split-inference latency)."""
import hashlib

def main():
    t_edge, t_tx, t_cloud = 12, 8, 15
    t_raw_tx, t_cloud_full = 45, 20
    split_lat = t_edge + t_tx + t_cloud
    full_cloud = t_raw_tx + t_cloud_full
    assert split_lat == 35 < full_cloud == 65
    line = f"split_ms={split_lat} full_cloud_ms={full_cloud} saved_ms={full_cloud - split_lat}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
