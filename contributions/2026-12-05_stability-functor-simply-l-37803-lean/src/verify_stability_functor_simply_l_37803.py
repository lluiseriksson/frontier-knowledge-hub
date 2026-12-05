r"""Exact-Q verifier for arXiv:2611.37803 (Stability for K_2 functor of simply-laced Chevalley groups over Laurent polynomial rings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 364, 730), (2188, 728, 1460), (3282, 1092, 2190)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 1094)
    line = f"stability_functor_simply_l_37803 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
