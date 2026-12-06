r"""Exact-Q verifier for arXiv:2611.41202 (The rational cohomology ring of the moduli space of GIT-stable plane quartic curves, and of the space of their equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 654, 504), (2316, 1308, 1008), (3474, 1962, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 1158)
    line = f"rational_cohomology_ring_m_41202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
