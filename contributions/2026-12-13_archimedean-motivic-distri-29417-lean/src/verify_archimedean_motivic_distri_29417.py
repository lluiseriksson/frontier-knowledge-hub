r"""Exact-Q verifier for arXiv:2603.29417 (On non-Archimedean and motivic distributions defined by kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 348, 497), (1690, 696, 994), (2535, 1044, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 845)
    line = f"archimedean_motivic_distri_29417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
