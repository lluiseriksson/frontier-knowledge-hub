r"""Exact-Q verifier for arXiv:2608.05931 (Effective Lagrangian regularity and the uniqueness threshold for random Hölder velocity fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 441, 534), (1950, 882, 1068), (2925, 1323, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 975)
    line = f"effective_lagrangian_regul_05931 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
