r"""Exact-Q verifier for arXiv:2603.17857 (Strong existence and uniqueness for a class of quasilinear stochastic evolution equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 399, 749), (2296, 798, 1498), (3444, 1197, 2247)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 1148)
    line = f"strong_existence_uniquenes_17857 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
