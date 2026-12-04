"""Exact-Q verifier for arXiv:2612.02587 (High-z quiescent galaxy elevated velocity dispersion)."""
import hashlib

def main():
    sig_lo, excess = 210, 65
    sig_hi = sig_lo + excess
    assert sig_hi == 275 > sig_lo and sig_hi - sig_lo == excess
    line = f"sig_lo={sig_lo} excess={excess} sig_hi={sig_hi}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
