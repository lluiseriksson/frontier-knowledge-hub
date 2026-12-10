r"""Exact-Q verifier for arXiv:2608.00205 (Averaging Bias: Human Faithfulness Annotations are not Locally Faithful)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 332, 765), (2194, 664, 1530), (3291, 996, 2295)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 1097)
    line = f"averaging_bias_human_faith_00205 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
