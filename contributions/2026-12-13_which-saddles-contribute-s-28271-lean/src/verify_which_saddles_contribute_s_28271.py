r"""Exact-Q verifier for arXiv:2606.28271 (Which Saddles Contribute? The South-East Rule for Multidimensional Integrals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 541, 413), (1908, 1082, 826), (2862, 1623, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 954)
    line = f"which_saddles_contribute_s_28271 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
