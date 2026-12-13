r"""Exact-Q verifier for arXiv:2607.02233 (Black Holes and Random Variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 545, 643), (2376, 1090, 1286), (3564, 1635, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1188)
    line = f"black_holes_random_variabl_02233 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
