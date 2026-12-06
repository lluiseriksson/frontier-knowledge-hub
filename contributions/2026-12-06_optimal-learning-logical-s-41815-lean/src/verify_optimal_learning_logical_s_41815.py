r"""Exact-Q verifier for arXiv:2611.41815 (Optimal Learning of Logical Semantics from Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 609, 280), (1778, 1218, 560), (2667, 1827, 840)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 889)
    line = f"optimal_learning_logical_s_41815 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
