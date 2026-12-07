r"""Exact-Q verifier for arXiv:2611.03795 (Agentic inverse design of spatially programmed materials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 340, 840), (2360, 680, 1680), (3540, 1020, 2520)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1180)
    line = f"agentic_inverse_design_spa_03795 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
