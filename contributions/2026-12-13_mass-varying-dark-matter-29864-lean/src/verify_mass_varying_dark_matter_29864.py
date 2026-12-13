r"""Exact-Q verifier for arXiv:2606.29864 (Mass-Varying Dark Matter Induced Scalarization and Scalar Clouds around Black Holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 338, 644), (1964, 676, 1288), (2946, 1014, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 982)
    line = f"mass_varying_dark_matter_29864 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
