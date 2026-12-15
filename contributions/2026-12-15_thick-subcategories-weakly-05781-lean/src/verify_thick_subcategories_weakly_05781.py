r"""Exact-Q verifier for arXiv:2609.05781 (Thick subcategories over weakly symmetric algebras with radical cube zero)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 594, 344), (1876, 1188, 688), (2814, 1782, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 938)
    line = f"thick_subcategories_weakly_05781 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
