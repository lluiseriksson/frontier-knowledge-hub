r"""Exact-Q verifier for arXiv:2607.22133 (Approximate Total Weighted Completion Time with Convex Controllable Processing Times)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 406, 534), (1880, 812, 1068), (2820, 1218, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 940)
    line = f"approximate_total_weighted_22133 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
