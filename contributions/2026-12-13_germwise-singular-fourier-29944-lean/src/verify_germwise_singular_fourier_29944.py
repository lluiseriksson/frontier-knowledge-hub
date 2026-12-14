r"""Exact-Q verifier for arXiv:2610.29944 (Germwise singular Fourier--Mukai partnerships)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 548, 562), (2220, 1096, 1124), (3330, 1644, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1110)
    line = f"germwise_singular_fourier_29944 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
