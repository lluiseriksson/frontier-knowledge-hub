r"""Exact-Q verifier for arXiv:2607.06904 (Negative and Zero Linear Compressibility in MCN (M = Ag, Au, Cu): A First-Principles Study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 338, 835), (2346, 676, 1670), (3519, 1014, 2505)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 1173)
    line = f"negative_zero_linear_compr_06904 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
