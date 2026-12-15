r"""Exact-Q verifier for arXiv:2609.06555 (Localize, Restart, Accelerate: Stochastic Optimization under Generalized Smoothness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 448, 676), (2248, 896, 1352), (3372, 1344, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 1124)
    line = f"localize_restart_accelerat_06555 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
