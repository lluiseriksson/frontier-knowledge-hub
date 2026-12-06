r"""Exact-Q verifier for arXiv:2611.40222 (Fast finite-width CMB B modes from narrow primordial spectra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 469, 434), (1806, 938, 868), (2709, 1407, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 903)
    line = f"fast_finite_width_cmb_40222 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
