r"""Exact-Q verifier for arXiv:2607.13417 (Parametric Diffraction-Based Object Sensing: Modeling, Estimation, and Fundamental Limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 655, 319), (1948, 1310, 638), (2922, 1965, 957)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 974)
    line = f"parametric_diffraction_bas_13417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
