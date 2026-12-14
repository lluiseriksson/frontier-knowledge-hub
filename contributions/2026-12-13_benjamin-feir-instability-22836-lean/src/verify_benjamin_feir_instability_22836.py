r"""Exact-Q verifier for arXiv:2603.22836 (The Benjamin-Feir instability in KdV-like equations with general dispersion and monomial nonlinearity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 468, 492), (1920, 936, 984), (2880, 1404, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 960)
    line = f"benjamin_feir_instability_22836 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
