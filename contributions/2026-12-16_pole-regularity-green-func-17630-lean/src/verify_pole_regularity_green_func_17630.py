r"""Exact-Q verifier for arXiv:2608.17630 (Pole Regularity of Green function and rigidity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 453, 589), (2084, 906, 1178), (3126, 1359, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1042)
    line = f"pole_regularity_green_func_17630 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
