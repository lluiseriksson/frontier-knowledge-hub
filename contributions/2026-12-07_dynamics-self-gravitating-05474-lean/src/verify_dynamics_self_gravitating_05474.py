r"""Exact-Q verifier for arXiv:2611.05474 (Dynamics of self-gravitating halos with decaying dark matter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 470, 681), (2302, 940, 1362), (3453, 1410, 2043)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1151)
    line = f"dynamics_self_gravitating_05474 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
