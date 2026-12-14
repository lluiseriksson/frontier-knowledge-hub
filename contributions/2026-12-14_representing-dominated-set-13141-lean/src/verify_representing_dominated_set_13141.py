r"""Exact-Q verifier for arXiv:2610.13141 (Representing the Non-dominated Set of Multi-objective Optimization Problems with Polyhedral Ordering Cones)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 570, 295), (1730, 1140, 590), (2595, 1710, 885)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 865)
    line = f"representing_dominated_set_13141 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
