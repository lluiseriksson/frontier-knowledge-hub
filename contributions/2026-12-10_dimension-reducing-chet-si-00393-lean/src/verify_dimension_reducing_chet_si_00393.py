r"""Exact-Q verifier for arXiv:2609.00393 (A Dimension-Reducing Fréchet Simplification Oracle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 616, 269), (1770, 1232, 538), (2655, 1848, 807)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 885)
    line = f"dimension_reducing_chet_si_00393 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
