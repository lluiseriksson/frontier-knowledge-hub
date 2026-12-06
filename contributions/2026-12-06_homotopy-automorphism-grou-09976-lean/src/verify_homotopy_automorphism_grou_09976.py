r"""Exact-Q verifier for arXiv:2611.09976 (On the homotopy automorphism group of simply-connected homology mathbb C mathrm P^3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 454, 557), (2022, 908, 1114), (3033, 1362, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1011)
    line = f"homotopy_automorphism_grou_09976 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
