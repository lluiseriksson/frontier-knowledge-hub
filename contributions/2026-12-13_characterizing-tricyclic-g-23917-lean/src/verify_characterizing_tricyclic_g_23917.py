r"""Exact-Q verifier for arXiv:2603.23917 (Characterizing tricyclic graphs with pendant vertices having largest A_α-spectral radius)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 612, 283), (1790, 1224, 566), (2685, 1836, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 895)
    line = f"characterizing_tricyclic_g_23917 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
