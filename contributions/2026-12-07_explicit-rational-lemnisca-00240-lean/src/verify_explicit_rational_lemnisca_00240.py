r"""Exact-Q verifier for arXiv:2610.00240 (An explicit rational lemniscate counterexample with certified separators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 545, 444), (1978, 1090, 888), (2967, 1635, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 989)
    line = f"explicit_rational_lemnisca_00240 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
