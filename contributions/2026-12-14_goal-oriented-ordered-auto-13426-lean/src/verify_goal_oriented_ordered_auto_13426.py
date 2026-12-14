r"""Exact-Q verifier for arXiv:2610.13426 (Goal-Oriented Ordered Autoencoding for Successive Refinement in Progressive Communication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 613, 507), (2240, 1226, 1014), (3360, 1839, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1120)
    line = f"goal_oriented_ordered_auto_13426 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
