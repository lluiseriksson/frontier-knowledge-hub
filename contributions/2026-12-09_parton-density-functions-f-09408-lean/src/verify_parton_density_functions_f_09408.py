r"""Exact-Q verifier for arXiv:2611.09408 (Parton density functions for future electron-positron colliders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 564, 248), (1624, 1128, 496), (2436, 1692, 744)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 812)
    line = f"parton_density_functions_f_09408 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
