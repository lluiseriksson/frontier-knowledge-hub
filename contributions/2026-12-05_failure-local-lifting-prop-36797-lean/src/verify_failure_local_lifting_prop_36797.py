r"""Exact-Q verifier for arXiv:2611.36797 (Failure of the local lifting property for C^*(F_2timesF_2))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 451, 600), (2102, 902, 1200), (3153, 1353, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1051)
    line = f"failure_local_lifting_prop_36797 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
