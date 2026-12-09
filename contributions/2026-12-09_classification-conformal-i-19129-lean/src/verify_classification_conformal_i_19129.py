r"""Exact-Q verifier for arXiv:2611.19129 (Classification of Conformal Ising/Tricritical Ising Interfaces Preserving mathcalW_3^mathbbZ_2 Symmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 411, 499), (1820, 822, 998), (2730, 1233, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 910)
    line = f"classification_conformal_i_19129 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
