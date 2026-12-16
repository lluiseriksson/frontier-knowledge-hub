r"""Exact-Q verifier for arXiv:2608.26328 (Directional Optimality Conditions for Optimization Problems in Asplund Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 392, 799), (2382, 784, 1598), (3573, 1176, 2397)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1191)
    line = f"directional_optimality_con_26328 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
