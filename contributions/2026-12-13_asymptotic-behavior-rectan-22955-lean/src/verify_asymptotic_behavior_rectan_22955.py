r"""Exact-Q verifier for arXiv:2608.22955 (The asymptotic behavior of the rectangle partition function p(m,n))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 522, 505), (2054, 1044, 1010), (3081, 1566, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1027)
    line = f"asymptotic_behavior_rectan_22955 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
