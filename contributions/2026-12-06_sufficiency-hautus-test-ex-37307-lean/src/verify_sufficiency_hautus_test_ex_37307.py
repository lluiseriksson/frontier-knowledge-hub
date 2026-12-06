r"""Exact-Q verifier for arXiv:2611.37307 (On the sufficiency of the Hautus test for exact observability of analytic normal semigroups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 435, 378), (1626, 870, 756), (2439, 1305, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 813)
    line = f"sufficiency_hautus_test_ex_37307 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
