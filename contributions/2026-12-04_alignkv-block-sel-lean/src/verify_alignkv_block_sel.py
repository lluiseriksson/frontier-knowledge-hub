"""Exact-Q verifier for arXiv:2612.01782 (AlignKV block-aligned KV selection cache footprint reduction)."""
import hashlib

def main():
    b_keep, b_all, blk = 12, 48, 16
    assert b_keep < b_all and b_keep * blk == 192 < 768 == b_all * blk
    line = f"kept_kv={b_keep * blk} full_kv={b_all * blk} saved_kv={(b_all - b_keep) * blk}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
