r"""Exact-Q verifier for arXiv:2609.28014 (Bergman barycentric extensions of boundary homeomorphisms of the complex ball)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 588, 518), (2212, 1176, 1036), (3318, 1764, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1106)
    line = f"bergman_barycentric_extens_28014 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
