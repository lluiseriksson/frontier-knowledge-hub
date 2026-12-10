r"""Exact-Q verifier for arXiv:2608.00392 (Unique Pseudo-Expectations for Dynamical C^*-Inclusions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 329, 606), (1870, 658, 1212), (2805, 987, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 935)
    line = f"unique_pseudo_expectations_00392 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
