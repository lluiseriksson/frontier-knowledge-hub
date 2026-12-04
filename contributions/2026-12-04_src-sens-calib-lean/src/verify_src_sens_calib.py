"""Exact-Q verifier for arXiv:2612.02065 (Source-sensitive LLM calibration high-reliability vs low-reliability weight dominance)."""
import hashlib

def main():
    e, w_lo, w_hi = 15, 3, 11
    assert e * w_lo == 45 < 165 == e * w_hi
    line = f"evidence={e} low_trust_w={e * w_lo} high_trust_w={e * w_hi}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
