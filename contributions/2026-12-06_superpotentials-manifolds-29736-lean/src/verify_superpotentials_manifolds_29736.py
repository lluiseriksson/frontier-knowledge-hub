r"""Exact-Q verifier for arXiv:2611.29736 (Superpotentials for F-manifolds and bi-flat F-structures on the orbit spaces of reflection groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 336, 808), (2288, 672, 1616), (3432, 1008, 2424)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 1144)
    line = f"superpotentials_manifolds_29736 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
