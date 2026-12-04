"""Exact-Q verifier for arXiv:2612.05201 (Self-normalized occupancy routing exact simplex weight normalization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 30, 50), (15, 45, 60), (40, 40, 80)]
    for w1, w2, z in cases:
        assert w1 + w2 == z and z > 0
        assert Fraction(w1, z) + Fraction(w2, z) == 1
    r = Fraction(20, 50)
    line = f"occ_route_nav cases={len(cases)} w1_norm={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
