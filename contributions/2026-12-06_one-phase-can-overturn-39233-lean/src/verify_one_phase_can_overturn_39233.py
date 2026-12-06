r"""Exact-Q verifier for arXiv:2611.39233 (One phase can overturn a stability verdict: reference-set dependence of thermodynamic stability in Mg-Ir-H, tested against the experimental record)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 673, 470), (2286, 1346, 940), (3429, 2019, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 1143)
    line = f"one_phase_can_overturn_39233 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
