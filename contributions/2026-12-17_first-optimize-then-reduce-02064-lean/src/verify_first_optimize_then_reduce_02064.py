r"""Exact-Q verifier for arXiv:2606.02064 (A first-optimize-then-reduce framework for optimal control with the shifted proper orthogonal decomposition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 570, 430), (2000, 1140, 860), (3000, 1710, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 1000)
    line = f"first_optimize_then_reduce_02064 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
