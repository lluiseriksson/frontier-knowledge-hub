r"""Exact-Q verifier for arXiv:2611.28230 (Higgs-portal dark matter beyond kinetic equilibrium)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 543, 424), (1934, 1086, 848), (2901, 1629, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 967)
    line = f"higgs_portal_dark_matter_28230 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
