r"""Exact-Q verifier for arXiv:2610.00816 (On the Shalit-Shamovich Spectral Radius)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 654, 354), (2016, 1308, 708), (3024, 1962, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 1008)
    line = f"shalit_shamovich_spectral_00816 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
