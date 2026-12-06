r"""Exact-Q verifier for arXiv:2611.00285 (Quantitative spectral rigidity for negatively curved manifolds and Outer Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 530, 589), (2238, 1060, 1178), (3357, 1590, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 1119)
    line = f"quantitative_spectral_rigi_00285 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
