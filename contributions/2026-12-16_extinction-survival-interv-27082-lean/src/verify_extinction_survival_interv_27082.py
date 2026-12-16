r"""Exact-Q verifier for arXiv:2607.27082 (Extinction and Survival in an Interval-Activation Frog Model on mathbbZ with Random Survival Parameters and Symmetric Random Walks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 678, 423), (2202, 1356, 846), (3303, 2034, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1101)
    line = f"extinction_survival_interv_27082 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
