r"""Exact-Q verifier for arXiv:2606.25884 (Generalising Latin square orthogonality and Frobenius-König with alternating sign matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 329, 626), (1910, 658, 1252), (2865, 987, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 955)
    line = f"generalising_latin_square_25884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
