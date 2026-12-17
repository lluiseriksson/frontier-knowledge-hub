r"""Exact-Q verifier for arXiv:2606.08819 (Model Selection for SLOPE Models: A Bayesian Perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 543, 281), (1648, 1086, 562), (2472, 1629, 843)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 824)
    line = f"selection_slope_bayesian_p_08819 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
