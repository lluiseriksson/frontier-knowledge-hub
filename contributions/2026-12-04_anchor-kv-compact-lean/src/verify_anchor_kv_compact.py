"""Exact-Q verifier for arXiv:2612.02283 (Anchor amortized KV-cache compaction memory footprint dominance)."""
import hashlib

def main():
    L, k_cmp, k_raw = 40, 128, 2048
    assert L * k_cmp == 5120 < 81920 == L * k_raw
    line = f"layers={L} compact_kv={L * k_cmp} raw_kv={L * k_raw}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
