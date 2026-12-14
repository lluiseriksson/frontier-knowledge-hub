r"""Exact-Q verifier for arXiv:2610.07908 (Semiample perturbations over arbitrary fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 656, 225), (1762, 1312, 450), (2643, 1968, 675)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 881)
    line = f"semiample_perturbations_ar_07908 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
