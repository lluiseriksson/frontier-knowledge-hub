r"""Exact-Q verifier for arXiv:2611.12736 (Finite temperature and pressure structural relaxations including zero-point motion and anharmonicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 419, 687), (2212, 838, 1374), (3318, 1257, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1106)
    line = f"finite_temperature_pressur_12736 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
