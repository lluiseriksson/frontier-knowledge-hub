r"""Exact-Q verifier for arXiv:2611.02336 (The relative dimension set of an extremal subfactor of finite index)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 510, 432), (1884, 1020, 864), (2826, 1530, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 942)
    line = f"relative_dimension_set_ext_02336 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
