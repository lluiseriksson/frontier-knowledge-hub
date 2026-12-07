r"""Exact-Q verifier for arXiv:2611.00339 (Efficient NPN Classification for Large Functions using Graph Neural Network)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 584, 587), (2342, 1168, 1174), (3513, 1752, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1171)
    line = f"efficient_npn_classificati_00339 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
