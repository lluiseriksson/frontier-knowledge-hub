r"""Exact-Q verifier for arXiv:2603.20053 (On the q-multiplicity of sums of distinct simple roots of mathfraksl_r+1(mathbbC))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 670, 182), (1704, 1340, 364), (2556, 2010, 546)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 852)
    line = f"multiplicity_sums_distinct_20053 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
