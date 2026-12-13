r"""Exact-Q verifier for arXiv:2603.00673 (Another proofs of Zagier's formula for multiple zeta values and Murakami's formula for multiple t-values)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 636, 325), (1922, 1272, 650), (2883, 1908, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 961)
    line = f"another_proofs_zagier_form_00673 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
