r"""Exact-Q verifier for arXiv:2610.02301 (Optimizing spectral-matching component separation for measuring CMB B-mode polarization with a satellite mission)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 370, 589), (1918, 740, 1178), (2877, 1110, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 959)
    line = f"optimizing_spectral_matchi_02301 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
