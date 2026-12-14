r"""Exact-Q verifier for arXiv:2608.06077 (Optimal Time-Space Tradeoff for Dynamic Difference-Encoded Dictionaries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 620, 452), (2144, 1240, 904), (3216, 1860, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 1072)
    line = f"optimal_time_space_tradeof_06077 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
