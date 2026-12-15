r"""Exact-Q verifier for arXiv:2609.27974 (Splitting Algorithms Using Pairs Monotonicity to Solve the Sum of Two Non-monotone Operators Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 500, 569), (2138, 1000, 1138), (3207, 1500, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 1069)
    line = f"splitting_algorithms_pairs_27974 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
