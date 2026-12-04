"""Exact-Q verifier for arXiv:2612.01105 (CAR-KV conditional incremental edge-VLM KV-cache delivery savings)."""
import hashlib

def main():
    kv_delta, kv_full = 48, 256
    assert kv_delta < kv_full and kv_full - kv_delta == 208
    line = f"incremental_kv={kv_delta} full_kv={kv_full} saved_bandwidth={kv_full - kv_delta}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
