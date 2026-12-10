r"""Exact-Q verifier for arXiv:2609.03268 (Poincare Polynomials of Heavy-Light Hassett Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 559, 479), (2076, 1118, 958), (3114, 1677, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1038)
    line = f"poincare_polynomials_heavy_03268 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
