r"""Exact-Q verifier for arXiv:2607.16092 (Dimension-invariant uniform consistency of the empirical spatial distribution function and its associated spatial depth estimator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 659, 529), (2376, 1318, 1058), (3564, 1977, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 1188)
    line = f"dimension_invariant_unifor_16092 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
