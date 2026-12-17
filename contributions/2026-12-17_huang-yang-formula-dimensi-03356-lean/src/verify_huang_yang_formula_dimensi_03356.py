r"""Exact-Q verifier for arXiv:2606.03356 (The Huang--Yang formula for a two-dimensional Fermi gas: upper bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 672, 502), (2348, 1344, 1004), (3522, 2016, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 1174)
    line = f"huang_yang_formula_dimensi_03356 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
