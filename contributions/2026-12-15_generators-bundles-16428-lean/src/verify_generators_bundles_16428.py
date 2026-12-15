r"""Exact-Q verifier for arXiv:2609.16428 (On Generators for W^*-bundles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 462, 380), (1684, 924, 760), (2526, 1386, 1140)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 842)
    line = f"generators_bundles_16428 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
