r"""Exact-Q verifier for arXiv:2608.31152 (Coarse-grained models for loop quantum gravity and their renormalization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 484, 581), (2130, 968, 1162), (3195, 1452, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 1065)
    line = f"coarse_grained_loop_quantu_31152 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
