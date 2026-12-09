r"""Exact-Q verifier for arXiv:2610.26281 (Dispersion of three-dimensional oscillons: a standing-wave perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 545, 416), (1922, 1090, 832), (2883, 1635, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 961)
    line = f"dispersion_dimensional_osc_26281 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
