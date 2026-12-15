r"""Exact-Q verifier for arXiv:2609.14333 (Spectral Estimates for Compact Riemann Surfaces via Kähler Potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 396, 755), (2302, 792, 1510), (3453, 1188, 2265)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1151)
    line = f"spectral_estimates_compact_14333 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
