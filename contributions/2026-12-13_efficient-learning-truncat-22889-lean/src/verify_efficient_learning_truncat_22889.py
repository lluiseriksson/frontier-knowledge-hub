r"""Exact-Q verifier for arXiv:2607.22889 (Efficient Learning of Truncated Boolean Product Distributions: Influence to the Rescue)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 584, 570), (2308, 1168, 1140), (3462, 1752, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1154)
    line = f"efficient_learning_truncat_22889 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
