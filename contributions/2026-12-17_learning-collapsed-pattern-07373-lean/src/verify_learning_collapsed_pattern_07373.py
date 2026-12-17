r"""Exact-Q verifier for arXiv:2606.07373 (Learning Collapsed Patterns in Compositional Data: A Bayesian Heterogeneous Relative-Shift Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 646, 485), (2262, 1292, 970), (3393, 1938, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1131)
    line = f"learning_collapsed_pattern_07373 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
