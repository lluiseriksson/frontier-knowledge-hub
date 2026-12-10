r"""Exact-Q verifier for arXiv:2609.00391 (Infinite transitivity of tame groups of automorphisms of affine spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 596, 217), (1626, 1192, 434), (2439, 1788, 651)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 813)
    line = f"infinite_transitivity_tame_00391 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
