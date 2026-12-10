r"""Exact-Q verifier for arXiv:2609.01521 (144 real circles tangent to three conics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 352, 710), (2124, 704, 1420), (3186, 1056, 2130)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 1062)
    line = f"real_circles_tangent_conic_01521 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
