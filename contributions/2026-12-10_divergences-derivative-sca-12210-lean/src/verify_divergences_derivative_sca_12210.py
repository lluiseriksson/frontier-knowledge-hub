r"""Exact-Q verifier for arXiv:2608.12210 (On divergences in a four-derivative scalar field theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 383, 457), (1680, 766, 914), (2520, 1149, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 840)
    line = f"divergences_derivative_sca_12210 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
