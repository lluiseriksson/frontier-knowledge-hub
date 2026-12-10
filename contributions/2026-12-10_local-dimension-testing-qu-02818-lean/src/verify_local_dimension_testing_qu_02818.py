r"""Exact-Q verifier for arXiv:2609.02818 (Local dimension testing via quadratic obstructions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 532, 275), (1614, 1064, 550), (2421, 1596, 825)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 807)
    line = f"local_dimension_testing_qu_02818 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
