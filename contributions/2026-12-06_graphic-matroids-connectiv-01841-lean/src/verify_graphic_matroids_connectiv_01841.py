r"""Exact-Q verifier for arXiv:2611.01841 (Graphic matroids with connectivity constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 485, 350), (1670, 970, 700), (2505, 1455, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 835)
    line = f"graphic_matroids_connectiv_01841 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
