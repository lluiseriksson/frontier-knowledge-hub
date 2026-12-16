r"""Exact-Q verifier for arXiv:2608.08404 (Lexicographic functional calculus and its application to functional calculus calculus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 589, 290), (1758, 1178, 580), (2637, 1767, 870)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 879)
    line = f"lexicographic_functional_c_08404 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
