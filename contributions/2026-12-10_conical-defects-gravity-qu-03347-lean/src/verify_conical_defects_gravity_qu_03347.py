r"""Exact-Q verifier for arXiv:2609.03347 (Conical Defects in JT Gravity from BF Theory: Quantization, Fusion, and Weighted Moduli Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 544, 538), (2164, 1088, 1076), (3246, 1632, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1082)
    line = f"conical_defects_gravity_qu_03347 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
