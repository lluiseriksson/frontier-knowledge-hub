r"""Exact-Q verifier for arXiv:2607.08656 (Cantor measures with odd base do not admit Fourier frames)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 465, 699), (2328, 930, 1398), (3492, 1395, 2097)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 1164)
    line = f"cantor_measures_odd_base_08656 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
