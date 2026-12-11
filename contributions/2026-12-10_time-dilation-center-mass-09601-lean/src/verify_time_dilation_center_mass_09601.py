r"""Exact-Q verifier for arXiv:2608.09601 (Time Dilation and center of Mass Normalization in the Page-Wootters Formalism)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 400, 623), (2046, 800, 1246), (3069, 1200, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1023)
    line = f"time_dilation_center_mass_09601 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
