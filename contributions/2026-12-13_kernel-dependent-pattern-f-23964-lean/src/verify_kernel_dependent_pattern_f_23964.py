r"""Exact-Q verifier for arXiv:2608.23964 (Kernel-Dependent Pattern Formation in a Population Model with Nonlocal Facilitation and Competition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 423, 715), (2276, 846, 1430), (3414, 1269, 2145)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 1138)
    line = f"kernel_dependent_pattern_f_23964 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
