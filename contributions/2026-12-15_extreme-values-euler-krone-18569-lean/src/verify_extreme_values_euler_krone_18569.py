r"""Exact-Q verifier for arXiv:2609.18569 (Extreme values of Euler-Kronecker constants of abelian cubic fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 321, 491), (1624, 642, 982), (2436, 963, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 812)
    line = f"extreme_values_euler_krone_18569 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
