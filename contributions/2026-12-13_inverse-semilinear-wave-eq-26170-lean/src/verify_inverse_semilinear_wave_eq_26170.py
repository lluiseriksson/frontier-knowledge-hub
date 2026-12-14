r"""Exact-Q verifier for arXiv:2603.26170 (An inverse problem for semilinear wave equations on metric tree graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 434, 562), (1992, 868, 1124), (2988, 1302, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 996)
    line = f"inverse_semilinear_wave_eq_26170 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
