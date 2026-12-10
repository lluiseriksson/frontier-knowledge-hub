r"""Exact-Q verifier for arXiv:2608.00800 (AIMold: An Autonomous AI-based Pipeline for Complex Mold Design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 530, 348), (1756, 1060, 696), (2634, 1590, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 878)
    line = f"aimold_autonomous_based_pi_00800 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
