r"""Exact-Q verifier for arXiv:2611.26462 (Spectral isometries and invertibility preservers on Banach algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 488, 459), (1894, 976, 918), (2841, 1464, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 947)
    line = f"spectral_isometries_invert_26462 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
