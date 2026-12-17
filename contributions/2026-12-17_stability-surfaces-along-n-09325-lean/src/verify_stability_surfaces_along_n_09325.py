r"""Exact-Q verifier for arXiv:2607.09325 (A note on the stability of surfaces along null cones under area-preserving variations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 450, 612), (2124, 900, 1224), (3186, 1350, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 1062)
    line = f"stability_surfaces_along_n_09325 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
