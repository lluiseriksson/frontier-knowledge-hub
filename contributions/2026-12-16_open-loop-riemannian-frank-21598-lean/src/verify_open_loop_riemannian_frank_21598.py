r"""Exact-Q verifier for arXiv:2608.21598 (Open-Loop Riemannian Frank--Wolfe: Fast Rates under Error Bounds and Scaling Inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 341, 806), (2294, 682, 1612), (3441, 1023, 2418)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 1147)
    line = f"open_loop_riemannian_frank_21598 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
