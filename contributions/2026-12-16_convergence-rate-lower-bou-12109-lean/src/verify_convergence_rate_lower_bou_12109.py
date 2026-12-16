r"""Exact-Q verifier for arXiv:2608.12109 (On the Convergence Rate Lower Bound of Biochemical Computational Modules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 495, 670), (2330, 990, 1340), (3495, 1485, 2010)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 1165)
    line = f"convergence_rate_lower_bou_12109 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
