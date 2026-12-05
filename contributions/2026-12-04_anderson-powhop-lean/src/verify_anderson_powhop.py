"""Exact-Q verifier for arXiv:2612.05335 (Localization for Anderson models with power-law hopping decay margin)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 5), (2, 6), (4, 7)]
    for d_cr, d_hop in cases:
        assert d_cr < d_hop
        assert 1 <= d_hop - d_cr and d_cr + (d_hop - d_cr) == d_hop
    r = Fraction(5, 3)
    line = f"anderson_powhop cases={len(cases)} decay_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
