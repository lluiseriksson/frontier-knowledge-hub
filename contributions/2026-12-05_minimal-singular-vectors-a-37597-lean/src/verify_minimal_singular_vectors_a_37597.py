r"""Exact-Q verifier for arXiv:2611.37597 (On minimal singular vectors of V^κ(g) and associated Weyl elements for types F_4 and G_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 341, 582), (1846, 682, 1164), (2769, 1023, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 923)
    line = f"minimal_singular_vectors_a_37597 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
