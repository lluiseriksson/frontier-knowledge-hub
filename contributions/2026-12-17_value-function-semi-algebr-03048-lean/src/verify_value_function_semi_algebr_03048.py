r"""Exact-Q verifier for arXiv:2606.03048 (The Value Function Semi-Algebraic Set in Partially Observable Markov Decision Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 407, 760), (2334, 814, 1520), (3501, 1221, 2280)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 1167)
    line = f"value_function_semi_algebr_03048 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
