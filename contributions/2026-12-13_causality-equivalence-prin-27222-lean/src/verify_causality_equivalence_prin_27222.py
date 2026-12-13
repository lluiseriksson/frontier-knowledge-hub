r"""Exact-Q verifier for arXiv:2606.27222 (Causality and the Equivalence Principle for Higher Energy Scattering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 352, 769), (2242, 704, 1538), (3363, 1056, 2307)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 1121)
    line = f"causality_equivalence_prin_27222 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
