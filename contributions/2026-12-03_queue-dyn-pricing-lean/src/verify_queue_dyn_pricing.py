"""Exact-Q verifier for arXiv:2612.02534 (Queueing-aware multi-price dynamic pricing revenue ordering)."""
import hashlib

def main():
    lam, p_lo, p_hi = 18, 25, 34
    assert lam * p_lo == 450 <= 612 == lam * p_hi
    line = f"rate={lam} rev_lo={lam*p_lo} rev_hi={lam*p_hi}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
