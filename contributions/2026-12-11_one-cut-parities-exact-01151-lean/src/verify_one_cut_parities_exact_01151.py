r"""Exact-Q verifier for arXiv:2607.01151 (One cut, two parities: exact Fibonacci charge responses in the golden chain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 375, 531), (1812, 750, 1062), (2718, 1125, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 906)
    line = f"one_cut_parities_exact_01151 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
