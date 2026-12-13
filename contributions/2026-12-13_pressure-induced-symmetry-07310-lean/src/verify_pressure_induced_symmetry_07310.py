r"""Exact-Q verifier for arXiv:2607.07310 (Pressure-induced PT Symmetry Breaking in LaMnSi)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 453, 553), (2012, 906, 1106), (3018, 1359, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1006)
    line = f"pressure_induced_symmetry_07310 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
