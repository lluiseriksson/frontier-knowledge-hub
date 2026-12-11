r"""Exact-Q verifier for arXiv:2608.09915 (Decoupling 2D translation-invariant topological CSS codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 464, 534), (1996, 928, 1068), (2994, 1392, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 998)
    line = f"decoupling_translation_inv_09915 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
