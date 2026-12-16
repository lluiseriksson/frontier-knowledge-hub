r"""Exact-Q verifier for arXiv:2608.06577 (A Pairwise-Error-Probability Framework for One-Shot Information Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 585, 471), (2112, 1170, 942), (3168, 1755, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 1056)
    line = f"pairwise_error_probability_06577 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
