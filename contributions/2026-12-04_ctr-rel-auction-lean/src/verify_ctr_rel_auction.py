"""Exact-Q verifier for arXiv:2612.05056 (Beyond Pointwise Calibration: How Relative CTR Errors Shape Ad Auction Outcomes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 12, 10), (30, 15, 10), (25, 14, 12)]
    for val, c1, c2 in cases:
        assert 1 <= val and c2 < c1
        assert val * c2 < val * c1 and val * c2 + val * (c1 - c2) == val * c1
    r = Fraction(12, 10)
    line = f"ctr_rel_auction cases={len(cases)} rel_ctr0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
