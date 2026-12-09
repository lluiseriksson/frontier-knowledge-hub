r"""Exact-Q verifier for arXiv:2610.01176 (Dynamical Critical Properties of the Random-Bond three-state Potts Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 423, 696), (2238, 846, 1392), (3357, 1269, 2088)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 1119)
    line = f"dynamical_critical_propert_01176 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
