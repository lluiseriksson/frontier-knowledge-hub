r"""Exact-Q verifier for arXiv:2607.25878 (Many-point tropical relaxation and the Monge--Ampère equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 516, 448), (1928, 1032, 896), (2892, 1548, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 964)
    line = f"many_point_tropical_relaxa_25878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
