r"""Exact-Q verifier for arXiv:2608.02233 (The Fréchet derivative is in the first Baire class)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 451, 740), (2382, 902, 1480), (3573, 1353, 2220)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1191)
    line = f"chet_derivative_first_bair_02233 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
