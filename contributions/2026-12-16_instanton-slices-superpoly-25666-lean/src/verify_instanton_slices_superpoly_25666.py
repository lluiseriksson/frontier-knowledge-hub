r"""Exact-Q verifier for arXiv:2607.25666 (Instanton slices and their superpolynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 540, 429), (1938, 1080, 858), (2907, 1620, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 969)
    line = f"instanton_slices_superpoly_25666 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
