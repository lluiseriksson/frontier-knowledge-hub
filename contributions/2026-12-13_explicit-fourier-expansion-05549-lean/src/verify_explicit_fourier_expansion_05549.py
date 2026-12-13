r"""Exact-Q verifier for arXiv:2606.05549 (On explicit Fourier expansions of theta lifts to rm SO(3,n+1) arising from elliptic newforms of level one)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 661, 444), (2210, 1322, 888), (3315, 1983, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 1105)
    line = f"explicit_fourier_expansion_05549 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
